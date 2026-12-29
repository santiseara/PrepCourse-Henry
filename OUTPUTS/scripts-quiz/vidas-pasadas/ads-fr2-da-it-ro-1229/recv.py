import http.server,base64,json,os
B=os.path.dirname(os.path.abspath(__file__)); OK=('https://aistudio.google.com','https://app.heygen.com')
class H(http.server.BaseHTTPRequestHandler):
    def _c(self):
        o=self.headers.get('Origin','')
        if o in OK:
            self.send_header('Access-Control-Allow-Origin',o); self.send_header('Access-Control-Allow-Headers','*'); self.send_header('Access-Control-Allow-Private-Network','true')
    def do_OPTIONS(self): self.send_response(204);self._c();self.end_headers()
    def do_GET(self):
        p=self.path.strip('/')
        f={'cola':'voz/cola.json'}.get(p) or ('hg_in/'+os.path.basename(p) if p.startswith('hg/') else None) or ('avatares/'+os.path.basename(p) if p.startswith('av/') else None)
        if not f or not os.path.exists(f'{B}/{f}'): self.send_response(404);self._c();self.end_headers();return
        self.send_response(200);self._c();self.end_headers();self.wfile.write(open(f'{B}/{f}','rb').read())
    def do_POST(self):
        n=os.path.basename(self.path); d=self.rfile.read(int(self.headers['Content-Length'])); open(f'{B}/voz/web/{n}','wb').write(d)
        self.send_response(200);self._c();self.end_headers();self.wfile.write(str(len(d)).encode())
    def log_message(self,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8793),H).serve_forever()
