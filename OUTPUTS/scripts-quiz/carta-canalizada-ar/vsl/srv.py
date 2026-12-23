from http.server import *
class H(BaseHTTPRequestHandler):
    def do_GET(s):
        b=open("bloques.json","rb").read(); s.send_response(200); s.send_header("Access-Control-Allow-Origin","*"); s.send_header("Access-Control-Allow-Private-Network","true"); s.send_header("Content-Type","application/json"); s.end_headers(); s.wfile.write(b)
    def do_OPTIONS(s):
        s.send_response(204); s.send_header("Access-Control-Allow-Origin","*"); s.send_header("Access-Control-Allow-Private-Network","true"); s.end_headers()
    def log_message(s,*a): pass
HTTPServer(("127.0.0.1",8791),H).serve_forever()
