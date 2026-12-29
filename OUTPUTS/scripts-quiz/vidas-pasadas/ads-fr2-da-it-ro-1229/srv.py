# sirve SOLO los 30 mp4 finales a drive.google.com
from http.server import *
import os,shutil,urllib.parse,re
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../anuncios'); D={'DA':'danes','IT':'italiano','RO':'rumano'}
class H(BaseHTTPRequestHandler):
    def c(s,k,n,nm=''):
        s.send_response(k)
        for a,b in (("Access-Control-Allow-Origin","https://drive.google.com"),("Access-Control-Allow-Private-Network","true"),("Access-Control-Allow-Headers","*"),("Access-Control-Expose-Headers","X-N"),("Content-Length",str(n)),("X-N",urllib.parse.quote(nm))): s.send_header(a,b)
        s.end_headers()
    def do_OPTIONS(s): s.c(200,0)
    def do_GET(s):
        m=re.fullmatch(r"/(DA|IT|RO)/(\d)",s.path)
        if not m: return s.c(404,0)
        L=sorted(x for x in os.listdir(f'{B}/{D[m[1]]}') if x.startswith(f'VP-{m[1]}-') and x.endswith('.mp4')); i=int(m[2])
        if i>=len(L): return s.c(404,0)
        p=f'{B}/{D[m[1]]}/{L[i]}'; s.c(200,os.path.getsize(p),L[i]); shutil.copyfileobj(open(p,'rb'),s.wfile)
    def log_message(s,*a): pass
ThreadingHTTPServer(("127.0.0.1",8794),H).serve_forever()
