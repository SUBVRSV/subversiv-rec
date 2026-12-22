import http.server,os,sys,socketserver,re
R={'/x/':'/home/claude/sv/xndl/','/subversiv-rec/':'/home/claude/sv/site/','/c/':'/home/claude/clip/','/':'/home/claude/sv/root/'}
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def translate_path(s,p):
        p=p.split('?')[0].split('#')[0]
        for k,v in R.items():
            if p.startswith(k):
                q=v+p[len(k):];return q+'index.html' if q.endswith('/') else q
    def log_message(s,*a):pass
    def do_GET(s):
        f=s.translate_path(s.path)
        if not os.path.isfile(f): s.send_response(404);s.send_header('Content-Length','0');s.end_headers();return
        n=os.path.getsize(f);a,b=0,n-1;m=re.match(r'bytes=(\d+)-(\d*)',s.headers.get('Range') or '')
        if m:a=int(m[1]);b=int(m[2]) if m[2] else b
        s.send_response(206 if m else 200);s.send_header('Content-Type',s.guess_type(f));s.send_header('Accept-Ranges','bytes');s.send_header('Content-Length',str(b-a+1))
        if m:s.send_header('Content-Range','bytes %d-%d/%d'%(a,b,n))
        s.end_headers()
        try:
            with open(f,'rb') as h:h.seek(a);s.wfile.write(h.read(b-a+1))
        except Exception:pass
class T(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True
T(('127.0.0.1',8200),H).serve_forever()
