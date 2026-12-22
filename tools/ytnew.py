import json,subprocess,re,html,time,os
# newest regular video (no Shorts) of each artist's official YouTube channel -> yt/ID.jpg + tools/ytnew.json
def get(u): return subprocess.run(['curl','-sSL','-m','30','-A','Mozilla/5.0','-w','\n%{http_code}',u],capture_output=True,text=True).stdout.rpartition('\n')
L=json.load(open('tools/links.json'));O={}
for i,v in L.items():
    u=v.get('yt')
    if not u: continue
    m=re.search(r'/channel/(UC[\w-]{22})',u);c=m[1] if m else None
    if not c:
        m=re.search(r'/user/([^/?]+)',u)
        q='user='+m[1] if m else None
        if not q: print(i,'no id in',u);continue
    else: q='channel_id='+c
    b,_,s=get('https://www.youtube.com/feeds/videos.xml?'+q);time.sleep(.5)
    if s!='200': print(i,u,s);continue
    for e in re.findall(r'<entry>(.*?)</entry>',b,re.S):
        if '/shorts/' in e: continue
        vid=re.search(r'<yt:videoId>([^<]+)',e)[1];t=html.unescape(re.search(r'<title>([^<]*)',e)[1]);d=re.search(r'<published>([^<]{10})',e)[1]
        f='yt/%s.jpg'%vid
        for k in('maxresdefault','sddefault','hqdefault'):
            r=subprocess.run(['curl','-sS','-m','30','-o',f,'-w','%{http_code}','https://i.ytimg.com/vi/%s/%s.jpg'%(vid,k)],capture_output=True,text=True).stdout
            if r=='200': break
        ch=html.unescape((re.search(r'<author>\s*<name>([^<]*)',b) or ['',''])[1])
        O[i]=dict(id=vid,title=t,date=d,channel=ch);print(i,ch,'|',d,t);break
json.dump(O,open('tools/ytnew.json','w'),ensure_ascii=False,indent=1);print(len(O),'videos')
