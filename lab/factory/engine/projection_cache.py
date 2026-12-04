"""Verified immutable projection cache, not an admission or scientific result cache.

A successful hit revalidates every source identity and both output documents.
Any missing, stale, corrupt or changed evidence rebuilds through the original
full projector. An unchanged non-graph worker transition does not.
"""
from datetime import datetime, timezone, timedelta
from pathlib import Path
import hashlib

from machine import SHA, digest, require
from methods import SEED_INDEX, CONCEPT_PATH, CATALOG_PATH

COORD='research/project-coordination'
GRAPH_PATH='lab/factory/knowledge/GRAPH.json'
SEED_PATH='lab/factory/knowledge/seed-records.json'
CURSOR_PATH='lab/factory/knowledge/PROJECTION_CURSOR.json'
SOURCE_PATHS=(SEED_PATH,SEED_INDEX,CONCEPT_PATH)
POLICY='immutable-input-cursor-v1'
SCHEMA='lab-verified-projection-cursor-v1'
MAX_AGE=timedelta(hours=24)


def trusted_code_hash():
    root=Path(__file__).resolve().parent
    h=hashlib.sha256()
    for path in sorted(root.glob('*.py')):
        h.update(path.name.encode('utf-8')+b'\x00')
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def inputs(api,state):
    # All three mutable source-index files are read at one immutable main commit.
    main=api.head('main')
    pins={}
    for path in SOURCE_PATHS:
        contents,blob=api.read(main,path)
        require(contents is not None and isinstance(blob,str)
                and SHA.fullmatch(blob), 'Trusted graph source unavailable')
        pins[path]=blob
    require(api.head('main')==main, 'Trusted main changed during source inventory')
    journal_times={e['id']:e.get('recorded_at') for e in state['_engine']['journal']}
    effects=[]
    for effect in state['_engine']['outbox']:
        if effect['kind'] not in {'ProjectFindingBundle','ProjectReview'}:
            continue
        event=effect['id'].rsplit(':',1)[0]
        timestamp=journal_times.get(event)
        require(isinstance(timestamp,str) and timestamp,
                'Projection effect missing accepted journal timestamp')
        effects.append({'id':effect['id'],'kind':effect['kind'],
                        'payload':effect['payload'],'recorded_at':timestamp})
    methods=[]
    for task in state['tasks']:
        result=task.get('result') or {}
        if task['status']!='completed' or not result.get('methods_path'):
            continue
        methods.append({'task_id':task['id'],'commit':result.get('commit'),
                        'methods_path':result['methods_path'],
                        'methods_validated':result.get('methods_validated'),
                        'method_assessments_verified':result.get('method_assessments_verified'),
                        'method_cartography_validated':result.get('method_cartography_validated'),
                        'authored_by':task.get('authored_by',[])})
    return digest({'policy':POLICY,'code':trusted_code_hash(),'sources':pins,
                   'effects':effects,'methods':methods}),pins,main


def fresh(stamp,now):
    try:
        when=datetime.fromisoformat(stamp.replace('Z','+00:00'))
        current=datetime.fromisoformat(now.replace('Z','+00:00'))
        return (when.tzinfo is not None and current.tzinfo is not None
                and timedelta(0)<=current-when<MAX_AGE)
    except (ValueError,TypeError,AttributeError,OverflowError):
        return False


def outputs(api,at_commit):
    graph,graph_sha=api.json(at_commit,GRAPH_PATH)
    catalog,catalog_sha=api.json(at_commit,CATALOG_PATH)
    require(isinstance(graph,dict) and isinstance(catalog,dict)
            and isinstance(graph_sha,str) and SHA.fullmatch(graph_sha)
            and isinstance(catalog_sha,str) and SHA.fullmatch(catalog_sha),
            'Exact projected outputs unavailable')
    require(graph.get('content_sha256')==digest({k:v for k,v in graph.items()
                                               if k!='content_sha256'}),
            'Graph projection content digest mismatch')
    require(catalog.get('content_sha256')==digest({k:v for k,v in catalog.items()
                                                 if k!='content_sha256'}),
            'Catalog projection content digest mismatch')
    return graph,graph_sha,catalog,catalog_sha


def _verified_outputs(api,fingerprint,now):
    head=api.head(COORD)
    cursor,_=api.json(head,CURSOR_PATH)
    if not isinstance(cursor,dict) or cursor.get('schema')!=SCHEMA:
        return None
    if cursor.get('input_digest')!=fingerprint or not fresh(cursor.get('verified_at'),now):
        return None
    if not all(type(cursor.get(k)) is int and cursor[k]>=0
               for k in ('nodes','assertions')):
        return None
    graph,graph_sha,catalog,catalog_sha=outputs(api,head)
    # Verify actual published bytes, not just the self-reported cursor.
    if (cursor.get('graph_blob_sha')!=graph_sha
            or cursor.get('catalog_blob_sha')!=catalog_sha
            or cursor.get('graph_digest')!=graph['content_sha256']
            or cursor.get('catalog_digest')!=catalog['content_sha256']
            or cursor['nodes']!=len(graph['nodes'])
            or cursor['assertions']!=len(graph['assertions'])):
        return None
    return cursor,graph,catalog


def previous(api,fingerprint,now):
    verified=_verified_outputs(api,fingerprint,now)
    if verified is None:
        return None
    cursor,_,_=verified
    return {'nodes':cursor['nodes'],'assertions':cursor['assertions'],
            'digest':cursor['graph_digest']}


def current_catalog(api,state,control):
    """Reuse a catalog only after checking this exact state's immutable inputs.

    Display projections can derive fresh inventory without rereading every
    method sidecar. A changed state/source/code or stale cursor returns no
    catalog; the caller must rebuild from original evidence. Corrupt projected
    bytes retain the existing fail-closed verification behavior.
    """
    if control.get('graph_projection_policy')!=POLICY:
        return None
    fingerprint,_,_=inputs(api,state)
    observed=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
    verified=_verified_outputs(api,fingerprint,observed)
    return None if verified is None else verified[2]


def project_verified(api,state,control,rebuild,diagnostics=None):
    if control.get('graph_projection_policy')!=POLICY:
        result=rebuild(api,state)
        if diagnostics is not None:diagnostics.data['graph_projection']={'mode':'full-legacy'}
        return result
    fingerprint,pins,main=inputs(api,state)
    observed=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
    hit=previous(api,fingerprint,observed)
    if hit is not None:
        if diagnostics is not None:
            diagnostics.data['graph_projection']={'mode':'verified-cursor'}
        return hit
    result=rebuild(api,state)
    require(api.head('main')==main, 'Trusted main changed during graph reconstruction')
    pinned=api.head(COORD)
    graph,gsha,catalog,csha=outputs(api,pinned)
    require(result=={'nodes':len(graph['nodes']),'assertions':len(graph['assertions']),
                     'digest':graph['content_sha256']},
            'Rebuilt graph differs from verified readback')
    cursor={'schema':SCHEMA,'input_digest':fingerprint,'source_blobs':pins,
            'graph_blob_sha':gsha,'catalog_blob_sha':csha,
            'graph_digest':graph['content_sha256'],
            'catalog_digest':catalog['content_sha256'],
            'nodes':len(graph['nodes']),'assertions':len(graph['assertions']),
            'verified_at':observed,'authority':'replaceable-projection-only',
            'rebuild_policy':'changed-input-or-code-or-output-or-24h'}
    old,sha=api.json(COORD,CURSOR_PATH)
    if old!=cursor:
        api.put(COORD,CURSOR_PATH,cursor,sha,
                'lab: persist exact verified graph source and output fingerprint')
    if diagnostics is not None:
        diagnostics.data['graph_projection']={'mode':'full-verified'}
    return result
