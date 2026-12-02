"""Verified immutable index for already-published gateway projector receipts.

Exact original receipt content is read once, then its Git blob SHA and the
canonical logical expected value are bound in a replaceable index. Every run
confirms each recorded SHA in ONE pinned coordination tree. Crash recovery
and conflicting receipts still fail closed; an absent index always rechecks.
"""
from copy import deepcopy
import json

from machine import require, SHA, digest

COORD='research/project-coordination'
PREFIX='lab/factory/receipts/GATEWAY/'
INDEX=PREFIX+'VERIFIED_INDEX.json'
POLICY='verified-projector-receipt-index-v1'
SCHEMA='lab-verified-projector-receipt-index-v1'


def receipts(state):
    for event in state['_engine']['journal']:
        if event.get('role')!='projector' or event.get('type')!='reconcile_outbox':
            continue
        name=event['id']
        record=state['_engine']['receipts'][name]
        yield name, PREFIX+name+'.json', {
            **record, 'command_hash':digest(event['command']),
            'source':event['command_ref']}


def publish(api,state,control):
    candidates=list(receipts(state))
    if not candidates:
        return {'checked':0,'fast':0,'read':0,'created':0}
    if control.get('projector_receipt_policy')!=POLICY:
        count=0
        for _,path,expected in candidates:
            old,sha=api.json(COORD,path)
            if old is None:
                api.put(COORD,path,expected,
                        message='lab: publish exact projector reconciliation receipt')
            else:
                require(old==expected,'Conflicting projector receipt')
            count+=1
        return {'checked':count,'fast':0,'read':count,'created':0}

    # Immutable pinned head for one inventory. A new commit while we process
    # an absent receipt cannot make a forged/late receipt count as accepted.
    head=api.head(COORD)
    tree=api.request('GET','git/trees/'+head+'?recursive=1')
    require(isinstance(tree,dict) and tree.get('truncated') is False
            and isinstance(tree.get('tree'),list),
            'Complete pinned projector receipt tree required')
    files={}
    for item in tree['tree']:
        path=item.get('path')
        if not isinstance(path,str) or not path.startswith(PREFIX):
            continue
        require(path not in files,'Duplicate projector receipt tree entry')
        files[path]=item
    old_index,index_sha=api.json(head,INDEX)
    if old_index is not None:
        require(isinstance(old_index,dict) and old_index.get('schema')==SCHEMA
                and isinstance(old_index.get('entries'),dict),
                'Projector verification index malformed')
        verified=deepcopy(old_index['entries'])
    else:
        verified={}
    fast=reads=created=0
    for command_id,path,expected in candidates:
        identity=digest(expected)  # dictionary order is immaterial here
        original=files.get(path)
        entry=verified.get(command_id)
        if (isinstance(entry,dict)
                and entry.get('expected_digest')==identity
                and isinstance(entry.get('blob_sha'),str)
                and SHA.fullmatch(entry['blob_sha'])
                and original is not None
                and original.get('type')=='blob'
                and original.get('mode')=='100644'
                and original.get('sha')==entry['blob_sha']):
            fast+=1
            continue
        # Cache mismatch, missing entry, or changed Git blob -> exact original
        # contents must be read and compared before trusting it.
        if original is not None:
            require(original.get('type')=='blob'
                    and original.get('mode')=='100644',
                    'Projector receipt path must be a regular file')
        old,sha=api.json(head,path)
        reads+=1
        if old is None:
            require(original is None, 'Pinned receipt tree and contents disagree')
            written=api.put(COORD,path,expected,
                message='lab: publish exact projector reconciliation receipt')
            sha=(written.get('content') or {}).get('sha')
            created+=1
        else:
            require(original is not None and old==expected
                    and original.get('sha')==sha,
                    'Conflicting projector receipt')
        require(isinstance(sha,str) and SHA.fullmatch(sha),
                'Projector receipt blob identity unavailable')
        verified[command_id]={'blob_sha':sha,'expected_digest':identity}
    updated={'schema':SCHEMA,'authority':'replaceable-verification-index-only',
             'entries':verified}
    if old_index!=updated:
        api.put(COORD,INDEX,updated,index_sha,
                'lab: remember verified immutable projector receipt identities')
    return {'checked':len(candidates),'fast':fast,'read':reads,'created':created}
