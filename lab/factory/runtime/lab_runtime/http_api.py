"""Loopback-only integration harness. Use a hardened private proxy for deployment.

The host injects credentials and verification adapters. Clients cannot pass roles,
clocks, evidence receipts, or database paths. No scheduler side effects are exposed.
"""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit, parse_qs
from .common import Rejected, Conflict, Unauthorized, canonical, strict_json


def make_server(service, host='127.0.0.1', port=0, graph=None):
    if host not in {'127.0.0.1','localhost'}:
        raise Rejected('This harness is loopback-only; do not expose it publicly')
    class Handler(BaseHTTPRequestHandler):
        server_version='LabAdmission/0.1'
        def log_message(self,*args):pass  # Never log credentials/body.
        def token(self):
            h=self.headers.get('Authorization','')
            if not h.startswith('Bearer '):raise Unauthorized('Bearer credential required')
            token=h[7:];service.auth.identify(token);return token
        def answer(self,status,value):
            body=canonical(value).encode()
            self.send_response(status);self.send_header('Content-Type','application/json')
            self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
        def run_request(self,fn):
            try:self.answer(200,fn())
            except Unauthorized as e:self.answer(401,{'error':str(e)})
            except Conflict as e:self.answer(409,{'error':str(e)})
            except (Rejected,ValueError,TypeError,KeyError) as e:self.answer(422,{'error':str(e)})
            except Exception:self.answer(500,{'error':'Internal error; no command success is implied'})
        def do_GET(self):
            def work():
                tok=self.token();u=urlsplit(self.path)
                if u.path=='/state':return service.state(tok)
                if graph and u.path=='/knowledge/explain':return graph.explain(parse_qs(u.query).get('id',[''])[0])
                if graph and u.path=='/knowledge/affected':return graph.affected_by(parse_qs(u.query).get('id',[''])[0])
                if u.path=='/outbox':
                    p=service.auth.identify(tok)
                    if p.role not in {'projector','health','front_desk'}:raise Unauthorized('Effect executor required')
                    return {'outbox':service.store.load()[0]['outbox']}
                raise Rejected('Unknown read route')
            self.run_request(work)
        def do_POST(self):
            def work():
                tok=self.token()
                if self.path!='/commands':raise Rejected('Only /commands accepts writes')
                if self.headers.get('Content-Type','').split(';')[0]!='application/json':raise Rejected('JSON required')
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=262144:raise Rejected('Body size limit exceeded or missing')
                if self.headers.get('Transfer-Encoding'):raise Rejected('Chunked requests not supported')
                return service.handle(tok,strict_json(self.rfile.read(n)))
            self.run_request(work)
    return ThreadingHTTPServer((host,port),Handler)
