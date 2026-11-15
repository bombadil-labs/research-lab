"""Local command-line entrypoint. Nothing here edits GitHub or live automations."""
import argparse,json,sys
from importlib.resources import files
from pathlib import Path
from .common import strict_json,canonical,Rejected
from .knowledge import KnowledgeGraph
from .storage import SQLiteCAS,GitContentsCAS
from .artifacts import GitArtifacts,Decisions
from .service import Admission,Auth,replay
from .migration import import_pool
from .http_api import make_server

def read(p):return strict_json(Path(p).read_bytes())
def write(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')

def main():
    ap=argparse.ArgumentParser(description='Guarded lab runtime / local knowledge pilot')
    sub=ap.add_subparsers(dest='command',required=True)
    p=sub.add_parser('pilot');p.add_argument('--output',required=True)
    p=sub.add_parser('validate-bundle');p.add_argument('file')
    p=sub.add_parser('replay');p.add_argument('document')
    p=sub.add_parser('shadow-import');p.add_argument('--pool',required=True);p.add_argument('--control',required=True);p.add_argument('--anchor',required=True);p.add_argument('--output',required=True)
    p=sub.add_parser('serve');p.add_argument('--config',required=True);p.add_argument('--port',type=int,default=4322)
    args=ap.parse_args()
    if args.command=='pilot':
        out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
        bundle=strict_json(files('lab_runtime').joinpath('data/f001.findings.json').read_bytes())
        g=KnowledgeGraph(out/'knowledge.sqlite',{'front-desk-extractor'})
        first=g.ingest(bundle,bundle['producer']);second=g.ingest(bundle,bundle['producer'])
        export=g.export();write(out/'knowledge-export.json',export)
        rebuilt=KnowledgeGraph(out/'knowledge-rebuilt.sqlite',{'front-desk-extractor'})
        for b in reversed(export['bundles']):rebuilt.ingest(b,b['producer'])
        queries={'explain':g.explain('claim:F001-U1:finite-witness:v1'),
                 'affected':g.affected_by('assumption:F001-U1:scope'),
                 'unresolved':g.unresolved()}
        write(out/'query-results.json',queries)
        result={'source':'Pinned prior review; extraction only, no mathematics rerun',
                'records':len(g.records()),'first_ingest':first,'duplicate_ingest':second,
                'rebuild_equal':rebuilt.export()==export,'cursor':export['cursor'],
                'live_backend_installed':False,'operational_authority':'none'}
        write(out/'pilot-result.json',result);print(json.dumps(result,indent=2))
    elif args.command=='validate-bundle':
        from .knowledge import validate_bundle
        b=validate_bundle(read(args.file));print('VALID',b['bundle_id'])
    elif args.command=='replay':
        r=replay(read(args.document));print(json.dumps({k:v for k,v in r.items() if k!='state'},indent=2))
    elif args.command=='shadow-import':
        d=import_pool(read(args.pool),read(args.control),read(args.anchor));replay(d);write(args.output,d)
        print('Created LOCAL checkpoint; no remote queue was changed.')
    elif args.command=='serve':
        cfg=read(args.config)
        # sqlite is the local integration mode; Git adapter is intentionally library-only
        # until protected writer credentials and a frozen live migration are reviewed.
        store=SQLiteCAS(cfg['runtime_db'],read(cfg['initial_document']) if cfg.get('initial_document') else None)
        auth=Auth(read(cfg['auth_file'])['accounts'])
        artifacts=GitArtifacts(cfg['artifact_checkouts'])
        decisions=Decisions(read(cfg['decisions_file']))
        terminals=read(cfg['terminal_receipts_file']) if cfg.get('terminal_receipts_file') else {}
        service=Admission(store,auth,artifacts,decisions,terminals)
        graph=KnowledgeGraph(cfg['knowledge_db'],set(cfg['knowledge_producers'])) if cfg.get('knowledge_db') else None
        server=make_server(service,port=args.port,graph=graph)
        print('Loopback-only admission harness on port',server.server_port,'; not a public deployment.')
        try:server.serve_forever()
        except KeyboardInterrupt:pass
        finally:server.server_close()

if __name__=='__main__':
    try:main()
    except (Rejected,OSError,KeyError) as e:print('ERROR:',str(e),file=sys.stderr);sys.exit(2)
