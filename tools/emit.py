import subprocess
from render import *
from concurrent.futures import ThreadPoolExecutor
css=open(ROOT+'tools/style.css').read();js=open(ROOT+'tools/app.js').read()
F=ROOT+'npm/node_modules/@fontsource/';fonts=re.findall(r'FONT/([\w-]+\.woff2)',css);fp=lambda f:F+('anton' if f[0]=='a' else 'cousine')+'/files/'+f
def sharepic(src,out):
    "1200x630 preview: whole picture on its own blurred, darkened backdrop"
    from PIL import ImageFilter,ImageEnhance
    a=Image.open(src if src[0]=='/' else SRC+src).convert('RGBA');k=Image.new('RGBA',a.size,'black');k.alpha_composite(a);a=k.convert('RGB')
    s=max(1200/a.width,630/a.height);z=a.resize((int(a.width*s/8)+1,int(a.height*s/8)+1)).filter(ImageFilter.GaussianBlur(6));x,y=(z.width-150)//2,(z.height-78)//2
    bg=ImageEnhance.Brightness(z.crop((x,y,x+150,y+79))).enhance(.4).resize((1200,630),Image.BICUBIC)
    s=min(1120/a.width,590/a.height);a=a.resize((int(a.width*s),int(a.height*s)),Image.LANCZOS);bg.paste(a,((1200-a.width)//2,(630-a.height)//2))
    os.makedirs(os.path.dirname(out),exist_ok=True);bg.save(out,quality=80,optimize=False)
RS_={'release/%s/'%r['slug']:r for r in R};AS_={'artist/%s/'%a['slug']:a for a in ART}
ORG_={'@type':'Organization','@id':'https://subvrsv.de/#org','name':'SUBVRSV*RTS','url':'https://subvrsv.de/','logo':BASE+'icon-192.png','email':'info@subvrsv.de','sameAs':['https://www.instagram.com/subversivrec/','https://www.instagram.com/subversiv_arts/','https://www.instagram.com/stoich_project/','https://www.instagram.com/xndl/']}
def ldj(*n): return '<script type="application/ld+json">%s</script>'%json.dumps({'@context':'https://schema.org','@graph':list(n)},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def dg_(k,i): return ['https://www.discogs.com/%s/%s'%(k,i)] if i else []
def ldm(path,g,img):
    "structured data: what Yoast wrote before, plus albums and artists. Information only, never an Offer"
    u=BASE+path;n=[]
    if not path: n=[ORG_,{'@type':'WebSite','name':'SUBVERSIV*REC.','url':BASE,'inLanguage':'en','description':g['desc'],'publisher':{'@id':ORG_['@id']}}]
    elif path in RS_:
        r=RS_[path];d={'@type':'MusicAlbum','@id':u,'name':r['title'],'url':u,'image':img,'byArtist':{'@type':'MusicGroup','name':r['artist']}}
        s=next((a['slug'] for a in ART if a['name']==r['artist']),None)
        if s: d['byArtist']['url']=BASE+'artist/%s/'%s
        if r.get('year'): d['datePublished']=str(r['year'])
        if r.get('dg'): d['sameAs']=['https://www.discogs.com/'+str(r['dg'])]
        t=[x for x in r['tracks'] if x[0]!='n']
        if t: d['numTracks']=len(t);d['track']=[{'@type':'MusicRecording','position':i+1,'name':x[2]} for i,x in enumerate(t)]
        n=[d]
    elif path in AS_:
        a=AS_[path];l=LINKS.get(str(a['id']),{});d={'@type':'MusicGroup','@id':u,'name':a['name'],'url':u,'image':img}
        s=dg_('artist',a['id'])+[v for k,v in l.items() if isinstance(v,str) and v.startswith('http')]
        if s: d['sameAs']=s
        if a['main']: d['album']=[{'@type':'MusicAlbum','name':x['title'],'url':BASE+'release/%s/'%x['slug']} for x in a['main']]
        n=[d]
    if path:
        s=path.strip('/').split('/');m={'artist':('artists/','Artists'),'release':('releases/','Releases'),'news':('news/','News')}.get(s[0]) if len(s)==2 else None
        c=[('SUBVERSIV*REC.',BASE)]+([(m[1],BASE+m[0])] if m else [])+[(g['title'],u)]
        n.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':x,'item':y} for i,(x,y) in enumerate(c)]})
    return ldj(*n)
def meta(path,g,rel):
    s=BASE+('share/%s.jpg'%path.strip('/').replace('/','-') if path in SHARE else 'share/start2.jpg')
    return ('<link rel="canonical" href="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:site_name" content="SUBVERSIV*REC."><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'%(BASE+path,E_(g['desc']),BASE+path,s)
      +''.join('<link rel="preload" href="%sassets/%s-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>'%(rel,f) for f in ('anton','cousine'))
      +'<link rel="icon" href="%sfavicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="%sicon-192.png"><link rel="apple-touch-icon" href="%sapple-touch-icon.png">'%(rel,rel,rel)+ldm(path,g,s))
def back(path):
    s=path.strip('/').split('/')
    n={'artist':('artists/','All artists'),'release':('releases/','All releases'),'news':('news/','All news')}.get(s[0]) if len(s)==2 else None
    return '<a class="back" href="{{u:%s}}"><i></i><span>%s</span></a>'%n if n else ''
def enc_(src,mx,q):
    a=Image.open(src);a=a.convert('RGBA' if a.mode in('RGBA','LA','P') else 'RGB');a.thumbnail((mx,mx),Image.LANCZOS);b=io.BytesIO();a.save(b,'WEBP',quality=q,method=4);return b.getvalue()
import hashlib
VER=hashlib.sha1((css+js+json.dumps(IX)).encode()).hexdigest()[:8]
def site():
    shutil.rmtree(OUT,ignore_errors=True)
    def w(p,d):
        p=OUT+p;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(d if isinstance(d,bytes) else d.encode())
    with ThreadPoolExecutor(2) as ex: 
        for k,d in ex.map(lambda k:(k,enc_(*IMG[k][:3])),IMG): w(k,d)
    for f in set(fonts): w('assets/'+f,open(fp(f),'rb').read())
    w('assets/style.css',css.replace('FONT/',''));w('assets/app.js',js);w('assets/search.js','window.SVIX='+json.dumps(IX,ensure_ascii=False,separators=(',',':')))
    for p_,s_ in SHARE.items(): sharepic(s_,OUT+'share/%s.jpg'%p_.strip('/').replace('/','-'))
    w('share/start2.jpg',open(ROOT+'ig/share-start.jpg','rb').read())
    lg=Image.open(SRC+'Bilder/02_SUBVRSV-ARTS/sv-logo-round-120x120.webp').convert('RGBA')
    lg.resize((48,48),Image.LANCZOS).save(OUT+'favicon.ico',sizes=[(16,16),(32,32),(48,48)]);lg.resize((192,192),Image.LANCZOS).save(OUT+'icon-192.png')
    ap=Image.new('RGBA',(180,180),'black');l2=lg.resize((164,164),Image.LANCZOS);ap.alpha_composite(l2,(8,8));ap.convert('RGB').save(OUT+'apple-touch-icon.png')
    w('video/clown.mp4',open(ROOT+'clown.mp4','rb').read())
    for f,_ in IGV+EXTRAV: w('video/ig/%s.mp4'%f,open(ROOT+'ig/video/%s.mp4'%f,'rb').read())
    for f in have: w('audio/'+f,open(ROOT+'audio/'+f,'rb').read())
    def doc(path,g,depth):
        rel='../'*depth;x=header()+'<main id="main">'+back(path)+g['body']+'</main>'+footer()
        if not path: x=x.replace('{{u:}}','./')
        x=re.sub(r'\{\{u:([^}]*)\}\}',lambda m:(rel+m[1]) or './',x);x=re.sub(r'\{\{[im]:([^}]*)\}\}',lambda m:rel+m[1],x)
        x=x.replace('href="%s"'%(rel+path),'href="%s" aria-current="page"'%(rel+path)) if path else x
        x=re.sub(r'(<a class="btn"[^>]*>)([^<]* on )(Spotify|Apple Music|Amazon Music|Bandcamp|Subvert|Discogs|Instagram)(?=</a>)',r'\1<span class="vh">\2</span>\3',x)  # buttons show only the service, screen readers get the full text
        x=re.sub(r'<a ((?:[^>]*? )?)href="(https?://(?!subvrsv\.(?:github\.io|de)/)[^"]*)"',r'<a \1target="_blank" rel="noopener" href="\2"',x)
        return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s">%s<meta property="og:title" content="%s"><meta name="theme-color" content="#000000">%s<link rel="stylesheet" href="%sassets/style.css?v=VER_"></head><body class="%s">%s<script>window.SVURL=p=>"%s"+p</script><script src="%sassets/search.js?v=VER_"></script><script src="%sassets/app.js?v=VER_"></script></body></html>'.replace('VER_',VER)%(E_(g['title']+(' | Abstract hip hop label archive' if not path else ' | SUBVERSIV*REC.')),E_(g['desc']),'<meta name="robots" content="noindex">' if WIP or g.get('noindex') else '',E_(g['title']),meta(path,g,rel),rel,g['cls'] or 'sub-page',x,rel,rel,rel)
    for p,g in PG.items(): w(p+'index.html',doc(p,g,p.count('/')))
    # old WordPress addresses without a page of their own: tags, categories, sub-releases, special characters
    import urllib.parse as up
    have_=set(PG);t_=open(SRC+'Daten/seitenscan.json').read()
    old=sorted({m.rstrip('/') for m in re.findall(r'http://subversiv-rec\.offbeaters\.de/([a-z0-9%_-]+(?:/[a-z0-9%_-]+)*)/?"',t_) if not m.startswith(('wp-','feed','comments'))})
    sl={a['slug'] for a in ART};al={'d-stylez':'d-styles','otm':'o-t-m','shapeshifters':'the-shape-shifters','grouch':'the-grouch','mole':'the-mole'}
    fix={'releases/mmxiv-xndl':'release/xndl-mmxiv/','releases/offbeats-vol-1':'release/offbeats-vol-1/','releases/xndl-official-live-bootleg-stoich':'release/stoich-official-live-bootleg/','stoich-total-rejection-of-pleasure-order':'release/stoich-total-rejection-of-pleasure/'}
    nr=0
    for o in old:
        d=up.unquote(o)
        if os.path.exists(OUT+d+'/index.html'): continue
        if os.path.exists(OUT+o+'/index.html'): z=re.search(r'url=(?:\.\./)*([^"]*)"',open(OUT+o+'/index.html').read())[1]
        elif o in fix: z=fix[o]
        elif o.startswith('tag/'):
            s=al.get(o[4:],o[4:]);z='artist/%s/'%s if s in sl else 'releases/'
        elif o.startswith('category/'): z='news/' if 'news' in o else 'music/' if 'mixes' in o else 'releases/'
        elif o.startswith('releases/'): z='releases/'
        elif 'remix' in o or 'rmx' in o or 'emcees' in o: continue   # live remixes stay offline on purpose
        else: z=''
        if z and z not in have_: z='releases/'
        p='../'*(d.count('/')+1)+z
        w(d+'/index.html','<!DOCTYPE html><meta charset="utf-8"><title>SUBVERSIV*REC.</title><meta name="robots" content="noindex"><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0;url=%s"><a href="%s">SUBVERSIV*REC.</a>'%(BASE+z,p,p));nr+=1
    w('artist/edward-atlantis/index.html','<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=../ancient-mith/"><a href="../ancient-mith/">Edward Atlantis is Ancient Mith</a>')
    print('extra redirects',nr)
    k=open(ROOT+'tools/klammer.html',encoding='utf8').read()
    for a,b in KL.items(): k=k.replace('@@%s@@'%a,b).replace('@@%sF@@'%a,b.split('/')[-1])
    os.makedirs(ROOT+'root',exist_ok=True)
    m='<link rel="canonical" href="https://subvrsv.de/"><meta property="og:title" content="SUBVRSV*RTS"><meta property="og:description" content="SUBVRSV*RTS, the label of XNDL for concept art, video and visual design. With the archive of the abstract hip hop label SUBVERSIV*REC. and the music of STOICH, produced by XNDL."><meta property="og:url" content="https://subvrsv.de/"><meta property="og:image" content="https://subvrsv.de/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="@@R@@apple-touch-icon.png">'+ldj(ORG_,{'@type':'WebSite','name':'SUBVRSV*RTS','url':'https://subvrsv.de/','inLanguage':'en','publisher':{'@id':ORG_['@id']}})
    open(ROOT+'root/index.html','w',encoding='utf8').write(k.replace('@@META@@',m).replace('@@R@@','/subversiv-rec/'))
    shutil.copy(OUT+'favicon.ico',ROOT+'root/favicon.ico')
    shutil.copy(ROOT+'birds-web.mp4',ROOT+'root/birds.mp4');shutil.copy(ROOT+'birds.jpg',ROOT+'root/birds.jpg')
    os.makedirs(ROOT+'root/img',exist_ok=True)
    shutil.copy(ROOT+'ig/share-dach.jpg',ROOT+'root/share.jpg')
    shutil.copy(ROOT+'tools/dirt.webp',ROOT+'root/img/dirt.webp')
    for f in ('I1','I2','I5'): shutil.copy(OUT+KL[f],ROOT+'root/img/')
    pg=[p for p in PG if not PG[p].get('noindex')]
    w('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>%s</loc></url>'%(BASE+p) for p in pg)+'</urlset>')
    open(ROOT+'root/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://subvrsv.de/sitemap.xml\nSitemap: https://subvrsv.de/subversiv-rec/sitemap.xml\n')
    open(ROOT+'root/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://subvrsv.de/</loc></url></urlset>')
    nf=dict(title='Page not found',desc='',cls='',body=h1('404','This page does not exist. Use the search or go back to the start page.')+'<p class="c"><a class="btn" href="{{u:}}">Start page</a></p>')
    subprocess.run(['python3',ROOT+'tools/nf.py'],check=True)
    w('404.html',doc('404',nf,0).replace('<meta charset="utf-8">','<meta charset="utf-8"><base href="/subversiv-rec/"><meta name="robots" content="noindex">',1))
    # old WordPress addresses
    old={r['old']:'release/%s/'%r['slug'] for r in R if r['old']};old.update({P[i]['slug']:'news/%s/'%P[i]['slug'] for i in NEWS});old.update({'subversivrecords':'releases/','discography':'releases/','subversivarts':'arts/','2-4':'flyers/','subversiv-impressions':'people/','cognitive-defect-rec':'about/','videos':'music/'})
    for o,n in old.items():
        if o+'/' in PG: continue
        w(o+'/index.html','<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=../%s"><a href="../%s">This page has moved</a>'%(n,n))
    w('.nojekyll','')
    bad=0;files={os.path.relpath(os.path.join(d,f),OUT) for d,_,fs in os.walk(OUT) for f in fs}
    for f in files:
        if f.endswith('.html'):
            s=open(OUT+f).read();assert '{{' not in s,f
            for u in re.findall(r'(?:href|src|poster|data-src)="([^"#]+?)"',s):
                if re.match(r'https?:|mailto:',u):continue
                u=u.split('?')[0]
                if u.startswith('/subversiv-rec/'):u=os.path.relpath(u[16:] or '.',os.path.dirname(f) or '.')+('/' if u.endswith('/') else '')   # absolute address of our own site (404 page)
                q=os.path.normpath(os.path.join(os.path.dirname(f),u));q=(q+'/index.html').replace('./','',1) if u.endswith('/') else q
                if q not in files: bad+=1;print('BROKEN',f,u)
    print('files',len(files),'broken',bad,'MB',round(sum(os.path.getsize(OUT+f) for f in files)/1e6,1),'without audio',round(sum(os.path.getsize(OUT+f) for f in files if not f.startswith('audio'))/1e6,1))
def preview():
    D={};uri=lambda b,m:'data:%s;base64,'%m+base64.b64encode(b).decode()
    with ThreadPoolExecutor(2) as ex:
        for k,d in ex.map(lambda k:(k,enc_(IMG[k][0],IMG[k][3],IMG[k][4]) if IMG[k][3] else None),[k for k in IMG if not (k.startswith(('img/arts','img/flyers','img/people')) and not k.endswith('-s.webp'))]): D[k]=uri(d,'image/webp')
    os.makedirs(ROOT+'pv',exist_ok=True)
    subprocess.run('ffmpeg -v error -y -i clown.mp4 -vf scale=720:-2 -an -c:v libx264 -crf 31 -preset slow -movflags +faststart pv/clown.mp4',shell=True,cwd=ROOT,check=True)
    D['video/clown.mp4']=uri(open(ROOT+'pv/clown.mp4','rb').read(),'video/mp4')
    for f in sorted(have):
        subprocess.run('ffmpeg -v error -y -i audio/%s -t 40 -af afade=t=out:st=37:d=3 -ac 1 -b:a 48k pv/%s'%(f,f),shell=True,cwd=ROOT,check=True);D['audio/'+f]=uri(open(ROOT+'pv/'+f,'rb').read(),'audio/mpeg')
    hid=lambda p:'p-'+(p.strip('/').replace('/','-') or 'home')
    pages={}
    def conv(x):
        x=re.sub(r'\{\{u:([^}]*)\}\}',lambda m:'#'+hid(m[1]),x)
        x=re.sub(r'href="\{\{i:([^}]*)\}\}"',lambda m:'href="#" data-l="%s"'%m[1].replace('.webp','-s.webp'),x)
        x=re.sub(r'(src|poster)="\{\{[im]:([^}]*)\}\}"',lambda m:'data-%s="%s"'%('i' if m[1]=='src' else 'p',m[2]),x)
        return re.sub(r'data-src="\{\{m:([^}]*)\}\}"',r'data-src="\1"',x).replace('data-data-i=','data-src=')
    for p,g in PG.items(): pages[hid(p)]=[g['title'],g['cls'] or 'sub-page',conv(g['body'])]
    c=css
    for f in set(fonts): c=c.replace('FONT/'+f,uri(open(fp(f),'rb').read(),'font/woff2'))
    rt='''const IMGS=window.SVD,PAGES=window.SVP;window.SVPREVIEW=true;const hid=p=>'p-'+(p.replace(/\\/$/,'').replace(/\\//g,'-')||'home');window.SVURL=p=>'#'+hid(p);window.SVMEDIA=k=>IMGS[k];
const fill=r=>{r.querySelectorAll('[data-i]').forEach(e=>{e.src=IMGS[e.dataset.i];if(e.tagName==='SOURCE')e.parentNode.load()});r.querySelectorAll('[data-p]').forEach(e=>e.poster=IMGS[e.dataset.p]);r.querySelectorAll('[data-l]').forEach(e=>e.setAttribute('href',IMGS[e.dataset.l]))};
const go=()=>{const h=location.hash.slice(1);if(h==='main')return;if(h&&!PAGES[h]){const t=document.getElementById(h);t&&t.scrollIntoView();return}const g=PAGES[h||'p-home'];document.title=g[0];document.body.className=g[1];const m=document.getElementById('main');m.innerHTML=g[2];fill(m);const v=m.querySelector('video');if(v){v.muted=true;v.play().catch(()=>{})}scrollTo({top:0,behavior:'instant'});window.SVCLOSE&&window.SVCLOSE()};
fill(document.body);addEventListener('hashchange',go);'''
    J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    o='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SUBVERSIV*REC. website draft</title><meta name="claude:search" content="Draft of the new SUBVERSIV*REC. label archive website: start page with video, releases by year, an A to Z of artists with their own pages, galleries, music player and search. Black, red and white."><style>'+c+'</style></head><body class="home">'+conv(header())+'<main id="main"></main>'+conv(footer())+'<script>window.SVIX='+J(IX)+';window.SVP='+J(pages)+'</script><script>window.SVD='+J(D)+'</script><script>'+rt+'</script><script>'+js+'</script><script>go()</script></body></html>'
    open(ROOT+'vorschau.html','w').write(o);print('preview MB',round(len(o)/1e6,1),len(D))
if __name__=='__main__':
    if 'p' not in sys.argv[1:]: site()
    if 's' not in sys.argv[1:]: preview()
