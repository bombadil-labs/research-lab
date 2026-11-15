"""One CAS aggregate contains snapshot, accepted journal and outbox atomically."""
from __future__ import annotations
from contextlib import closing
import base64, json, sqlite3, threading, urllib.request, urllib.error
from copy import deepcopy
from pathlib import Path
from urllib.parse import quote
from .common import Conflict, Rejected, canonical, digest, strict_json, path

class UncertainWrite(OSError): pass

def document(state):
    return {'schema':'lab-runtime-document-v1','initial_state':deepcopy(state),
            'state':deepcopy(state),'events':[],'processed':{},'outbox':[]}

class MemoryCAS:
    def __init__(self, initial): self.doc=deepcopy(initial);self.lock=threading.Lock()
    def load(self):
        with self.lock:return deepcopy(self.doc),digest(self.doc)
    def cas(self,expected,next_doc):
        with self.lock:
            if digest(self.doc)!=expected: raise Conflict('Concurrent document change')
            self.doc=deepcopy(next_doc)

class SQLiteCAS:
    """Persistent single-host adapter, multiple processes/connections supported.
    No graph tables or user assertions are consulted for authorization.
    """
    def __init__(self,filename,initial=None):
        self.filename=str(filename);Path(filename).parent.mkdir(parents=True,exist_ok=True)
        with closing(self.connect()) as db:
            db.execute('CREATE TABLE IF NOT EXISTS aggregate (id INTEGER PRIMARY KEY CHECK(id=1), version TEXT NOT NULL, body TEXT NOT NULL)')
            if initial is not None:
                db.execute('INSERT OR IGNORE INTO aggregate VALUES(1,?,?)',(digest(initial),canonical(initial)))
    def connect(self):return sqlite3.connect(self.filename,timeout=10,isolation_level=None)
    def load(self):
        with closing(self.connect()) as db:r=db.execute('SELECT version,body FROM aggregate WHERE id=1').fetchone()
        if not r:raise Rejected('Store not initialized')
        doc=strict_json(r[1])
        if digest(doc)!=r[0]:raise Rejected('Stored document checksum mismatch')
        return doc,r[0]
    def cas(self,expected,next_doc):
        db=self.connect()
        try:
            db.execute('BEGIN IMMEDIATE')
            n=db.execute('UPDATE aggregate SET version=?,body=? WHERE id=1 AND version=?',
                (digest(next_doc),canonical(next_doc),expected)).rowcount
            if n!=1:raise Conflict('Concurrent document change')
            db.commit()
        except BaseException:db.rollback();raise
        finally:db.close()

class GitContentsCAS:
    """Optional trusted service-side adapter; NOT used against live Git in this run.
    No automatic retries of writes. Target is fixed at host configuration time.
    Credentials belong only to the admission service, never the research worker.
    """
    def __init__(self,repository,branch,filename,token,transport=None,max_bytes=800000):
        import re
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repository):raise Rejected('Bad repository')
        if not branch.startswith('research/') or '..' in branch:raise Rejected('Runtime writes require explicit research branch')
        path(filename)
        if not filename.startswith('lab/factory/'):raise Rejected('Runtime must stay under lab/factory')
        self.url='https://api.github.com/repos/'+repository+'/contents/'+quote(filename,safe='/')
        self.branch=branch;self.token=token;self.transport=transport or self._http;self.max_bytes=max_bytes
    def _http(self,method,url,payload=None):
        req=urllib.request.Request(url,method=method,
            data=None if payload is None else canonical(payload).encode(),
            headers={'Authorization':'Bearer '+self.token,'Accept':'application/vnd.github+json',
                     'Content-Type':'application/json','User-Agent':'lab-runtime/0.1'})
        try:
            with urllib.request.urlopen(req,timeout=20) as response:return strict_json(response.read(2_000_000))
        except urllib.error.HTTPError as exc:
            if exc.code==409:raise Conflict('Git expected-SHA conflict') from exc
            raise Rejected('Git operation rejected (HTTP %s)'%exc.code) from None
        except (urllib.error.URLError,TimeoutError) as exc:
            raise UncertainWrite('Git request failed; read back event id before retry') from exc
    def load(self):
        r=self.transport('GET',self.url+'?ref='+quote(self.branch,safe=''),None)
        if r.get('encoding')!='base64':raise Rejected('Unexpected Git content encoding')
        raw=base64.b64decode(r['content'])
        if len(raw)>self.max_bytes:raise Rejected('Journal needs a checkpoint/rotation before more work')
        return strict_json(raw),r['sha']
    def cas(self,expected,next_doc):
        raw=canonical(next_doc).encode()
        if len(raw)>self.max_bytes:raise Rejected('Journal limit reached; checkpoint needed')
        self.transport('PUT',self.url,{'message':'lab(runtime): accept guarded transition',
            'content':base64.b64encode(raw).decode(),'sha':expected,'branch':self.branch})
