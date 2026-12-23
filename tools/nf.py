def page(css_font,home,name):
    return '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | %s</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.ico"><style>@font-face{font-family:Anton;src:url(%s) format("woff2")}html,body{height:100%%;margin:0}body{background:#000;color:#fff;font:400 24px Anton,Impact,sans-serif;text-transform:uppercase;display:grid;place-content:center;justify-items:center;text-align:center;padding:20px;box-sizing:border-box}h1{font-size:min(46vw,300px);line-height:1;margin:0;color:#c01616;font-weight:400}p{margin:18px 0 30px}a{background:#c01616;color:#fff;text-decoration:none;padding:12px 22px;font-size:20px}a:hover,a:focus-visible{background:#fff;color:#000}</style></head><body><h1>404</h1><p>Nothing here. Not even noise.</p><a href="/">%s</a></body></html>'''%(name,css_font,home)
if __name__=='__main__':
    import os;R='/home/claude/sv/'
    os.makedirs(R+'xndl',exist_ok=True)   # fehlt im Abendjob
    open(R+'root/404.html','w',encoding='utf8').write(page('/subversiv-rec/assets/anton-latin-400-normal.woff2','Start page','SUBVRSV*RTS'))
    open(R+'xndl/404.html','w',encoding='utf8').write(page('/fonts/anton-latin-400-normal.woff2','xndl.de','XNDL'))
