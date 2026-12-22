import json,re,html
S='/home/claude/sv/src/'
t=json.load(open(S+'Daten/texte-komplett.json')); m=json.load(open(S+'Daten/bilder-zuordnung.json'))
media={x['id']:x['source_url'] for x in t['media']}
def base(u): return re.sub(r'-\d+x\d+(?=\.\w+$)','',re.sub(r'^https?://[^/]+/','',u))
def tx(h):
    h=re.sub(r'<(script|style)[\s\S]*?</\1>','',h)
    h=re.sub(r'\[/?vc_[^\]]*\]','\n\n',h)
    h=re.sub(r'\s*\n\s*','\n',h)
    h=re.sub(r'<br\s*/?>','\n',h);h=re.sub(r'</(p|h\d|div|ul|ol|table)>','\n\n',h);h=re.sub(r'</(li|tr)>','\n',h)
    h=html.unescape(re.sub('<[^>]+>','',h)).replace('\xa0',' ').replace('\u200e','').replace('\ufeff','')
    h=re.sub(r'[ \t]+',' ',h);h=re.sub(r' *\n *','\n',h);return re.sub(r'\n{3,}','\n\n',h).strip()
def cat(p): 
    for i,n in((67,'sv'),(115,'cd'),(118,'co'),(26,'mix')):
        if i in p['categories']: return n
    return 'news'
def split(s):
    a=re.search(r'\bTracklist(ing)?\b:?',s); d=re.search(r'\n\s*Details\b:?|(?<=\w)Details\s*\n|\bLabel ?:',s)
    cuts=[len(s)]
    if a: cuts.append(a.start())
    if d: cuts.append(d.start())
    intro=s[:min(cuts)]
    tr=''
    if a:
        e=d.start() if d and d.start()>a.start() else len(s)
        tr=s[a.end():e]
    det=s[d.start():] if d else ''
    return intro.strip(),[l.strip() for l in tr.split('\n') if l.strip()],det.strip()
posts=[]
for p in t['posts']:
    title=html.unescape(re.sub('<[^>]+>','',p['title']['rendered'])).replace('\u200e','').replace('\xa0',' ');title=re.sub(r'\s+',' ',title).strip()
    s=tx(p['content']['rendered']);i,tr,d=split(s)
    cv=m.get(base(media.get(p['featured_media'],'x')),{}).get('file')
    links=re.findall(r'href="([^"]+)"',p['content']['rendered']); em=re.findall(r'<iframe[^>]+src="([^"]+)"',p['content']['rendered'])
    posts.append(dict(id=p['id'],slug=p['slug'],date=p['date'][:10],title=title,cat=cat(p),intro=i,tracks=tr,det=d,cover=cv,links=links,embeds=[html.unescape(e) for e in em]))
if __name__=='__main__':
    json.dump(posts,open('/home/claude/sv/posts.json','w'),ensure_ascii=False,indent=1)
