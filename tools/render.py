from build import *
E_=esc
WIP=False
IG=json.load(open('/home/claude/sv/ig/posts.json'))  # all posts of @xndl, newest first, filled by tools/insta_posts.py
# Instagram´ism videos: (file in ig/video without extension, title). Newest first. Rule: only posts/stories tagged #xndl #subversivrec #subversivrts #stoichproject
IGV=[('confusion-tribute','Offbeat Turntable Mechanics - A tribute to conFUSION'),('DE2lAtYMO-n','XNDL - Nostalgie'),('DEr5UeAsk19','XNDL - Solitary'),('DNb0VlgMT9C','XNDL - Death in February')]
EXTRAV=[('stoich-new-tracks-reel','STOICH - New tracks (reel)'),('DgkBaP7x-Ob','STOICH - Operation W-E-I-R-D-O (edit)'),('confusion-tribute','Offbeat Turntable Mechanics - A tribute to conFUSION')]  # used in news posts only
def igp():
    o=''
    for k,p in enumerate(IG):
        j=ROOT+'ig/posts/%s.jpg'%p['code'];w,h=Image.open(j).size;ti=(p['cap'].split('\n')[0].strip() or 'Post')[:90]
        o+='<a'+(' hidden' if k>=12 else '')+' style="--r:%.4f" href="https://www.instagram.com/p/%s/"><img src="%s" alt="%s" loading="lazy">%s</a>'%(w/h,p['code'],im(j,'img/ig/%s.webp'%p['code'],900,80,300,55),E_('Instagram: '+ti),'<i></i>' if p['video'] else '')
    return o
def igv(L=IGV):
    o=''
    for f,ti in L:
        j=ROOT+'ig/video/%s.jpg'%f;w,h=Image.open(j).size
        o+='<figure style="--r:%.4f"><button type="button" data-v="{{m:video/ig/%s.mp4}}" aria-label="Play video: %s"><img src="%s" alt="" loading="lazy"><i></i></button><figcaption>%s</figcaption></figure>'%(w/h,f,E_(ti),im(j,'img/video/ig-%s.webp'%f,1280,80,480,55),E_(ti))
    return '<div class="igv">%s</div>'%o if o else ''
# absolute address, needed for link previews. Change when the domain moves
BASE='https://subvrsv.de/subversiv-rec/'
SHARE={}  # page path -> image for link previews
IMG={}   # key -> (source, maxsize, quality, preview maxsize, preview quality)
def im(src,key,mx,q=80,pm=None,pq=None): IMG[key]=(src,mx,q,pm or mx,pq or q);return '{{i:%s}}'%key
def cov(path,big=False):
    k='img/cover/'+slug(os.path.splitext(os.path.basename(path))[0]);path=path if path[0]=='/' else SRC+path
    if big: return im(path,k+'-l.webp',900,82,440,60)
    return im(path,k+'.webp',440,78,330,58)
def cover(r,big=False):
    if r['cover']: return '<img src="%s" alt="%s" loading="lazy" decoding="async">'%(cov(r['cover'],big),E_(r['artist']+' - '+r['title']+', cover'))
    return '<span class="nocover" aria-hidden="true"><b>%s</b><i>%s</i></span>'%(E_(r['artist']),E_(r['title']))
def tile(r,note=''):
    return '<a class="tile" href="{{u:release/%s/}}" data-cat="%s" data-y="%s"><span class="sq">%s</span><strong>%s</strong><em>%s</em>%s</a>'%(r['slug'],r['cat'],r['year'] or 'x',cover(r),E_(r['title']),E_(r['artist'])+(' '+str(r['year']) if r['year'] else ''),note)
SOC=[('Instagram','https://www.instagram.com/subversivrec','M15 5h18a10 10 0 0 1 10 10v18a10 10 0 0 1-10 10H15A10 10 0 0 1 5 33V15A10 10 0 0 1 15 5zm0 4a6 6 0 0 0-6 6v18a6 6 0 0 0 6 6h18a6 6 0 0 0 6-6V15a6 6 0 0 0-6-6zm9 5.500a9.500 9.500 0 1 1 0 19 9.500 9.500 0 0 1 0-19zm0 4a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11zM34.500 11a2.500 2.500 0 1 1 0 5 2.500 2.500 0 0 1 0-5z'),
('YouTube','https://www.youtube.com/user/xndl','M10 9h28a7 7 0 0 1 7 7v16a7 7 0 0 1-7 7H10a7 7 0 0 1-7-7V16a7 7 0 0 1 7-7zm10 8v14l12-7z'),
('SoundCloud','https://soundcloud.com/xndl','M3 27h2v8H3zm4-4h2v13H7zm4-2h2v15h-2zm4 1h2v14h-2zm4-7h2v21h-2zm4-2c1-.6 2.500-1 4-1a10 10 0 0 1 9.800 8.200A8 8 0 1 1 38 36H23z')]
def svg(d,l): return '<svg viewBox="0 0 48 48" role="img" aria-label="%s"><path fill="currentColor" fill-rule="evenodd" d="%s"/></svg>'%(l,d)
LOGO=lambda:im(SRC+'Bilder/02_SUBVRSV-ARTS/sv-logo-round-120x120.webp','img/logo.webp',120,95)
def header(): return '''<a class="skip" href="#main">Skip to content</a><header id="top"><a class="logo" href="{{u:}}"><img src="%s" width="56" height="56" alt="SUBVERSIV*REC. home"></a>
<button id="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><a class="hm" href="{{u:}}" aria-label="Home" title="Home"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.200" stroke-linejoin="miter" d="M3 11.500 12 4l9 7.500M5.500 10v10h4.800v-6h3.400v6h4.800V10"/></svg><span>Home</span></a><a href="{{u:releases/}}">Releases</a><a href="{{u:artists/}}">Artists</a><a href="{{u:arts/}}">SUBVRSV*RTS</a><a href="{{u:about/}}">About</a>
<span class="dd"><button aria-expanded="false">Media</button><span><a href="{{u:music/}}">music &amp; videos</a><a href="{{u:people/}}">people</a><a href="{{u:flyers/}}">flyers &amp; artwork</a><a href="{{u:news/}}">news</a></span></span>
<span class="dd"><button aria-expanded="false">External</button><span><a href="https://open.spotify.com/playlist/4PLXSY5QTFoOuBzYRHa3lU">spotify</a><a href="https://www.youtube.com/user/xndl/playlists">youtube</a><a href="https://www.instagram.com/xndl">Instagram (XNDL)</a><a href="https://xndl.bandcamp.com/">bandcamp</a><a href="https://www.discogs.com/label/7301-subversivrec">discogs</a></span></span></nav>
<button id="find" aria-label="Search the archive"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.500" d="M10 3a7 7 0 1 1 0 14 7 7 0 0 1 0-14zm5 12 6 6"/></svg></button></header>'''%LOGO()
def footer(): return '''<footer><div class="soc">%s</div><div class="fb"><img src="%s" width="40" height="40" alt=""><p>Copyright © 2002-2026 SUBVERSIV*REC / OFFBEAT*NET</p><p><a href="{{u:imprint/}}">Imprint</a> <a href="{{u:privacy/}}">Privacy</a></p></div></footer>
<div id="search" role="dialog" aria-modal="true" aria-label="Search the archive" hidden><div class="sbox"><label for="q">Search artists, releases, tracks or catalogue numbers</label><input id="q" type="search" autocomplete="off" placeholder="e.g. Bleubird"><button id="sclose">Close</button><div id="res" aria-live="polite"></div></div></div>'''%(''.join('<a href="%s">%s</a>'%(u,svg(d,n)) for n,u,d in SOC),LOGO())
PG={}
_L={'XNDL':'artist/xndl/','STOICH':'artist/stoich/','DRUNKEN CHILD':'artist/drunken-child/','Drunken Child':'artist/drunken-child/','SUBVRSV*RTS':'arts/','SUBVRSV*RTS':'arts/','Buck65':'artist/buck-65/'}
for _a in ART:
    _n=_a['name']
    if (' ' in _n and len(_n)>6) or len(_n)>=8:
        _L.setdefault(_n,'artist/%s/'%_a['slug']);_L.setdefault(_n.upper(),'artist/%s/'%_a['slug'])
_RX=re.compile(r'(?<![\w@/.*#-])(%s)(?![\w*])'%'|'.join(re.escape(html.escape(k,quote=False)) for k in sorted(_L,key=len,reverse=True)))
# names of all artists that have a page, plus other spellings found in the texts. No page, no link.
AMB={'alias','calm','circus','conspiracy','demune','desolate','deviant','die','dublin','elusive','epic','epstein','gordon','helix','kareem','kashmir','longevity','loki','matre','mercury','miles','mystified','nomad','orphan','passage','peace','penny','proteus','raj','soda','sole','subtitle','syntax','time','why?','zet','mole','thesis','omid','murs','iami','kegs','cyne','soso'}
NAMES={a['name'].lower():a['slug'] for a in ART}
NAMES.update({k:v for k,v in {'otm':'o-t-m','offbeat turntable mechanics':'o-t-m','buck65':'buck-65','the shapeshifters':'the-shape-shifters','shapeshifters':'the-shape-shifters','shape shifters':'the-shape-shifters','noah 23':'noah23','disflex6':'disflex-6','k-the-???':'k-the-i','kommissar hjuler':'kommissar-hjuler-und-frau','the bommar monk':'bomarr-monk','the bomarr monk':'bomarr-monk','nuccini':'nuccini','anonymous inc':'anonymous-inc','ngafish':'ngafsh','scott da ross':'scott-da-ros','thesis':'thesis-sahib','mole':'the-mole','dday_one':'dday-one','luckyiam':'luckyiampsc','mattr':'mattr','the farthest artist':'the-farthest-artists'}.items() if v in {a['slug'] for a in ART}})
_nr=re.compile(r'(?<![\w@/.*])(%s)(?![\w*@]|\.(?:com|de|bandcamp))'%'|'.join(re.escape(html.escape(k,quote=False)) for k in sorted(NAMES,key=len,reverse=True)),re.I)
_U={html.escape(k,quote=False):v for k,v in NAMES.items()}
def me(b,path):
    st=[];o=[]
    def sub(m):
        k=m[1].lower();s=_U[k];t=m.string
        if path=='artist/%s/'%s: return m[0]
        if k=='die' and t[m.end():].lstrip().startswith('Young'): return m[0]
        if html.unescape(k) in AMB:
            if not path.startswith(('release/','artist/')) or m[1][0]!=m[1][0].upper(): return m[0]
            pre=t[:m.start()].rstrip();post=t[m.end():].lstrip()
            if not (re.search(r'(,|feat\.?|&amp;|\bby|\band|\+|/|\()$',pre,re.I) or post.startswith((',','&amp;','+')) or (not pre and post[:1] in '–-')): return m[0]
        return '<a class="me" href="{{u:artist/%s/}}">%s</a>'%(s,m[1])
    for t in re.split(r'(<[^>]+>)',b):
        if t.startswith('<'):
            m=re.match(r'<(/?)(a|button|h1|script|style|svg|label)\b',t)
            if m: st.pop() if m[1] and st else (None if m[1] else st.append(m[2]))
            o.append(t)
        else: o.append(t if st else _nr.sub(sub,t))
    return ''.join(o)
def cut_(s,n=158):
    s=re.sub(r'\s+',' ',s).strip();return s if len(s)<=n else s[:n-1].rsplit(' ',1)[0].rstrip(' ,.;:-')+'…'
def adesc(a):
    t=list(dict.fromkeys([x['title'] for x in a['main']]+[x[0]['title'] for x in a['on']]))
    return cut_('%s in the archive of the abstract hip hop label SUBVERSIV*REC. %s: %s.'%(a['name'],'Releases and tracks' if len(t)>1 else 'Release',', '.join(t[:4])))
def rdesc(r):
    d=r['artist']+' - '+r['title']+(' (%s)'%r['year'] if r.get('year') else '')+'. '+', '.join(v for k,v in r['det'][:2])
    t=[x[2] for x in r['tracks'] if x[0]!='n']
    return cut_(d+('. Tracks: '+', '.join(t) if t and len(d)<120 else ''))
NOIDX=('imprint/','privacy/','people/')   # not for search engines: noindex and not in the sitemap
def page(path,title,desc,body,cls=''):
    body=me(body,path); PG[path]=dict(title=title,desc=desc,body=body,cls=cls,noindex=path in NOIDX)
from fontTools.ttLib import TTFont as _TF
import glob as _g
_f=[_TF(p) for p in [ROOT+'npm/node_modules/@fontsource/anton/files/anton-%s-400-normal.woff2'%x for x in ('latin','latin-ext')]]
def _w(t):
    n=0
    for ch in t.upper():
        for f in _f:
            g=f.getBestCmap().get(ord(ch))
            if g: n+=f['hmtx'][g][0]/f['head'].unitsPerEm;break
        else: raise SystemExit('Anton glyph missing: '+ch)
    return n
def _lw(t):
    "width of the longest word, so a title always fits the screen"
    m=0
    for x in re.split(r'[\s-]+',html.unescape(re.sub(r'<[^>]+>','',t))):
        try: m=max(m,_w(x))
        except SystemExit: m=max(m,len(x)*.5)
    return m or 1
def h1(t,sub=''): return '<h1 class="big ttl" style="--lw:%.3f"><span>%s</span></h1>'%(_lw(t),t)+(('<p class="sub">%s</p>'%sub) if sub else '')
def pv(src,key): return '<img src="%s" alt="" loading="lazy" decoding="async">'%im(src,key,1280,78,480,55)
def emb(attr,ti,img,verb,site,url): 
    if not img: return '<div class="emb"><button %s data-n="%s"><b>%s</b><span>%s. This loads content from %s.</span></button><a class="ext" href="%s">Open on %s</a></div>'%(attr,E_(ti),E_(ti),verb,site,url,site)
    return '<div class="emb pic"><button %s data-n="%s" aria-label="%s: %s">%s<i></i></button><div class="cap"><b>%s</b><span>Loads from %s after your click. <a href="%s">Open on %s</a></span></div></div>'%(attr,E_(ti),verb,E_(ti),img,E_(ti),site,url,site)
def yt(i,ti,extra=''): return emb('data-yt="%s"'%i,ti,pv(ROOT+'yt/%s.jpg'%i,'img/video/%s.webp'%i),'Play video','YouTube','https://www.youtube.com/watch?v='+i)
BCOV={'1513443736':ROOT+'covers/bc-schattenwelten.jpg','1217097490':ROOT+'covers/bc-spitshine.jpg'}
def bc(i,ti):
    c=next((r['cover'] for r in R if r['bc']==i and r['cover']),None) or BCOV.get(i)
    x=emb('data-bc="%s"'%i,ti,'<img src="%s" alt="" loading="lazy" decoding="async">'%cov(c,True) if c else '','Open player','Bandcamp',BCURL[i])
    return x.replace('class="emb pic"','class="emb pic bcq"')
def cr_(r):
    L=CR.credits(r)
    if not L: return ''
    n_=lambda n:linkart(n,r['id'])[0]
    return '<h2>Credits</h2><dl class="cr">%s</dl>'%''.join('<div><dt>%s</dt><dd>%s</dd></div>'%(E_(k),', '.join(n_(n)+(' <small>(%s)</small>'%E_(p) if p else '') for n,p in v)) for k,v in L)
def scan(r):
    S=CR.scans(r)
    if not S or not r['cover']: return ''
    g=[(cov(r['cover'],True),cov(r['cover']),'cover')]+[(im(f,'img/scan/%s.webp'%os.path.basename(f)[:-4],900,82),im(f,'img/scan/%s-s.webp'%os.path.basename(f)[:-4],200,74),'picture %d'%i) for i,f in enumerate(S,2)]
    return '<div class="gal rg">%s</div><p class="gn">%d pictures</p>'%(''.join('<a href="%s"%s><img src="%s" loading="lazy" decoding="async" alt="%s"></a>'%(a,' hidden' if c=='cover' else '',b,E_(r['artist']+' - '+r['title']+', '+c)) for a,b,c in g),len(g))
def tl(r):
    o='';au=AUD.get(r['id'],{});n=0
    for k,pos,x,h in r['tracks']:
        if k=='h': o+='<li class="grp">%s</li>'%h;continue
        if k=='n': o+='<li class="note">%s</li>'%h;continue
        n+=1;f=au.get(n);b=''
        if f and f in have: b='<button class="pl" data-src="{{m:audio/%s}}" data-t="%s" aria-label="Play %s"></button>'%(f,E_((r['artist'] if r['artist']!='Various' else '')+' - '+re.sub('<[^>]+>','',x) if r['artist']!='Various' else x),E_(x))
        o+='<li%s><span class="pos">%s</span><span>%s</span>%s</li>'%(' class="has"' if b else '',pos,h,b)
    return '<ol class="tl">%s</ol>'%o if o else ''
PK={'XNDL':'XNDL-Press-Kit-2026','STOICH':'STOICH-Press-Sheet','Gunporn':'GUNPORN-Press-Sheet','Rushya':'RUSHYA-Press-Sheet'}
def pk(n): return ('<a class="btn" href="https://xndl.de/">www.xndl.de</a><a class="btn" href="https://xndl.de/press/">XNDL press kit</a>' if n=='XNDL' else '')+('<a class="btn" href="https://xndl.de/press/%s.pdf">%s press kit (PDF)</a>'%(PK[n],n if n in('XNDL','STOICH') else n.upper()) if n in PK else '')
def pkr(r):
    s=r['slug'];return pk('Gunporn' if s.startswith('gunporn-') else 'STOICH' if 'stoich' in s else 'Rushya' if 'rushya' in s else '')
LAB={'sv':'SUBVERSIV*REC.','cd':'COGNITIVE*DEFECT REC.','co':'Co-operations'}
Rs=sorted(R,key=lambda r:(-(r['year'] or 0),r['cat'],r['no'],r['title']))
# ---- releases
cnt={c:sum(r['cat']==c for r in R) for c in LAB}
ys=sorted({r['year'] for r in R if r['year']},reverse=True)
page('releases/','Releases','Every record, CD, tape and digital release of SUBVERSIV*REC. and COGNITIVE*DEFECT REC.',h1('SUBVERSIV*RECORDS','The label released records from 2002 to 2007. COGNITIVE*DEFECT REC. followed, and since 2022 the catalogue continues with STOICH.')+'<div class="az yrs" role="group" aria-label="Filter by year"><button aria-pressed="true" data-y="">All years</button>%s%s</div><div class="filt" role="group" aria-label="Filter by label"><button aria-pressed="true" data-f="">All labels</button>%s</div><p class="count" aria-live="polite">%d releases</p><div class="grid rels">%s</div><p class="c none" hidden>No release matches this year and label. Choose “All years” or “All labels”.</p>'%(''.join('<button aria-pressed="false" data-y="%d">%d</button>'%(y,y) for y in ys),'<button aria-pressed="false" data-y="x">Undated</button>' if any(not r['year'] for r in R) else '',''.join('<button aria-pressed="false" data-f="%s">%s</button>'%(c,LAB[c]) for c in LAB),len(R),''.join(tile(r,'<em>%s</em>'%E_(r['no']) if r['no'] else '') for r in Rs)))
SUBV={'xndl-uar-extended-edition':'https://www.subvert.fm/xndl/uar'}  # releases that are only on Subvert
def stream(r):
    sp,ap,az=STREAM.get(r['id'],(None,)*3)
    return ''.join('<a class="btn" href="%s">Listen on %s</a>'%(u,n) for u,n in ((sp and 'https://open.spotify.com/album/'+sp,'Spotify'),(ap and 'https://music.apple.com/album/'+ap,'Apple Music'),(az,'Amazon Music')) if u)
for r in R:
    dg='https://www.discogs.com/'+r['dg'] if r['dg'] else ''
    det=[d for d in r['det']];
    if r['no'] and not any(r['no'].replace('|','')[:6] in v.replace('|','') for k,v in det): det.insert(1,('Catalogue no.',r['no']))
    ck=dict(CR.credits(r));det=[d for d in det if not(d[0] in('Artwork','Audio mastering','Audio-mastering','Audio Mastering') and ('Artwork' if d[0]=='Artwork' else 'Mastered by') in ck)]
    if not det: det=[('Section',LAB[r['cat']])]+([('Released',str(r['year']))] if r['year'] else [])
    body='<article class="rel"><div class="rc'+(' zo' if CR.scans(r) and r['cover'] else '')+'">%s</div><div class="rt"><h1>%s</h1><p class="by">%s</p><dl>%s</dl>%s</div><div class="rx">%s%s</div><div class="ry">%s</div></article>'%(cover(r,True)+scan(r),E_(r['title']),r['ahtml'],''.join('<div><dt>%s</dt><dd>%s</dd></div>'%(E_(k),E_(v)) for k,v in det),stream(r)+('<a class="btn" href="%s">Listen on Subvert</a>'%SUBV[r['id']] if r['id'] in SUBV else '')+('<a class="btn" href="%s">View on Discogs</a>'%dg if dg else '')+pkr(r),'<h2>About this release</h2>'+paras(r['intro']) if r['intro'].strip() else '',cr_(r)+(bc(r['bc'],r['title']) if r['bc'] else '')+''.join(yt(i,n) for i,n,_ in YT if (r['id']=='stoich-bibbity' and i=='3ZcyCF6CHoQ')or(r['id']=='stoich-rejection-of-pleasure-lp' and i=='-pdzPsW1jX4')or(r['id']==2314 and i=='Qq9grLe5x_U')or(r['id']==2311 and i=='_AAv5chhGyw')or(r['id']=='stoich-total-rejection-of-pleasure' and i in('eb8S3-XcEGs','PGFUTDsfkN8'))or(r['id']==2289 and i in('QQg-KNOpa7Q','GVzSgi-pvrA'))),('<h2>Tracklist</h2>'+tl(r)) if r['tracks'] else '')
    if r['cover']: SHARE['release/%s/'%r['slug']]=r['cover']
    page('release/%s/'%r['slug'],r['title']+' by '+r['artist'],rdesc(r),body)
# ---- artists
def key(a): 
    c=re.sub(r'^the ','',a['name'].lower())[0].upper();return c if c.isalpha() else '#'
OWN=['XNDL','STOICH','Drunken Child','O.T.M.']
let={}
for a in ART: let.setdefault(key(a),[]).append(a)
L=sorted(let,key=lambda c:(c!='#',c))
def fit(cls,*lines):
    "each line set to the full width of the box"
    return '<p class="fit %s">%s</p>'%(cls,' '.join('<span%s style="--w:%.4f">%s</span>'%(' class="mac"' if re.search('[ŪÄÖÜ]',l) else '',_w(l),E_(l)) for l in lines))
page('artists/','Artists','%d artists from the SUBVERSIV*REC. archive, each with releases, tracks and Discogs profile.'%len(ART),h1('Artists')+'<div class="az" role="group" aria-label="Filter by first letter"><button aria-pressed="true" data-l="">All</button>%s</div>'%''.join('<button aria-pressed="false" data-l="%s">%s</button>'%(c,c) for c in L)+'<ul class="wall">%s</ul>'%' '.join('<li data-l="%s"><a href="{{u:artist/%s/}}">%s</a></li>'%(key(a),a['slug'],E_(a['name'])) for a in ART)+'<div class="letters">'+fit('r','Visual & Motion','Design')+'<p class="mid jus">Gordon (Project Mooncircle), <b>Andy K,</b> Chojin, <b>Thesis Sahib,</b> La Mano Fria (Beta Bodega Coalition), <b>Pierre_Enorm,</b> XNDL, <b>Profanity State,</b> F. Zimmer &amp; many more</p>'+fit('r','Thanks a lot for','your support, music','and creativity!')+'</div>','wide sub-page')
bio_x=''.join('<p>%s</p>'%E_(x) for x in ["XNDL is a producer, DJ, turntablist and sound designer from Augsburg, Germany. He has been collecting music since he was about five years old.", "The collection spans records, CDs and tapes. On top of that come 41 public playlists with thousands of songs from close to 100 genres. There is only one rule: it has to be extreme or special. Black metal, thrash, death and doom metal, sludge, hardcore and crust punk stand next to abstract hip hop, breakcore, drum and bass, early reggae, dark wave and gothic country.", "Behind the turntables since the nineties, first with his crew O.T.M., and producing since 2002, he makes music that sounds like the soundtrack to a film nobody dared to shoot: dark and electronic, with traces of hip hop, drum and bass, industrial, new wave and ambient.", "He produced GUNPORN, with Bleubird, Siaz, Nomad and Marcus Graap on the mics, and RUSHYA with ANCIENT MITH from Denver. With CFX he made dark, soundtrack-like electronic albums. Since 2022 he has been the producer of STOICH, with DRUNKEN CHILD from San Diego on vocals.", "The structures around the music are his own. He started the Offbeaters artist community in 1999, the Offbeat*Network in 2001 and, together with Matt of Vinylkingz, the label SUBVERSIV*REC. in 2002. He still runs its archive, and he is the head of SUBVRSV*RTS, his label for concept art, video and visual design.", "He has mastered numerous releases with artists like Botanica Del Jibaro, Shapeshifters, Anticon and Plague Language. And then there is XOX, his alter ego for strange cover versions, with a voice he never intended to have but unmistakably owns.", "He makes music for one person only: himself. By day he is a manager with two degrees in the tech and digital world of an international company. That pays the bills, so the music never has to. It owes nothing to trends, charts or algorithms.", "When the turntables are off, he plays shooters and survival games. In the old days he played Tactical Ops and Counter-Strike in leagues like the ESL."])
BIO={'XNDL':bio_x,'Ancient Mith':'<p>Ancient Mith, also known as Edward Atlantis, is a rapper from Denver. Together with XNDL he forms RUSHYA.</p>','STOICH':'<p>STOICH are an international Alternative / Post Hip-Hop project of DRUNKEN CHILD (raps/vocals) and XNDL (production, artwork and visuals), which started in summer 2022. One month later the first 4 track demo „official live bootleg“ incl. music videos was released.</p><p>The first album „Rejection Of Pleasure“ followed on CD and cassette in 2023 and on vinyl in 2024, dark green from SUBVERSIV*REC. and black as the US version from El Gran E Records in Texas. The next release „Tape Dust Manifesto: Field Notes From The Static Age“ is in the making.</p><p>Musically and in terms of content there are no restrictions. The spectrum extends from dark electronic productions to dub, reggae, jungle, illbient and glitch, but also classic boom bap or soundtrack-like classical sounds.</p>','Drunken Child':'<p>DRUNKEN CHILD is an indie rapper from San Diego. Together with XNDL he forms STOICH.</p>','O.T.M.':'<p>O.T.M. (Offbeat Turntable Mechanics) is the former turntablism crew of XNDL. Their track opens the first Offbeats compilation’s B-side era of 2002, and together they organised a couple of events and concerts such as the Tightclub series.</p>'}
BIO['O.T.M.']='<p>O.T.M. (Offbeat Turntable Mechanics) is the former turntablism crew of XNDL. They appear on the first Offbeats compilation from 2002 and organised a couple of events and concerts in the past, among them the Tightclub series.</p>'
LINKS=json.load(open(ROOT+'tools/links.json'));NEWV=json.load(open(ROOT+'tools/ytnew.json'))
NEWV.pop('108545',None)  # iCON the Mic King: channel is about marketing now
INSTA={'XNDL':'xndl','STOICH':'stoich_project','Drunken Child':'drunkenchild1212'}
PIC={'XNDL':'../covers/xndl-portrait2.jpg','STOICH':'Bilder/10_Instagram-Artworks/10-stoich-record-heads.webp'}
BCA={'XNDL':['2174483145','1513443736','731008013','2381009835','2876993078'],'STOICH':['993547199','4052991193','2029605769'],'Drunken Child':['1217097490']}
BCN={'2174483145':'UAR','1513443736':'Schattenwelten','731008013':'MMXIV','2381009835':'Still There','2876993078':'16bit','993547199':'Total Rejection Of Pleasure','4052991193':'Official Live Bootleg','2029605769':'Instrumentals #1','1217097490':'Spit Shine Derivatives'}
for a in ART:
    n=a['name'];sr=sorted(a['main'],key=lambda r:-(r['year'] or 0));on={}
    for r,x in a['on']: on.setdefault(r['slug'],(r,[]))[1].append(x)
    onl=sorted(on.values(),key=lambda q:-(q[0]['year'] or 0))
    b='<div class="ah%s">'%((' pic cut' if n=='STOICH' else ' pic') if n in PIC else '')+('<img src="%s" alt="%s">'%(im(SRC+('Bilder/05_STOICH/stoich-record-heads-cut.webp' if n=='STOICH' else PIC[n]),'img/stoich-cut.webp' if n=='STOICH' else 'img/artist-%s3.webp'%a['slug'] if n=='XNDL' else 'img/artist-%s.webp'%a['slug'],800,82,460,60),E_(n)) if n in PIC else '')+'<div>'+h1(E_(n))+('<p class="pb">%s</p>'%pk(n) if n in PK else '')+BIO.get(n,'')+('<a class="btn" href="https://open.spotify.com/artist/6tugvpeLZe0mYQezfqrJHz">Listen on Spotify</a><a class="btn" href="https://music.apple.com/artist/stoich/1634535093">Listen on Apple Music</a>' if n=='STOICH' else '')+(lambda l:('<a class="btn" href="%s">Follow on Instagram</a>'%E_(l['ig']) if l.get('ig') else '')+('<a class="btn" href="%s">Listen on Bandcamp</a>'%E_(l['bc']) if l.get('bc') and n not in INSTA else ''))({'ig':'https://www.instagram.com/%s/'%INSTA[n]} if n in INSTA else LINKS.get(a['id'],{}))+({'XNDL':'<a class="btn" href="https://xndl.bandcamp.com/">Listen on Bandcamp</a>','STOICH':'<a class="btn" href="https://stoich.bandcamp.com/">Listen on Bandcamp</a>','Drunken Child':'<a class="btn" href="https://drunkenchild.bandcamp.com/">Listen on Bandcamp</a>'}.get(n,''))+('<a class="btn" href="https://www.discogs.com/artist/%s">%s on Discogs</a>'%(a['id'],E_(n)) if a['id'] else '')+'</div></div>'
    if n=='STOICH': b+='<section class="wst"><img src="%s" width="1080" height="1350" alt="XNDL and Drunken Child, together STOICH"><div class="letters">%s</div></section>'%(im(SRC+'Bilder/05_STOICH/stoich-duo-2026.webp','img/stoich-duo.webp',1350,80,640,60),fit('','Drunken Child','San Diego')+fit('r','XNDL','Augsburg')+fit('','America / Europe','since 2022'))
    if n=='STOICH': b+='<section class="nt"><h2>New track</h2><ol class="tl one"><li class="has"><span class="pos">1</span><span>Operation Weirdo (extended instrumental)</span><button class="pl" data-src="{{m:audio/stoich-operation-weirdo.mp3}}" data-t="STOICH - Operation Weirdo (extended instrumental)" aria-label="Play Operation Weirdo (extended instrumental)"></button></li></ol><p>First sign of life from the forthcoming release „Tape Dust Manifesto: Field Notes From The Static Age“. No date. No pressure. Done when it´s done.</p><p><a class="btn" href="{{u:news/stoich-working-on-new-tracks/}}">Watch the video</a><a class="btn" href="https://elgranerecords.bandcamp.com/album/total-rejection-of-pleasure-us-version">US version: El Gran E Records</a></p></section>'
    if n=='STOICH':
        sg=[r for r in sr if any(k=='Format' and 'Single' in v for k,v in r['det'])];sr=[r for r in sr if r not in sg]
        b+='<section><h2>Albums</h2><div class="grid five">%s</div></section><section><h2>Singles</h2><div class="grid five">%s</div></section>'%(''.join(map(tile,sr)),''.join(map(tile,sg)))
    if sr and n!='STOICH': b+='<section><h2>Releases</h2><div class="grid">%s</div></section>'%''.join(map(tile,sr))
    if onl: b+='<section><h2>%s</h2><ul class="app">%s</ul></section>'%('Also appears on' if sr else 'Appears on',''.join('<li><a class="th" href="{{u:release/%s/}}" tabindex="-1" aria-hidden="true">%s</a><div><a href="{{u:release/%s/}}"><strong>%s</strong></a><em>%s</em>%s</div></li>'%(r['slug'],cover(r),r['slug'],E_(r['title']),E_(r['artist'])+(' '+str(r['year']) if r['year'] else ''),''.join('<p>%s</p>'%E_(x[2]) for x in xs if x and x[0]=='t')) for r,xs in onl))
    vs=[v for v in YT if n in v[2]]
    if n in BCA: b+='<section><h2>Music</h2><div class="embs">%s</div></section>'%''.join(bc(i,BCN[i]) for i in BCA[n])
    nv=NEWV.get(a['id'])
    if nv and not vs: b+='<section><h2>Latest video</h2><div class="embs one">%s</div></section>'%yt(nv['id'],nv['title'])
    if vs: b+='<section><h2>Videos</h2><div class="embs">%s</div></section>'%''.join(yt(v[0],v[1]) for v in vs)
    if n=='STOICH':
        g=''
        for f in ['10_Instagram-Artworks/00-stoich-mushroom-heads','05_STOICH/stoich-record-suit','10_Instagram-Artworks/05-stoich-eye-man','10_Instagram-Artworks/06-stoich-carrot-feet','10_Instagram-Artworks/00-a-stoich-pilgrims','02_SUBVRSV-ARTS/Cover-STOICH-Instrumentals1-e0','12_Instagram-Vinyl/00-vinyl-set','12_Instagram-Vinyl/08-tapes']:
            q=SRC+'Bilder/'+f+'.webp';w_,h_=Image.open(q).size;d_,m_=f.split('/');k='img/%s/%s'%({'10_Instagram-Artworks':'arts','02_SUBVRSV-ARTS':'arts','05_STOICH':'stoich','12_Instagram-Vinyl':'vinyl'}[d_],slug(m_));g+='<a href="%s"><img src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"></a>'%(im(q,k+'.webp',1200,80,0),im(q,k+'-s.webp',420,72,250,42),w_,h_,'Rejection Of Pleasure, vinyl and tape' if 'Vinyl' in d_ else 'STOICH artwork by XNDL')
        b+='<section class="qs"><blockquote>%s</blockquote><p>Drunken Child &amp; XNDL</p></section><section><h2>Artwork</h2><div class="gal">%s</div><p class="c"><a class="btn" href="{{u:arts/}}">More from SUBVRSV*RTS</a></p></section>'%('We’re not just making music; we’re crafting an experience. We want to engage our audience on a profound level, sparking conversations and emotions through our sonic expressions.',g)
    if n in PIC: SHARE['artist/%s/'%a['slug']]=PIC[n]
    page('artist/%s/'%a['slug'],n,adesc(a),b)
# ---- music
def player(rid,ti): 
    r=[r for r in R if r['id']==rid][0];return '<section class="mus"><a class="sq" href="{{u:release/%s/}}">%s</a><div><h2>%s</h2>%s</div></section>'%(r['slug'],cover(r),E_(r['artist']+' - '+r['title']),tl(r))
page('music/','Music & videos','Listen to XNDL, STOICH, O.T.M. and Drunken Child.',h1('Music &amp; videos','Press play next to a track. Videos start after a click.')+player(2289,'')+player(2271,'')+player(2278,'')+player(2263,'')+'<section><h2>Complete albums on Bandcamp</h2><div class="embs">%s</div></section>'%''.join(bc(i,BCN[i]) for i in ['731008013','4052991193','993547199','2029605769','1513443736','2381009835','2876993078','1217097490'])+'<section><h2>Videos</h2><div class="embs">%s</div></section>'%''.join(yt(v[0],v[1]) for v in YT))
# ---- galleries
# taken off the SUBVRSV*RTS page on Tom's request (2026-12-25); sources stay in src, delete a name here to bring a picture back
ARTS_OFF={
 '00-c-stoich-divers',
 '04-synth-puppet',
 '14-not-supporting-artists',
 '16-stoich-skeletons',
 '17-rescue-clown',
 '19-headphones',
 '21-stoich-forest-skull',
 '24-subvrsv-gentlemen',
 'kopie-von-subversivarts-stoich-teaser01',
 'subversivarts-ad01-thinker',
 'subversivarts-hardworking',
 'subversivarts-hope-dies-last',
 'subversivarts-lonely-1',
 'subversivarts-stoich-sitout-1',
 'subversivarts-winner',
 'subversivarts-ww4',
 'subvrsv-master-himself-e-e',
 'xndl-film-noir-jesus-stands-in-front-of-a-church-creepy-dark-su-1eac87',
 'clown-01-portrait-e',
 '02-planter-02',
 '11-robots-01',
 '20-apes-02',
 # second round, same day
 '00-b-stoich-robot-01',
 'subversivarts-ad01-laugh-1',
 'subvrsv-arts-potrait01-ape-e',
 'subvrsv-eye-ma',
 'subvrsv-shirt-forest01-e0',
 'xndl-film-noir-jesus-stands-in-front-of-a-church-creepy-dark-su-11b3e2',
 'xndl-nuclear-plant',
}
def gal(folder,pre,skip=()):
    o='';n=0
    for f in sorted(os.listdir(SRC+'Bilder/'+folder)):
        if any(s in f for s in skip) or slug(f[:-5]) in ARTS_OFF: continue
        n+=1;s=SRC+'Bilder/'+folder+'/'+f;w,h=Image.open(s).size;k='img/%s/%s'%(pre,slug(f[:-5]))
        o+='<a href="%s"><img src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"></a>'%(im(s,k+'.webp',1200,80,0),im(s,k+'-s.webp',420,72,250,42),w,h,E_({'arts':'Artwork','flyers':'Flyer or artwork','people':'Photo','prints':'Print, canvas or object','vinyl':'Rejection Of Pleasure, vinyl and tape'}[pre]+' %d'%n))
    return '<div class="gal">%s</div>'%o
page('arts/','SUBVRSV*RTS','SUBVRSV*RTS is the label of XNDL for concept art, video and visual design. Artworks, covers and clips for SUBVERSIV*REC. and STOICH.',h1('SUBVRSV*RTS','audio-visual infiltration in artworks (to be continued)')+'<div class="txt"><p>Initiated, designed and implemented by XNDL to create non-conform artwork and designs for the label SUBVERSIV*REC. and music projects like STOICH. The concept designs were mostly AI-generated and then post-processed with graphics software.</p><p>Some of the images may be disturbing to some people. They merely reflect a personal perception and are in no way created with a negative intention, even though they might represent negative intentions of purely fictional personalities. Any similarities with living or already deceased persons are purely coincidental.</p></div>'+gal('10_Instagram-Artworks','arts')[:-6]+gal('02_SUBVRSV-ARTS','arts',('sv-logo','Logomark'))[len('<div class="gal">'):]+'<h2 class="big gh">Prints &amp; canvases</h2>'+gal('11_Instagram-Prints','prints')+'<h2 class="big gh">Rejection Of Pleasure on vinyl</h2>'+gal('12_Instagram-Vinyl','vinyl')+'<p class="c"><a class="btn" href="https://www.instagram.com/subversiv_arts/">SUBVRSV*RTS on Instagram</a></p>')
page('flyers/','Flyers & artwork','Flyers, banners and artwork from the archive.',h1('Flyers &amp; artwork')+gal('03_Flyer-Artwork','flyers'))
page('people/','People','Photos from the SUBVERSIV*REC. years.',h1('People','Thanks to all of you for the good times and all the memories… in the end that´s all what remains')+gal('04_People','people'))
# ---- news
THUMB={'hacked':'Bilder/10_Instagram-Artworks/01-vobis-numquam-subditus-ero.webp','new-project-with-drunken-child':ROOT+'yt/n0SIcuJgFyw.jpg','offbeaters-website':'Bilder/10_Instagram-Artworks/11-xndl-nostalgie.webp','subversiv-rec-on-spotify':'Bilder/12_Instagram-Vinyl/02-02.webp','offbeats-update-june':'Bilder/10_Instagram-Artworks/02-subvrsv-propaganda.webp'}
for _p in P.values():
    for _k,_v in THUMB.items():
        if _p['slug'].startswith(_k): _p['cover']=_v;print('news image',_p['slug'])
for _p in P.values():
    if 'STOICH-1st-demo' in str(_p.get('cover')): _p['cover']='Bilder/10_Instagram-Artworks/10-stoich-record-heads.webp'
P[1722]['intro']=P[1722]['intro'].replace('Live recording of the first song','The first song')  # shows the regular Legba video
P[90002]=dict(id=90002,slug='stoich-working-on-new-tracks',date='2026-12-22',title='STOICH - working on new tracks',cat='sv',cover='Bilder/10_Instagram-Artworks/00-stoich-mushroom-heads.webp',tracks=[],intro='''STOICH are back in the lab. DRUNKEN CHILD and XNDL are working on new tracks.

No date. No pressure. Done when it's done.

First sign of life: „Operation W-E-I-R-D-O“, taken from the forthcoming release „Tape Dust Manifesto: Field Notes From The Static Age“. Share it, love it, hate it.

The album „Rejection Of Pleasure“ is out on vinyl, CD and tape, with only a few tapes left. Support independent artists. Buy that sh*t on Bandcamp, directly from STOICH.

US, Canada and overseas: please get the US version directly from El Gran E Records in Richardson, Texas. Theirs is pressed on black vinyl and comes with an unreleased digital bonus track. Ours is the green one.

You can also stream STOICH on Spotify, Apple Music, Amazon Music and everywhere else. If you want to know what happens next, follow XNDL or the STOICH project on Instagram.

Music: STOICH - Operation Weirdo. Artwork and visuals: XNDL for SUBVRSV*RTS.''')
P[90001]=dict(id=90001,slug='new-website-new-infrastructure',date='2026-12-22',title='New website. Same attitude.',cat='sv',cover='Bilder/10_Instagram-Artworks/03-one-click-wonder.webp',tracks=[],intro='''We tore the old website down and rebuilt it from scratch, on a completely new infrastructure. Faster, leaner, no database, no plugins.

The look stayed. The archive grew.

What is new: every artist now has a page of their own, with releases, tracks and a link to Discogs. All releases can be filtered by year and label. The search finds artists, releases, tracks and catalogue numbers. You can listen to selected tracks right here, and the SUBVRSV*RTS gallery has been sorted out and extended.

What is gone: cookies, tracking and forms. Videos only load after your click.

This is an archive, not a shop. Have a look around, and if something is missing or wrong, let us know.''')
P[90003]=dict(id=90003,slug='a-tribute-to-confusion',date='2026-12-24',title='A tribute to conFUSION',cat='sv',cover='Bilder/04_People/P1010163.webp',tracks=[],intro='''It is about time to give this party series the tribute it deserves.

conFUSION was founded by O.T.M., the Offbeat Turntable Mechanics (Smoke, Why? and XNDL), together with their friends from the drum & bass crew NME Click from Ulm. The first flyer says 10 September 1999, Kerosin, Augsburg. The last one in our archive is from October 2007.

Drum & bass, underground hip hop, raggacore, jungle, dancehall and live acts, all in one night. The hardest sound we could get, no compromise, and musically anything was possible. There were always guests from the OFFBEATERS and SUBVERSIV*REC. circle, and they always played live. Every event was one of a kind.

100% independent. We rented the clubs and we booked the acts. The photo flyers were militant and provocative, and the after parties were legendary.

All the sound in this video was recorded live at conFUSION parties. Every rap you hear is by MC Marvelous. The Zürich footage in between shows the Offbeat Turntable Mechanics on their own, live at Sihl City in 2003.

The parties we still have on record:
10.09.1999 Kerosin, Augsburg
21.01.2000 Kerosin, Augsburg
14.04.2000 Kerosin, Augsburg
17.11.2000 Kerosin, Augsburg
09.02.2001 Kerosin, Augsburg
14.09.2001 Living
27.07.2002 Kantine, Augsburg
01.03.2003 Kantine, Augsburg
20.12.2003 Kantine, Augsburg
04.06.2004 Kerosin, Augsburg (five years of conFUSION)
16.05.2007 Kantine, Augsburg (feat. Panacea)
20.10.2007 Kantine, Augsburg (Resurrection)

Shouts to the whole NME Click: Splendid, Bootlek, Grim Reaper and MC Marvelous. And to everybody who was there.

Something missing or wrong? Got photos, flyers or tapes? Let us know.''')
CFLY=['flyerC-01a','flyerC-02a','confusion3-flyer','flyerC-04a','confusionV-Kopie','confusion7','confusion7-plakat-outlines-Kopie','OTMNME-800x']
def cgal():
    o=''
    for f in CFLY:
        q=SRC+'Bilder/03_Flyer-Artwork/'+f+'.webp';w,h=Image.open(q).size;k='img/flyers/'+slug(f)
        o+='<a href="%s"><img src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="conFUSION flyer"></a>'%(im(q,k+'.webp',1200,80,0),im(q,k+'-s.webp',420,72,250,42),w,h)
    return '<div class="gal">%s</div>'%o
NEWS=[90003,90002,90001,2534,2402,1962,1839,1762,1737,1722,2203,1690,1644,973,977,1706]
def ncard(i,lv='h2'):
    p=P[i];tx_=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',paras(p['intro'].split('Platforms:')[0].split('You can find')[0])));tx_=html.unescape(tx_).strip().replace('idiots.What','idiots. What');s=tx_[:330];s=s[:s.rfind(' ')]+'…' if len(tx_)>330 else s
    return '<article class="nc"><a href="{{u:news/%s/}}" tabindex="-1" aria-hidden="true"><span class="nimg"><img class="bl" src="%s" alt="" loading="lazy"><img src="%s" alt="" loading="lazy"></span></a><%s><a href="{{u:news/%s/}}">%s</a></%s><p>%s</p><a class="more" href="{{u:news/%s/}}">Read more<span class="vh"> about %s</span></a></article>'%(p['slug'],cov(p['cover']),cov(p['cover']),lv,p['slug'],E_(p['title']),lv,E_(s),p['slug'],E_(p['title']))
page('news/','News','News from SUBVERSIV*REC., XNDL and STOICH.',h1('The News')+'<div class="n3">%s</div>'%''.join(ncard(i) for i in NEWS))
for i in NEWS:
    p=P[i];tx=p['intro'].replace('idiots.What','idiots. What')
    if i==1962: tx=tx[:tx.index('Platforms:')]
    if i==1706: tx=tx[:tx.index('You can find')]
    if i==1690: tx=re.sub(r' => \S+','',tx)
    ex={90003:igv(EXTRAV[2:])+cgal()+'<p class="c"><a class="btn" href="{{u:flyers/}}">All flyers</a><a class="btn" href="{{u:people/}}">People</a></p>',90002:igv(EXTRAV[:1])+'<p class="c"><a class="btn" href="https://stoich.bandcamp.com/album/total-rejection-of-pleasure">Green vinyl, CD, tape: STOICH</a><a class="btn" href="https://elgranerecords.bandcamp.com/album/total-rejection-of-pleasure-us-version">Black vinyl, US version: El Gran E Records</a></p>'+igv(EXTRAV[1:2])+'<p class="c"><a class="btn" href="https://www.instagram.com/xndl/">XNDL on Instagram</a><a class="btn" href="https://www.instagram.com/stoich_project/">STOICH on Instagram</a></p>',90001:'<p class="c"><a class="btn" href="{{u:releases/}}">Releases</a><a class="btn" href="{{u:artists/}}">Artists</a><a class="btn" href="{{u:arts/}}">SUBVRSV*RTS</a></p>',1962:bc('2029605769','Instrumentals #1'),1762:bc('4052991193','Official Live Bootleg'),1722:yt('n0SIcuJgFyw','Legba'),2402:yt('eb8S3-XcEGs','Total Rejection Of Pleasure (official teaser)'),1706:'<a class="btn" href="https://open.spotify.com/playlist/4PLXSY5QTFoOuBzYRHa3lU">Open the Spotify playlist</a>'}.get(i,'')
    SHARE['news/%s/'%p['slug']]=p['cover']
    page('news/%s/'%p['slug'],p['title'],p['title'],'<article class="post"><img src="%s" alt=""><h1 class="big">%s</h1><p class="sub"><time datetime="%s">%s</time></p><div class="txt">%s</div>%s</article>'%(cov(p['cover'],True),E_(p['title']),p['date'],'%s.%s.%s'%(p['date'][8:],p['date'][5:7],p['date'][:4]),paras(tx),ex))
# ---- about, legal
page('about/','About','The story of SUBVERSIV*REC., the abstract hip hop label founded in 2002 by XNDL and Matt, and of the Offbeat*Network and SUBVRSV*RTS.',h1('About')+'<div class="letters ab">'+fit('r','Founded in 2002','by XNDL and Matt.')+'''<p class="s">SUBVERSIV*REC. was an abstract hip hop and experimental music label. It released the „who-is-who“ of the underground &amp; abstract hip hop scene at that time: Anticon, Project Blowed, Plague Language, Busdriver, Buck65, The Grouch, Astronautalis, The Shapeshifters and many more. More than 50 releases, its own worldwide-operating distribution &amp; event network, two online shops and a clothing line called subversiv*clothing.</p>'''
+fit('','In 2007 XNDL closed','down the label and started','a side project called','COGNITIVE*DEFECT.')+fit('r','XNDL then founded','SUBVRSV*RTS','as the follow-up project.')+'''<p class="s">SUBVRSV*RTS is his label for concept art, video and visual design. It creates non-conform artworks, covers and clips for SUBVERSIV*REC. and music projects like STOICH.</p><p class="arts"><a class="btn" href="{{u:arts/}}">See the artworks</a></p>'''+fit('r','Offbeat*Network')+'''<p class="s">The network formerly hosted SUBVERSIV*REC., the OFFBEATERS, COGNITIVE*DEFECT, VINYLKINGZ and a lot of artists like OTM, RUSHYA, SUBVERSION*SQUAD, GUNPORN and many more. Nonetheless there is still a flame burning and I just want to keep it alive.</p>'''
+fit('r','Thanks for the','artwork and','photography.')+'''<p class="s">Great works and photography by: Collin Armstrong, Austrian National Library, I.am_nah, Erik Müller, Casey Botticello, Daniel Lincoln, Mylan Meijs, Lukas Hartmann.</p>'''
+fit('','We do not pursue any','commercial purposes and','do not sell goods or services','via this platform.')+'''<p class="s">Furthermore, we do not receive any advertising revenue, sponsoring or other revenue sharing.</p>'''+fit('','We have also no interest in it!')
+fit('r','This website','simply exists…','because we can.','Thanks for sharing!')+'</div>')
_im=fit('','Nothing is sold here.','Not today, not ever.')+fit('r','We don’t need your money.')+fit('','Spend it on artists','who deserve it, not on','mass market garbage.')+fit('r','Buy directly','from the artists,')+fit('','on Bandcamp or Subvert.')+fit('r','Private, non-commercial','archive and blog by XNDL')+fit('','about the label','SUBVERSIV*REC.')
_im=_im.replace('Bandcamp','<a href="https://bandcamp.com/">Bandcamp</a>').replace('Subvert.','<a href="https://www.subvert.fm/">Subvert</a>.')
page('imprint/','Imprint','Imprint (Impressum)',h1('Imprint')+'<div class="letters im">'+_im+'<p class="ad">SUBVRSV*RTS | Thomas Berger | G.-Hauptmann-Str. 5 | 86438 Kissing | Germany | <a href="mailto:info@subvrsv.de">info@subvrsv.de</a></p></div>')
page('privacy/','Privacy','Privacy policy',h1('Privacy')+'<div class="txt"><h2>Hosting</h2><p>This website is hosted on GitHub Pages, a service of GitHub Inc. in the USA. When you open a page, GitHub stores your IP address for security reasons. Data may be transferred to the USA in the process. SUBVRSV*RTS has no access to these logs, and GitHub decides how long they are kept. More on this in the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p><p>The legal basis is Art. 6(1)(f) GDPR, the legitimate interest in a secure and available website.</p><h2>No tracking, no forms</h2><p>This website sets no cookies, uses no analytics or tracking services and has no forms. SUBVRSV*RTS stores no data about visitors. Fonts and images are loaded from this website itself, including the pictures from Instagram.</p><p>So that the back button returns you to the same spot, your browser remembers the position and filter of a list. This stays on your device and is deleted when you close the tab.</p><h2>Videos and music</h2><p>YouTube (Google) videos and Bandcamp players are only loaded when you click them. Data such as your IP address is then sent to the provider, also to the USA, and the provider may set its own cookies. The legal basis is your consent, given by the click, Art. 6(1)(a) GDPR. Without a click nothing is transferred. The privacy policies of <a href="https://policies.google.com/privacy">Google</a> and <a href="https://bandcamp.com/privacy">Bandcamp</a> apply.</p><h2>Email</h2><p>If you write an email, your details are only used to reply to you.</p><h2>Your rights</h2><p>You have the right to access, rectification, erasure, restriction of processing, data portability and objection. You can withdraw your consent at any time with effect for the future. You can also lodge a complaint with a data protection supervisory authority.</p><h2>Controller</h2><p>SUBVRSV*RTS | Thomas Berger | G.-Hauptmann-Str. 5 | 86438 Kissing | Germany | <a href="mailto:info@subvrsv.de">info@subvrsv.de</a></p></div>')
# ---- home
cr=lambda f:SRC+'Bilder/09_Seitenelemente/'+f
al=[r for r in R if r['id']=='stoich-total-rejection-of-pleasure'][0];lp=[r for r in R if r['id']=='stoich-rejection-of-pleasure-lp'][0]
home='''<h1 class="vh">SUBVERSIV*REC.</h1><section class="hero"><video autoplay muted loop playsinline poster="%s" aria-label="A man with clown make-up and headphones looks into the camera"><source src="{{m:video/clown.mp4}}" type="video/mp4"></video><span class="dots"></span></section>
<section class="wrap news"><h2 class="big">The News</h2><div class="n3">%s</div><p class="c"><a class="btn" href="{{u:news/}}">All news</a></p></section>
<section class="wrap"><h2 class="big">audio-visual infiltration</h2>%s</section>
<section class="band"><div class="wt"><div class="letters">@@WT@@</div><div><picture><source media="(max-width:860px)" srcset="%s" width="1050" height="394"><img class="tag" src="%s" width="228" height="103" alt="subversiv records tag"></picture><p>SUBVERSIV*REC. was founded as an abstract hip hop and experimental music label in 2002 by XNDL and MATT (Vinylkingz Record Store).</p><p>Underground artists and collectives like Anticon, Project Blowed, Plague Language and artists like Busdriver, Buck65, The Grouch, Astronautalis, The Shapeshifters and many more…</p><p>2007 the label was officially closed.</p><p class="cta"><a class="btn" href="{{u:releases/}}">%d releases</a><a class="btn" href="{{u:artists/}}">%d artists</a></p></div></div></section>
<section class="wrap ig"><h2 class="big">Instagram´ism</h2><div class="g4">%s</div>@@MORE@@<p class="c"><a class="btn" href="https://www.instagram.com/xndl/">@xndl</a><a class="btn" href="https://www.instagram.com/subversivrec/">@subversivrec</a><a class="btn" href="https://www.instagram.com/stoich_project/">@stoich_project</a><a class="btn" href="https://www.instagram.com/subversiv_arts/">@subversiv_arts</a></p></section>@@IGV@@
<section class="album"><img class="bg" src="%s" alt=""><span class="dots"></span><div class="wrap"><h2 class="big">First STOICH album</h2><p class="big w">[Drunken Child &amp; XNDL]</p><div class="two">%s%s</div></div></section>'''%(im(ROOT+'poster.jpg','img/poster.webp',960,70,640,40),''.join(ncard(i,'h3') for i in NEWS[:3]),yt('utmkabxIDl8','XNDL - Antestor'),im(ROOT+'covers/tag-gross.png','img/tag-l.webp',1050,86),im(SRC+'Bilder/08_Records/subversiv-logo-trans.webp','img/tag.webp',228,90),len(R),len(ART),igp(),im(cr('erik-muller-zrfD9aVUVsU-unsplash-1.webp'),'img/hall.webp',1000,75,800,50),tile(al),tile(lp))
home=home.replace('@@WT@@',fit('k','SUBVERSIV*REC.')+fit('','The who-is-who','of the underground','& abstract hip hop','scene at that time.'))
home=home.replace('@@MORE@@','<p class="c mo"><button class="btn" type="button" id="igmore">More posts</button></p>' if len(IG)>12 else '')
home=home.replace('@@IGV@@','<section class="wrap st"><h2 class="big">Story´ism</h2>%s</section>'%igv() if IGV else '')
page('','SUBVERSIV*REC.','Archive of the abstract hip hop label SUBVERSIV*REC., founded in 2002 by XNDL and Matt. Releases, artists, music and artwork.',home,'home')
# ---- search index
IX=[]
for a in ART: IX.append(['Artist',a['name'],'','artist/%s/'%a['slug'],{'O.T.M.':'OTM Offbeat Turntable Mechanics','The Shape Shifters':'Shapeshifters','Omid':'OD','Rushya':'rush ya'}.get(a['name'],'')])
for r in R: IX.append(['Release',r['title'],r['artist']+(' '+str(r['year']) if r['year'] else ''),'release/%s/'%r['slug'],r['no']])
for r in R:
    for x in r['tracks']:
        if x[0]=='t' and not re.fullmatch(r'instrumental',x[2],re.I): IX.append(['Track',x[2],r['artist']+' - '+r['title'],'release/%s/'%r['slug'],''])
for i in NEWS: IX.append(['News',P[i]['title'],'','news/%s/'%P[i]['slug'],''])
header();footer()

# ---- umbrella page for subvrsv.de (draft lives in /subvrsv/ until the domain is moved)
KL=dict(A1='%.4f'%_w('SUBVRSV*RTS'),A2='%.4f'%_w('NOISE FOR'),A3='%.4f'%_w('THE EYES,'),A6='%.4f'%_w('ALL BY XNDL.'),A4='%.4f'%_w('PICTURES FOR'),A5='%.4f'%_w('THE EARS.'),W1='%.4f'%_w('SUBVERSIV*REC.'),W2='%.4f'%_w('SUBVRSV*RTS'),W3='%.4f'%(_w('STOICH')+_w('XNDL')+.28),W4='%.4f'%_w('GREIF*XPEDITION'),I1='img/poster.webp',I2='img/k/arts-goat.webp',I3='img/k/stoich.webp',I4='img/k/xndl.webp',I5='img/k/greif-logo2.webp')
im(SRC+'Bilder/10_Instagram-Artworks/02-subvrsv-propaganda.webp','img/k/arts-goat.webp',600,78)
im(ROOT+'greif-logo.png','img/k/greif-logo2.webp',600,86)
