# baut aus xndl/press/index.html eine einzelne HTML-Datei mit allen Bildern und Schriften
import re,base64,os,mimetypes
B='/home/claude/sv/xndl/press/';h=open(B+'index.html',encoding='utf8').read()
h=re.sub(r'<link rel="preload"[^>]*>','',h)
M={'.webp':'image/webp','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2'}
d=lambda f:'data:%s;base64,%s'%(M[os.path.splitext(f)[1]],base64.b64encode(open(B+f,'rb').read()).decode())
h=re.sub(r'url\(([^)]+)\)',lambda m:'url(%s)'%d(m[1]),h)
h=re.sub(r'(<img[^>]*?src=")([^"]+)"',lambda m:m[1]+d(m[2])+'"',h)
h=re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"',lambda m:'href="%s"'%('https://xndl.de/'+m[1][3:] if m[1].startswith('../') else 'https://xndl.de/press/'+m[1]),h)
open('/home/claude/kit/XNDL Press Kit 2026.html','w',encoding='utf8').write(h);print(len(h))
