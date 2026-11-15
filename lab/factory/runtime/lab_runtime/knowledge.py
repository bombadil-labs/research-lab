"""Portable typed finding bundles + rebuildable SQLite provenance hypergraph.

Ingestion records an attributed assertion, NOT its truth or operational authority.
The SQLite file is a derived index; lossless bundle export is the rebuild source.
"""
from __future__ import annotations
from contextlib import closing
import json, sqlite3
from copy import deepcopy
from pathlib import Path
from .common import Rejected, canonical, digest, ident, text, timestamp, ref

SCHEMA='lab-finding-bundle-v1'
KINDS={'Question','Intuition','ClaimRevision','AssumptionSet','ArtifactRevision',
       'SourceRevision','Run','Review','Decision','Relation','Withdrawal'}
PREDICATES={'motivated_by','tested_by','supported_within_scope','challenged_by',
            'depends_on','narrows','supersedes','duplicates','analogous_to'}
VERDICTS={'correct-with-scope','narrow','fail','blocked','uncertain'}

def refs(xs):
    if not isinstance(xs,list) or not xs: raise Rejected('Source provenance required')
    for r in xs: ref(r)

def strings(xs, name):
    if not isinstance(xs,list) or any(not isinstance(x,str) or not x for x in xs):
        raise Rejected('Invalid '+name)

def validate_bundle(bundle: dict, producer: str | None=None) -> dict:
    if not isinstance(bundle,dict) or bundle.get('schema')!=SCHEMA:
        raise Rejected('Unknown finding schema')
    allowed={'schema','bundle_id','producer','recorded_at','source_refs','records','extraction_note'}
    if set(bundle)-allowed: raise Rejected('Unknown bundle fields')
    ident(bundle.get('bundle_id'),'bundle id'); ident(bundle.get('producer'),'producer')
    if producer is not None and bundle['producer']!=producer:
        raise Rejected('Importer cannot impersonate producer')
    timestamp(bundle.get('recorded_at'));refs(bundle.get('source_refs'))
    rows=bundle.get('records')
    if not isinstance(rows,list) or not rows or len(rows)>10000: raise Rejected('Bounded records required')
    seen=set()
    for r in rows:
        if not isinstance(r,dict): raise Rejected('Record must be object')
        ident(r.get('id'),'record id')
        if r['id'] in seen: raise Rejected('Duplicate record id in bundle')
        seen.add(r['id'])
        if r.get('kind') not in KINDS: raise Rejected('Unknown record kind')
        if r.get('asserted_by')!=bundle['producer']:
            raise Rejected('Record attribution must be the actual importer/producer')
        if r.get('origin') not in {'direct','extracted','hypothesis','synthetic_test'}:
            raise Rejected('Explicit extraction origin required')
        timestamp(r.get('recorded_at'));refs(r.get('source_refs'))
        if not isinstance(r.get('scope'),dict) or not r['scope']:
            raise Rejected('Explicit nonempty scope required')
        strings(r.get('limitations'),'limitations')
        if 'operational_authority' in r and r['operational_authority']!='none':
            raise Rejected('Knowledge cannot grant operational authority')
        kind=r['kind']
        if kind=='ClaimRevision':
            text(r.get('statement'),'claim statement'); strings(r.get('assumption_ids'),'assumptions')
            ref(r.get('artifact'))
            if r.get('evidence_class') not in {'existing-proof','compiled-proof','written',
                'exact-finite','approximate-numeric','literature','hypothesis'}:
                raise Rejected('Evidence class required; not a truth label')
        elif kind=='Review':
            ref(r.get('target_artifact'));strings(r.get('target_claim_ids'),'review targets')
            if not r['target_claim_ids']: raise Rejected('Review targets required')
            if r.get('scientific_verdict') not in VERDICTS: raise Rejected('Scientific verdict required')
            if r.get('narrative_verdict') not in {'faithful','changed-question','unclear','not-applicable'}:
                raise Rejected('Narrative verdict required')
            text(r.get('reviewer_identity'),'reported reviewer')
            text(r.get('novelty'),'novelty assessment')
        elif kind=='Relation':
            if r.get('predicate') not in PREDICATES: raise Rejected('Unknown relationship')
            roles=r.get('roles')
            if not isinstance(roles,dict) or len(roles)<2: raise Rejected('Role-labelled participants required')
            for role,ids in roles.items():
                ident(role,'role');strings(ids,'participants')
                if not ids: raise Rejected('Empty relationship role')
                for i in ids: ident(i)
            if r['predicate']=='depends_on' and not {'dependent','premise'}<=set(roles):
                raise Rejected('Dependency direction must be explicit')
        elif kind=='Withdrawal':
            strings(r.get('targets'),'withdrawal targets');text(r.get('reason'),'withdrawal reason')
        elif kind in {'ArtifactRevision','SourceRevision'}: ref(r.get('ref'))
        elif kind=='Decision':
            if r.get('operational_authority')!='none': raise Rejected('Decisions here are descriptive only')
            text(r.get('text'),'decision')
        else: text(r.get('text'),'record text')
    canonical(bundle)  # reject non-JSON and nonfinite values
    return deepcopy(bundle)

class KnowledgeGraph:
    def __init__(self, filename: str, allowed_producers: set[str], trusted_readers: set[str] | None=None):
        self.filename=str(filename); self.allowed=set(allowed_producers)
        self.read_trust=set(trusted_readers or allowed_producers)
        Path(filename).parent.mkdir(parents=True,exist_ok=True)
        with closing(self.connect()) as db:
            db.executescript('''
            CREATE TABLE IF NOT EXISTS bundles(id TEXT PRIMARY KEY, hash TEXT NOT NULL, body TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS records(id TEXT PRIMARY KEY, hash TEXT NOT NULL, kind TEXT NOT NULL,
              producer TEXT NOT NULL, body TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS members(bundle TEXT NOT NULL, record TEXT NOT NULL,
              PRIMARY KEY(bundle,record));
            CREATE TABLE IF NOT EXISTS participants(relation TEXT NOT NULL, role TEXT NOT NULL, target TEXT NOT NULL,
              PRIMARY KEY(relation,role,target));
            CREATE INDEX IF NOT EXISTS participants_target ON participants(target);
            ''')
    def connect(self):
        db=sqlite3.connect(self.filename,timeout=10,isolation_level=None)
        db.row_factory=sqlite3.Row
        return db
    def ingest(self, bundle: dict, producer: str) -> dict:
        if producer not in self.allowed: raise Rejected('Producer not admitted by host policy')
        b=validate_bundle(bundle,producer); h=digest(b)
        db=self.connect()
        try:
            db.execute('BEGIN IMMEDIATE')
            old=db.execute('SELECT hash FROM bundles WHERE id=?',(b['bundle_id'],)).fetchone()
            if old:
                if old['hash']!=h: raise Rejected('Bundle ID reused with different content')
                db.rollback();return {'status':'duplicate','bundle_id':b['bundle_id'],'hash':h}
            for r in b['records']:
                old=db.execute('SELECT hash FROM records WHERE id=?',(r['id'],)).fetchone()
                if old and old['hash']!=digest(r): raise Rejected('Immutable record ID collision: '+r['id'])
            db.execute('INSERT INTO bundles VALUES(?,?,?)',(b['bundle_id'],h,canonical(b)))
            for r in b['records']:
                db.execute('INSERT OR IGNORE INTO records VALUES(?,?,?,?,?)',
                    (r['id'],digest(r),r['kind'],r['asserted_by'],canonical(r)))
                db.execute('INSERT INTO members VALUES(?,?)',(b['bundle_id'],r['id']))
                if r['kind']=='Relation':
                    for role,ids in r['roles'].items():
                        db.executemany('INSERT OR IGNORE INTO participants VALUES(?,?,?)',
                            [(r['id'],role,i) for i in ids])
            db.commit()
        except BaseException:
            db.rollback();raise
        finally: db.close()
        return {'status':'imported','bundle_id':b['bundle_id'],'hash':h,'records':len(b['records'])}
    def export(self) -> dict:
        with closing(self.connect()) as db:
            bundles=[json.loads(r['body']) for r in db.execute('SELECT body FROM bundles ORDER BY id')]
        return {'schema':'lab-knowledge-export-v1','bundles':bundles,'cursor':digest(bundles)}
    def records(self) -> dict:
        with closing(self.connect()) as db:
            return {r['id']:json.loads(r['body']) for r in db.execute('SELECT id,body FROM records ORDER BY id')}
    def _hidden(self, rows: dict) -> set:
        # No last-writer-wins: a withdrawal masks only its own producer's assertion.
        return {target for w in rows.values() if w['kind']=='Withdrawal'
                and w['asserted_by'] in self.read_trust for target in w['targets']
                if target in rows and rows[target]['asserted_by']==w['asserted_by']}
    def explain(self, record_id: str) -> dict:
        rows=self.records()
        if record_id not in rows: raise Rejected('Record not found')
        hidden=self._hidden(rows);r=rows[record_id]
        related=[x for x in rows.values() if x['kind']=='Relation' and x['id'] not in hidden
                 and x['asserted_by'] in self.read_trust
                 and any(record_id in ids for ids in x['roles'].values())]
        reviews=[];wrong=[]
        for x in rows.values():
            if x['kind']!='Review' or record_id not in x['target_claim_ids'] or x['id'] in hidden or x['asserted_by'] not in self.read_trust: continue
            (reviews if x['target_artifact']==r.get('artifact') else wrong).append(x)
        return {'record':r,'withdrawn':record_id in hidden,'attributed_relations':related,
                'applicable_reviews':reviews,'wrong_version_reviews':wrong,
                'review_authorship':[{'review_id':x['id'],
                    'reported_author':r.get('reported_author_identity') or (r['asserted_by'] if r['origin']=='direct' else None),
                    'reported_reviewer':x['reviewer_identity'],
                    'externally_authenticated_peer_review':False} for x in reviews],
                'assessment':'attributed reviews; not automatically a proven claim',
                'operational_authority':'none','cursor':self.export()['cursor']}
    def affected_by(self, premise_id: str) -> dict:
        rows=self.records();hidden=self._hidden(rows);seen={premise_id};front={premise_id}
        while front:
            nxt=set()
            for r in rows.values():
                if r['kind']=='Relation' and r.get('predicate')=='depends_on' and r['id'] not in hidden and r['asserted_by'] in self.read_trust:
                    if front.intersection(r['roles']['premise']): nxt.update(r['roles']['dependent'])
            nxt-=seen;seen|=nxt;front=nxt
        return {'premise':premise_id,'reassessment_candidates':sorted(seen-{premise_id}),
                'automatic_invalidation':False,'operational_authority':'none'}
    def unresolved(self) -> list[str]:
        rows=self.records();refs=set()
        for r in rows.values():
            if r['kind']=='Relation': refs.update(i for ids in r['roles'].values() for i in ids)
            if r['kind']=='Review': refs.update(r['target_claim_ids'])
            if r['kind']=='ClaimRevision': refs.update(r['assumption_ids'])
            if r['kind']=='Withdrawal': refs.update(r['targets'])
        return sorted(refs-set(rows))
