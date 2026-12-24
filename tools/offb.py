"builds offb/<domain>/: offbeaters.de and offbeaters.com send every visitor to https://subvrsv.de/"
import os
Z='https://subvrsv.de/'
def page(s):return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>SUBVRSV*RTS</title><link rel="canonical" href="%s">%s<meta name="viewport" content="width=device-width"><style>body{background:#000;color:#fff;font:16px monospace;padding:40px}a{color:#fff}</style></head><body><p>Moved to <a href="%s">subvrsv.de</a></p></body></html>'%(Z,s,Z)
for d in('offbeaters.de','offbeaters.com'):
    o='/home/claude/sv/offb/%s/'%d;os.makedirs(o,exist_ok=True)
    open(o+'index.html','w').write(page('<meta http-equiv="refresh" content="0;url=%s">'%Z))
    open(o+'404.html','w').write(page('<script>location.replace("%s")</script>'%Z))
    open(o+'CNAME','w').write(d+'\n');open(o+'.nojekyll','w').close()
    open(o+'README.md','w').write('# %s\n\nRedirects %s to %s. Never delete the file CNAME.\n'%(d,d,Z))
