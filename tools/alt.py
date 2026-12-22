"builds alt/: redirect pages for the old address subversiv-rec.offbeaters.de"
import glob,re,os,shutil
from urllib.parse import urljoin
S='/home/claude/sv/site/';O='/home/claude/sv/alt/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
B='https://subvrsv.de/subversiv-rec/'
T='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>SUBVERSIV*REC. has moved</title><link rel="canonical" href="{0}">{1}<meta name="viewport" content="width=device-width"><style>body{{background:#000;color:#fff;font:16px monospace;padding:40px}}a{{color:#fff}}</style></head><body><p>SUBVERSIV*REC. has moved to <a href="{0}">{2}</a></p></body></html>'
def page(z,s): return T.format(z,s,z.replace('https://',''))
n=0
for f in glob.glob(S+'**/index.html',recursive=True):
    h=open(f).read();c=re.search('rel="canonical" href="([^"]*)"',h);u=B+f[len(S):-10]
    z=c[1] if c else urljoin(u,re.search('url=([^"]*)"',h)[1]);d=O+f[len(S):-10];os.makedirs(d,exist_ok=True)
    open(d+'index.html','w').write(page(z,'<meta http-equiv="refresh" content="0;url=%s">'%z));n+=1
open(O+'404.html','w').write(page(B,'<script>location.replace("%s")</script>'%B))
open(O+'CNAME','w').write('subversiv-rec.offbeaters.de\n');open(O+'.nojekyll','w').close()
open(O+'README.md','w').write('# Old address\n\nRedirects subversiv-rec.offbeaters.de to https://subvrsv.de/subversiv-rec/. Never delete the file CNAME.\n')
print(n,'redirect pages')
