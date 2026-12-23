# loads the extra release scans listed in dgimg.txt into covers/dg (id-n.jpg)
import urllib.request,os,time,sys
D='/home/claude/sv/covers/dg/';bad=[];n=0
for l in open('/home/claude/sv/tools/dgimg.txt'):
    p=l.split()
    for i,x in enumerate(p[1:],2):
        f=D+'%s-%d.jpg'%(p[0],i)
        if os.path.exists(f): continue
        a,b=x.split('^');s,t=b.split('~');h,w=s.split('x')
        u='https://i.discogs.com/%s/rs:fit/g:sm/q:90/h:%s/w:%s/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9%s.jpeg'%(a,h,w,t)
        try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read());n+=1
        except Exception as e: bad.append((p[0],i,str(e)))
        time.sleep(.25)
print(n,'geladen',bad)
