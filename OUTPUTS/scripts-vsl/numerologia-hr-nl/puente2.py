import http.server,os,re
R=os.path.expanduser('~/Desktop/numerologia/numerologia-%s/.taller/')
class H(http.server.BaseHTTPRequestHandler):
    def h(s,c=200):
        o=s.headers.get('Origin','');s.send_response(c)
        if o=='https://aistudio.google.com': s.send_header('Access-Control-Allow-Origin',o)
        s.send_header('Access-Control-Allow-Private-Network','true');s.send_header('Access-Control-Allow-Headers','*');s.end_headers()
    def do_OPTIONS(s): s.h()
    def do_GET(s):
        k=re.fullmatch(r'/b/(hr|nl)(\d\d)',s.path)
        if not k: return s.h(404)
        s.h();s.wfile.write(open(R%k[1]+f'voz/txt/{k[2]}.txt','rb').read())
    def do_POST(s):
        k=re.fullmatch(r'/v/b(hr|nl)(\d\d)',s.path)
        if not k: return s.h(404)
        d=s.rfile.read(int(s.headers['Content-Length']));open(R%k[1]+f'voz/b{k[2]}.wav','wb').write(d);s.h();s.wfile.write(b'ok')
    def log_message(s,f,*a): print(s.path,a[1:],flush=True)
http.server.ThreadingHTTPServer(('127.0.0.1',8794),H).serve_forever()
