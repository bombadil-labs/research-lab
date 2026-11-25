"""Portable, attributed finding records and deterministic graph/SQLite projections.
No inference that a completed run or reviewed report is a theorem. No execution of input.
"""
from __future__ import annotations
import json
import sqlite3
from pathlib import Path
from machine import Rejected, require, digest, canonical, SHA
from repository_identity import is_lab_repository

LEVELS={'existing-source-proof','verified-formal-proof','written-argument','exact-finite-test',
        'numeric-diagnostic','literature-synthesis','hypothesis','operational'}
PREDICATES={'motivated_by','tested_by','reported_support_within_scope','challenged_by',
            'depends_on','narrows','supersedes','duplicates','analogous_to','withdraws'}

def validate_ref(ref):
    require(isinstance(ref,dict),'Artifact ref object required')
    require(is_lab_repository(ref.get('repository')),'This pilot imports only the private lab')
    require(SHA.fullmatch(ref.get('commit','')) is not None,'Immutable commit required')
    path=ref.get('path','')
    require(isinstance(path,str) and path.startswith('lab/') and '..' not in Path(path).parts and '\\' not in path,'Unsafe artifact path')
    return ref

def validate_bundle(bundle):
    require(isinstance(bundle,dict) and bundle.get('schema')=='research-finding-bundle-v1','Finding bundle schema required')
    require(isinstance(bundle.get('question_id'),str) and bundle['question_id'],'Question required')
    claims=bundle.get('claims');rels=bundle.get('relations',[])
    require(isinstance(claims,list) and len(claims)<=50 and isinstance(rels,list) and len(rels)<=100,'Bounded records required')
    ids=set()
    for x in claims:
        require(isinstance(x,dict) and isinstance(x.get('id'),str) and x['id'] not in ids,'Unique claim ID required')
        ids.add(x['id'])
        require(isinstance(x.get('statement'),str) and 0<len(x['statement'])<=12000,'Claim statement required')
        require(x.get('evidence_level') in LEVELS,'Explicit evidence level required')
        require(isinstance(x.get('scope'),dict) and x['scope'],'Scope required')
        require(isinstance(x.get('assumptions'),list) and isinstance(x.get('limitations'),list),'Assumptions and limitations required')
        require(isinstance(x.get('evidence'),list) and x['evidence'],'At least one source ref required')
        for r in x['evidence']: validate_ref(r)
        if x['evidence_level']=='verified-formal-proof':
            require(isinstance(x.get('verification_receipt'),dict),'Formal check receipt reference required')
            validate_ref(x['verification_receipt'])
    for r in rels:
        require(r.get('predicate') in PREDICATES,'Unknown relationship predicate')
        require(isinstance(r.get('roles'),dict) and len(r['roles'])>=2,'Qualified n-ary relation required')
        require(all(isinstance(v,list) and v and all(isinstance(i,str) for i in v) for v in r['roles'].values()),'Role-labelled endpoint IDs required')
        require(isinstance(r.get('scope'),str) and r['scope'],'Relationship scope required')
        require(r.get('evidence'),'Relationship provenance required')
        for ref in r['evidence']: validate_ref(ref)
    return bundle


def project(records):
    """records contain immutable artifact+host attribution+validated bundle.
    Reordering and replay are harmless. Same semantic ID with different content
    is retained as distinct revision nodes and an explicit identity conflict.
    """
    nodes={}; assertions={}; identities={}; conflicts=[]
    for record in records:
        ref=validate_ref(record['artifact'])
        bundle=validate_bundle(record['bundle'])
        origin={'artifact':ref,'asserted_by':record['asserted_by'],
                'recorded_at':record['recorded_at'],'extraction':'worker-reported, not automatic verification'}
        aid='artifact:'+digest(ref)
        nodes[aid]={'id':aid,'kind':'ArtifactRevision','ref':ref}
        qid='question:'+bundle['question_id']
        nodes[qid]={'id':qid,'kind':'Question','question_id':bundle['question_id']}
        aliases={}
        for c in bundle['claims']:
            key='claim:'+digest(c);aliases[c['id']]=key
            nodes[key]={'id':key,'kind':'ClaimRevision','logical_id':c['id'],**c}
            nodes[key]['id']=key
            identities.setdefault(c['id'],set()).add(key)
            rel={'predicate':'reported_in','roles':{'claim':[key],'artifact':[aid],'question':[qid]},
                 'scope':'reported claim; no truth promotion',**origin}
            rid='assertion:'+digest(rel);assertions[rid]={'id':rid,**rel}
        for r in bundle.get('relations',[]):
            r={**r,'roles':{role:[aliases.get(i,i) for i in ids] for role,ids in r['roles'].items()},**origin}
            rid='assertion:'+digest(r);assertions[rid]={'id':rid,**r}
        # Review is a separate attributed assessment of an exact target, not a mutable verified bit.
        if record.get('review'):
            r=record['review'];validate_ref(r['target'])
            ta='artifact:'+digest(r['target']);nodes[ta]={'id':ta,'kind':'ArtifactRevision','ref':r['target']}
            assessment={'kind':'Review','target':r['target'],'scientific_verdict':r['scientific_verdict'],
                        'narrative_verdict':r['narrative_verdict'],'novelty':r.get('novelty','uncertain'),**origin}
            key='review:'+digest(assessment);nodes[key]={'id':key,**assessment}
    for logical_id,variants in sorted(identities.items()):
        if len(variants)>1: conflicts.append({'logical_id':logical_id,'versions':sorted(variants),'resolution':'unresolved; retain both'})
    for a in assertions.values():
        for participants in a['roles'].values():
            for key in participants:
                if key not in nodes:
                    nodes[key]={'id':key,'kind':'UnresolvedReference','status':'not silently merged'}
    result={'schema':'research-knowledge-graph-v1','projector_version':'1.0.0',
            'nodes':[nodes[k] for k in sorted(nodes)],'assertions':[assertions[k] for k in sorted(assertions)],
            'identity_conflicts':conflicts,'authority':'none','inference':'none'}
    result['content_sha256']=digest(result)
    return result


def sqlite_projection(graph,path):
    """Rebuildable local index, not canonical storage or a graph vendor dependency."""
    db=sqlite3.connect(path)
    try:
        with db:
            db.executescript('DROP TABLE IF EXISTS nodes; DROP TABLE IF EXISTS assertions; DROP TABLE IF EXISTS participants; CREATE TABLE nodes(id TEXT PRIMARY KEY,kind TEXT NOT NULL,body TEXT NOT NULL); CREATE TABLE assertions(id TEXT PRIMARY KEY,predicate TEXT NOT NULL,body TEXT NOT NULL); CREATE TABLE participants(assertion_id TEXT,role TEXT,node_id TEXT,PRIMARY KEY(assertion_id,role,node_id));')
            db.executemany('INSERT INTO nodes VALUES(?,?,?)',[(x['id'],x['kind'],canonical(x)) for x in graph['nodes']])
            db.executemany('INSERT INTO assertions VALUES(?,?,?)',[(x['id'],x['predicate'],canonical(x)) for x in graph['assertions']])
            rows={(a['id'],role,n) for a in graph['assertions'] for role,ids in a['roles'].items() for n in ids}
            db.executemany('INSERT INTO participants VALUES(?,?,?)',sorted(rows))
    finally: db.close()


def related(graph,node_id):
    return [a for a in graph['assertions'] if any(node_id in ids for ids in a['roles'].values())]

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('records');ap.add_argument('--output',required=True);ap.add_argument('--sqlite');ap.add_argument('--related')
    args=ap.parse_args();g=project(json.loads(Path(args.records).read_text()))
    Path(args.output).write_text(json.dumps(g,indent=2)+'\n')
    if args.sqlite:sqlite_projection(g,args.sqlite)
    if args.related:print(json.dumps(related(g,args.related),indent=2))
