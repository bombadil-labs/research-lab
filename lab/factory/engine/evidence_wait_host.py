"""Read-only same-head verification of evidence wait and cache availability."""
import base64
import hashlib
from machine import require, SHA
from evidence_wait import source_list, SOURCE_FIELDS

CACHE_PREFIX='lab/factory/source-cache/'


def capture_blocker(api,state,command,pinned,partial):
    t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
    require(t is not None and t.get('status')=='running','Original planner required')
    d=command['data']; sources=source_list(d.get('missing_sources'))
    report=d.get('blocker_report_path')
    matching=[a for a in partial['artifacts'] if a['path']==report]
    require(len(matching)==1 and isinstance(report,str) and report.endswith(('.md','.json')),
            'Blocker report must be an immutable original-run partial file')
    text,sha=api.read(pinned,report)
    require(isinstance(text,str) and text.strip() and sha==matching[0]['sha']
            and partial['run_id'] in text,'Original run blocker report unavailable')
    packet=t.get('packet_ref') or {}
    path=packet.get('path','')
    require(packet.get('branch')=='main'
            and isinstance(packet.get('commit'),str) and SHA.fullmatch(packet['commit'])
            and isinstance(path,str) and path.startswith('lab/factory/research-programs/')
            and path.endswith('.md') and '..' not in path.split('/'),
            'Wait currently requires a frozen main portfolio source manifest')
    manifest_path=path[:-3]+'/SOURCE_PINS.json'
    manifest,blob=api.json(packet['commit'],manifest_path)
    require(isinstance(manifest,dict) and isinstance(blob,str) and SHA.fullmatch(blob)
            and isinstance(manifest.get('external_sources'),list),
            'Immutable original source pin manifest required')
    pins=[{k:x[k] for k in SOURCE_FIELDS} for x in manifest['external_sources']
          if isinstance(x,dict) and SOURCE_FIELDS.issubset(x)]
    require(all(source in pins for source in sources),'Missing source outside frozen source manifest')
    return {'observed_commit':pinned,'missing_sources':sources,
            'blocker_report':{'commit':pinned,'path':report,'blob_sha':sha},
            'source_manifest':{'commit':packet['commit'],'path':manifest_path,'blob_sha':blob}}


def _raw_blob(api,item,expected_hash):
    sha=item.get('sha'); size=item.get('size')
    require(item.get('type')=='blob' and item.get('mode')=='100644'
            and isinstance(sha,str) and SHA.fullmatch(sha)
            and type(size) is int and 0 < size <= 10_000_000,
            'Bounded regular cached source required')
    obj=api.request('GET','git/blobs/'+sha)
    require(isinstance(obj,dict) and obj.get('sha')==sha and obj.get('size')==size
            and obj.get('encoding')=='base64' and isinstance(obj.get('content'),str),
            'Exact cached binary blob unavailable')
    try:
        raw=base64.b64decode(''.join(obj['content'].split()),validate=True)
    except (ValueError,TypeError) as exc:
        from machine import Rejected
        raise Rejected('Malformed cached binary blob') from exc
    require(len(raw)==size and hashlib.sha1(('blob '+str(size)).encode()+bytes([0])+raw).hexdigest()==sha
            and hashlib.sha256(raw).hexdigest()==expected_hash,
            'Cached source bytes do not match the original pinned digest')
    return sha


def capture_access(api,state,command,pinned):
    t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
    require(t is not None and t.get('status')=='blocked' and t.get('phase')=='waiting_for_evidence',
            'Evidence wait is not active')
    wait=t.get('evidence_wait') or {}
    sources=source_list(wait.get('missing_sources'))
    d=command['data']
    require(d.get('wait_id')==wait.get('wait_id')
            and d.get('source_generation')==t.get('generation'),'Stale evidence wait identity')
    tree=api.request('GET','git/trees/'+pinned+'?recursive=1')
    require(isinstance(tree,dict) and tree.get('truncated') is False
            and isinstance(tree.get('tree'),list),'Complete pinned source cache tree required')
    entries={}
    for item in tree['tree']:
        if item.get('path','').startswith(CACHE_PREFIX):
            require(item['path'] not in entries,'Duplicate source cache path')
            entries[item['path']]=item
    refs=[]
    for source in sources:
        root=CACHE_PREFIX+source['sha256']+'/'
        paths=[root+x for x in ('manifest.json','source.bin','readable.md')]
        require(all(p in entries and entries[p].get('type')=='blob'
                    and entries[p].get('mode')=='100644' for p in paths),
                'Exact source cache and readable extraction not yet available')
        manifest,manifest_sha=api.json(pinned,paths[0])
        readable,reader_sha=api.read(pinned,paths[2])
        require(isinstance(manifest,dict) and manifest.get('schema')=='lab-source-cache-v1'
                and manifest.get('source')==source and manifest_sha==entries[paths[0]]['sha']
                and isinstance(manifest.get('extraction_method'),str)
                and bool(manifest['extraction_method'].strip())
                and isinstance(readable,str) and bool(readable.strip())
                and reader_sha==entries[paths[2]]['sha']
                and hashlib.sha256(readable.encode('utf-8')).hexdigest()==manifest.get('readable_sha256'),
                'Readable extraction provenance or content hash mismatch')
        raw_sha=_raw_blob(api,entries[paths[1]],source['sha256'])
        refs.append({'source':source,'manifest_path':paths[0],'manifest_blob':manifest_sha,
                     'source_path':paths[1],'source_blob':raw_sha,
                     'readable_path':paths[2],'readable_blob':reader_sha})
    return {'task_id':t['id'],'wait_id':wait['wait_id'],'generation':t['generation'],
            'observed_commit':pinned,'sources':sources,'cache_entries':refs}
