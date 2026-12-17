import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DEMO, panel
from .web import PAGINA
PORTA=12220
def make_server(port=PORTA):
    class H(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def _send(self,code,body,ctype="application/json"):
            data=body.encode() if isinstance(body,str) else body
            self.send_response(code);self.send_header("Content-Type",ctype+"; charset=utf-8")
            self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
        def do_GET(self):
            path=self.path.split("?")[0]
            if path=="/": self._send(200,PAGINA,"text/html")
            elif path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1222","porta":PORTA}))
            elif path=="/api/demo": self._send(200,json.dumps(panel(DEMO)))
            else: self._send(404,json.dumps({"ok":False,"error":"not found"}))
        def do_POST(self):
            if self.path.split("?")[0]!="/api/panel":
                return self._send(404,json.dumps({"ok":False,"error":"not found"}))
            try:
                n=int(self.headers.get("Content-Length") or 0)
                data=json.loads(self.rfile.read(n) or b"null")
                self._send(200,json.dumps(panel(data)))
            except Exception as e: self._send(400,json.dumps({"ok":False,"error":str(e)}))
    return ThreadingHTTPServer(("127.0.0.1",port),H)
