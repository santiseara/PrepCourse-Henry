import http.server,base64,json,os
B=os.path.expanduser('~/Desktop/Vidas Pasadas/coreano/.taller')
D={'v':B+'/ads/voz/web','W':B+'/vsl/voz/web','a':B+'/producto/audio'}
class H(http.server.BaseHTTPRequestHandler):
    def _c(self):
        for k in ('Origin','Headers','Private-Network'): self.send_header('Access-Control-Allow-'+k,'*' if k!='Private-Network' else 'true')
    def do_OPTIONS(self): self.send_response(204);self._c();self.end_headers()
    def do_GET(self):
        b=open(B+'/cola.json','rb').read(); self.send_response(200);self._c();self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b)
    def do_POST(self):
        j=json.loads(self.rfile.read(int(self.headers['Content-Length']))); n=os.path.basename(j['name']); b=base64.b64decode(j['data'].split(',',1)[1]); open(f"{D[n[0]]}/{n}.wav",'wb').write(b)
        self.send_response(200);self._c();self.end_headers();self.wfile.write(str(len(b)).encode())
    def log_message(self,*a): pass
http.server.HTTPServer(('127.0.0.1',8791),H).serve_forever()
