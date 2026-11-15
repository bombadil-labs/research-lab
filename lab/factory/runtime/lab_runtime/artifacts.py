"""Trusted read-only artifact adapters: exact commits, bounded bytes, no shell eval."""
from __future__ import annotations
import json, subprocess
from pathlib import Path
from .common import Rejected, ref, canonical, byte_digest, strict_json

class GitArtifacts:
    """Host maps allowed repo names to local read-only checkouts.
    The service must receive already-fetched commits; no git fetch/write here.
    A local checkpoint is deployment-local, not necessarily pushed to GitHub.
    """
    def __init__(self, checkouts: dict[str,str], max_bytes=2_000_000):
        self.checkouts={k:Path(v).resolve() for k,v in checkouts.items()}
        self.max_bytes=max_bytes
    def read_bytes(self, reference: dict) -> bytes:
        r=ref(reference)
        if r['repository'] not in self.checkouts: raise Rejected('Repository not allowed')
        cmd=['git','-C',str(self.checkouts[r['repository']])]
        try:
            mode=subprocess.run(cmd+['ls-tree',r['commit'],'--',r['path']],check=True,
                capture_output=True,timeout=10).stdout.decode().split()
            if len(mode)<4 or mode[0] not in {'100644','100755'} or mode[1]!='blob':
                raise Rejected('Artifact must be a regular committed file')
            size=subprocess.run(cmd+['cat-file','-s',mode[2]],check=True,capture_output=True,timeout=10)
            if int(size.stdout)>self.max_bytes: raise Rejected('Artifact too large')
            data=subprocess.run(cmd+['show',r['commit']+':'+r['path']],check=True,
                capture_output=True,timeout=10).stdout
        except (subprocess.SubprocessError,ValueError,UnicodeError) as exc:
            raise Rejected('Artifact unavailable at exact commit') from exc
        if len(data)>self.max_bytes: raise Rejected('Artifact too large')
        return data
    def read(self, reference: dict) -> dict:
        raw=self.read_bytes(reference); obj=strict_json(raw)
        if not isinstance(obj,dict): raise Rejected('Artifact must be JSON object')
        return {'ref':ref(reference),'sha256':byte_digest(raw),'document':obj}

class FixtureArtifacts:
    """Test/local-pilot only. Not a GitHub readback receipt or production verifier."""
    def __init__(self, documents=None): self.documents=documents or {}
    def add(self, reference, document): self.documents[canonical(ref(reference))]=document
    def read(self, reference):
        r=ref(reference)
        try: doc=self.documents[canonical(r)]
        except KeyError as exc: raise Rejected('Unknown fixture artifact') from exc
        raw=canonical(doc).encode()
        return {'ref':r,'sha256':byte_digest(raw),'document':strict_json(raw)}

class Decisions:
    """Operator-maintained decision inbox, outside command payload/knowledge graph.
    Protect this object/file and front-desk credential from research workers.
    The operator is responsible for faithfully recording actual human messages.
    """
    def __init__(self, rows=None): self.rows=rows or {}
    def read(self, decision_id, actor_id):
        try: row=self.rows[decision_id]
        except KeyError as exc: raise Rejected('No operator-recorded user decision') from exc
        if row.get('front_desk')!=actor_id or not row.get('user_message_ref'):
            raise Rejected('Decision not bound to trusted front desk and user message')
        return strict_json(canonical(row))
