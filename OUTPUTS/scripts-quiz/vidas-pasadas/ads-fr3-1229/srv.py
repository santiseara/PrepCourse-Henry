from http.server import *
import os,shutil,urllib.parse,re
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../anuncios')
class H(BaseHTTPRequestHandler):
    def c(s,k,n,nm=''):
        s.send_response(k)
        for a,b in (("Access-Control-Allow-Origin","https://drive.google.com"),("Access-Control-Allow-Private-Network","true"),("Access-Control-Allow-Headers","*"),("Access-Control-Expose-Headers","X-N"),("Content-Length",str(n)),("X-N",urllib.parse.quote(nm))): s.send_header(a,b)
        s.end_headers()
    def do_OPTIONS(s): s.c(200,0)
    def do_GET(s):
        m=re.fullmatch(r"/([0-9]{2})",s.path)
        if not m: return s.c(404,0)
        n=[x for x in os.listdir(B) if x.startswith(f'VP-FR3-{m[1]} ')][0]; p=f'{B}/{n}'; s.c(200,os.path.getsize(p),n); shutil.copyfileobj(open(p,'rb'),s.wfile)
    def log_message(s,*a): pass
ThreadingHTTPServer(("127.0.0.1",8794),H).serve_forever()
