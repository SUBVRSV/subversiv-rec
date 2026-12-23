import sys,re,json,html,os,shutil,base64,io,unicodedata,subprocess
sys.path.insert(0,'/home/claude/sv/tools')
from parse import posts,t
from data import *
from PIL import Image
ROOT='/home/claude/sv/';SRC=ROOT+'src/';OUT=ROOT+'site/'
P={p['id']:p for p in posts}
esc=lambda s:html.escape(s,quote=True)
def slug(s):
    s=unicodedata.normalize('NFKD',s.replace('ß','ss').replace('*','-')).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def tidy(s):
    s=re.sub(r'[“”„"»«]','',s).replace('‘',"'").replace('´',"'").replace('’',"'")
    for a,b in(('Instruction s','Instructions'),('Viewpoin t','Viewpoint'),('Nigh t','Night'),('boogieman s creams','boogieman screams'),('midnight ,ovea','midnight ,ovea')): s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).strip(' -|')
# ---------- artists
ART=[]
for l in A.strip().split('\n'):
    n,i,rx,only=(l.split('|',3)+['','',''])[:4] if l.count('|')==3 and '(' not in l else (None,)*4
    if n is None:
        n,i,rest=l.split('|',2);rx,only=rest.rsplit('|',1)
    rx=rx or re.escape(n)
    ART.append(dict(name=n,id=i,rx=re.compile(r'(?<![\w])(?:%s)(?!\w)'%rx,re.I) if not rx.endswith((r'\?',')')) else re.compile(r'(?<!\w)(?:%s)'%rx,re.I),only=set(map(int,only.split(','))) if only else None,slug=slug(n) or 'x'))
BY={a['name']:a for a in ART}
assert len({a['slug'] for a in ART})==len(ART)
BY['K-the-I???']['slug']='k-the-i'
def linkart(s,rid,strong=False):
    hits=[]
    for a in ART:
        if a['only'] and rid not in a['only']: continue
        for m in a['rx'].finditer(s): hits.append((m.start(),m.end(),a))
    hits.sort(key=lambda h:(h[0],-(h[1]-h[0])));o='';p=0;found=[]
    for b,e,a in hits:
        if b<p: continue
        o+=esc(s[p:b])+'<a href="{{u:artist/%s/}}">%s</a>'%(a['slug'],esc(s[b:e]));p=e;found.append(a['name'])
    return o+esc(s[p:]),found
# ---------- tracks
LEAD=re.compile(r'^\(?((?:[A-D]\d{1,2})|\d{1,2}(?:\.\d{1,2})?)(?:[\.\):\s]|(?=[-–A-Za-z“„]))[\.\):\-–\s]*')
def lines(p):
    i,tr=p['intro'],p['tracks']
    cut={2241:r'\n?racklist\n',2169:r'\n1 Spill',2156:r'\n1 Parasite',2167:r'\n01\.',2237:r'\n?A1\. ?'}.get(p['id'])
    if cut:
        m=re.search(cut,i);
        if m:
            tr=[x.strip() for x in i[m.start():].split('\n') if x.strip() and 'racklist' not in x and 'by XNDL' not in x];p['intro']=i[:m.start()]
    if len(tr)<=2 and any(x.count('|')>=3 for x in tr):
        o=[]
        for x in tr:
            m=re.match(r'^(XNDL|CFX) ?: ?',x)
            if m:o.append('#'+m[1]);x=x[m.end():]
            o+= [y.strip() for y in x.split('|')]
        tr=o
    if p['id']in(2260,2193): tr=[re.sub(r'^[AB]\) ','',x).replace(' | ',' – ') for x in tr]
    return tr
HEAD={'rushYA','Mattr.','ASTRONAUTALIS','BABEL FISHH','Neila and Omid','Bus Driver and Omid'}
def tracks(p,various):
    out=[];n=0
    for x in lines(p):
        x=tidy(x.replace('| Producer','(Producer'))
        if x in('Tracklist','') : continue
        if x[0]=='#' : out.append(['h','',x[1:]]);n=0;continue
        if x in HEAD: out.append(['h','',x]);n=0;continue
        if re.match(r'^(Producer –|and Dj|\+ )',x) and out:
            out[-1][2]+=' ('+re.sub(r'\|',', ',x).strip('| ')+')' if x.startswith('Producer') else (' '+x if x.startswith('and') else '');
            if x.startswith('+'): out.append(['n','',x[2:]])
            continue
        if x[0]=='*': out.append(['n','',x.lstrip('* ')]);continue
        m=LEAD.match(x) if p['id']not in(2247,) else re.match(r'^(\d+) ',x)
        pos=''
        if m and not re.match(r'^(4star|3rd|16bit|1980)',x): pos=m[1];x=x[m.end():]
        n+=1
        if not pos: pos=str(n)
        if various and ' – ' not in x and not re.search(r'\w– ?|: ',x):
            for a in ART:
                mm=a['rx'].match(x)
                if mm and len(x)>mm.end() and x[mm.end()]in' .': 
                    x=x[:mm.end()].strip()+' – '+x[mm.end():].strip(' .');break
        x=re.sub(r'(?<=\S)– ?',' – ',x);x=re.sub(r' –(?= &)','',x)
        if p['id']==2215: x=re.sub(r' ?-?\s*Produced by (.*)',r' (prod. by \1)',x);x=x.replace(' - ',' – ').replace('Helix I Am','Helix – I Am').replace('Helix Story','Helix – Story').replace(' -F',' – F')
        x=re.sub(r' ?/ (Producer|Vocals)( –)? ?(.*)',r' (\1 – \3)',x).replace(' -(',' (').replace('???The','??? – The').replace('??? The Cess','??? – The Cess').replace(' ,',',')
        x=x.replace('DJ Moves Cast-type','DJ Moves – Cast-type')
        if x.count('(')>x.count(')'): x=x.replace(' |',', ')+')'
        x=re.sub(r'\s+',' ',x)
        out.append(['t',pos.lstrip('0') or pos,x])
    return out
KEY={'Stil':'Style','Published':'Released','Date':'Released','Lim.edition':'Edition','Limited edition':'Edition'}
def details(p):
    s=re.sub(r'^\s*Details\s*','',p['det']);s=re.sub(r'(\w+): *\n+(?=[^\n:]+\n)',r'\1: ',s);o=[]
    for l in s.split('\n'):
        l=l.strip()
        m=re.match(r'^(Label|Format|Country|Released|Published|Date|Genre|Style|Stil|Artwork|Additional Artwork[^:]*|Audio-?[Mm]astering)\s*: ?(.*)',l)
        if m:
            k=KEY.get(m[1],m[1]);v=m[2].strip()
            if v:o.append((k[0].upper()+k[1:],v.replace(' ,',',')))
        elif re.match(r'^(Limited edition|Lim\.edition)',l,re.I): o.append(('Edition',re.sub(r'^\S+ ?edition:? *','',re.sub(r'^Lim\.edition','Limited edition',l),flags=re.I)))
        elif re.match(r'^(Artwork|Audio)',l): o.append(('Credits',l))
    return o
# archive only: no wording that offers something for sale
DROP=('The album is available on stoich','We are open to collaborations','Sharing the production costs','Affiliate marketing','6 Million ways to die','Projected shipping dates','The images do not yet show')
SWAP=[(' and can be purchased here',''),(' and are still looking for partners regarding production and distribution',''),(' However, instrumental versions can be purchased/licensed individually for further artistic purposes after review.',''),('It´s only available at a few stores and in the Offbeat*Mailorder.',' It was only available at a few stores and in the Offbeat*Mailorder.'),('For more info or buying a copy check','For more info check'),('More information and buy your copy @','More information @'),('The release is available on limited','The release came out on limited')]
def clean(h):
    for a,c in SWAP: h=h.replace(a,c)
    o=[]
    for q in re.findall(r'<p>.*?</p>',h,re.S):
        l=[x for x in q[3:-4].split('<br>') if not re.sub('<[^>]+>','',x).strip().startswith(DROP)]
        if ''.join(l).strip(): o.append('<p>%s</p>'%'<br>'.join(l))
    return ''.join(o)
def paras(s):
    s=re.sub(r'\nJTN\w+={0,2}','',s);s=re.sub(r'Free Download @ Jamendo','',s);s=re.sub(r'\n[^\n]*by XNDL$','',s)
    ps=[x.strip() for x in re.split(r'\n\s*\n',s) if x.strip()]
    return clean(''.join('<p>%s</p>'%esc(x).replace('\n','<br>') for x in ps))
AUD={'xndl-uar':{1:'uar-begins.mp3',4:'uar-beast-from-the-east.mp3'},2271:{i:'mmxiv-%02d.mp3'%i for i in range(1,12)},2278:{1:'landung.mp3'},2289:{i:'bootleg-%02d.mp3'%i for i in range(1,5)},2263:{4:'buck65-ice.mp3',9:'sixtoo-paper-people.mp3'}}
have=set(os.listdir(ROOT+'audio'))
R=[]
for pid,(ar,ti,y,no,dg) in REL.items():
    p=dict(P[pid]);tr=tracks(p,ar=='Various' or ' & XNDL' in ar and pid==2265)
    if pid==2271:
        for x in tr:
            if x[0]=='t' and x[1]=='8': x[2]='Attraktivität im ästhetischen Sinne'
    sl=slug((ar+' ' if ar!='Various' else '')+ti)
    R.append(dict(id=pid,cat=p['cat'],artist=ar,title=ti,year=y,no=no,dg=dg,slug=sl,old=p['slug'],cover=p['cover'],intro=p['intro'],tracks=tr,det=details(p),bc=BC.get(pid)))
for e in EXTRA:
    x=dict(e);x['id']=e['key'];x['slug']=e['key'];x['old']=None;x.setdefault('bc',None)
    if x['cover']=='__preorder__': x['cover']=P[2482]['cover']
    x['tracks']=[['t',*(lambda m:(m[1],m[2]))(re.match(r'(\S+) (.*)',z))] for z in x['tracks']];R.append(x)
for r in R:
    if r['id']==2116: r['cover']='/home/claude/sv/covers/still-there.jpg'  # larger one from Bandcamp
# facts from discogs.com/release/1295119, the old post had none
for r in R:
    if r['id']==2386:
        r['det']=[('Label','Ponowai Flora – FLORA SP'),('Format','Vinyl, 12″, EP'),('Released','2008')]
        r['tracks']=[['t',*x] for x in (('A1','Tullie The Rapper – Lincoln Continental'),('A2','Tullie The Rapper – Lincoln Continental Edited'),('A3','Tullie The Rapper – True Romance'),('B1','Demune – Vent'),('B2','Rush Ya – Heart Called Machine'),('B3','Otem Rellik – I’m Back Home / Tear Me Apart'),('B4','Hungry Giant – What I Said!'))]
import credits as CR
for r in R:
    if r['slug'] in BCS: r['bc']=BCS[r['slug']]
    r['intro']=r['intro'].replace('released on 2009 ond ','released on ');r['tracks']=[[y.replace('Tenedenz','Tendenz') if isinstance(y,str) else y for y in x] for x in r['tracks']]
    r['det']=[(a,b.replace('Dez. ','December ').replace('23. December','23 December') if a=='Released' else b) for a,b in r['det']]
for r in R:
    if CR.num(r) in CR.TR and sum(x[0]=='t' for x in r['tracks'])<=1: r['tracks']=[['t',p,x.replace('Xndl –','XNDL –')] for p,x in CR.TR[CR.num(r)]]
    mn=CR.mine(r)
    for x in r['tracks']:
        if x[0]=='t' and x[1].lstrip('0') in mn and 'xndl' not in x[2].lower(): x[2]+=' (%s)'%mn[x[1].lstrip('0')]
assert len({r['slug'] for r in R})==len(R),[r['slug'] for r in R]
# ---------- who is on what
for a in ART:a['main']=[];a['on']=[]
for r in R:
    r['ahtml'],f=linkart(r['artist'],r['id']);
    for n in dict.fromkeys(f): BY[n]['main'].append(r)
    seen=set(f)
    for x in r['tracks']:
        h,g=linkart(x[2],r['id']) if x[0]!='n' else (esc(x[2]),[]);x.append(h)
        for n in dict.fromkeys(g):
            if n in seen and n in f: continue
            BY[n]['on'].append((r,x))
    if r['cat']=='co':
        for n in('XNDL','Rushya','Gunporn'):
            if n not in f and not any(q[0] is r for q in BY[n]['on']) and re.search(r'(?<!\w)%s'%n,r['intro']+r['title'],re.I): BY[n]['on'].append((r,None))
for n in('XNDL','Drunken Child'):
    for r in R:
        if r['artist']=='STOICH' and r not in BY[n]['main']: BY[n]['main'].append(r); BY[n]['on']=[q for q in BY[n]['on'] if q[0] is not r]
for r in R:
    if r['artist'] in('Gunporn',): 
        for n in('XNDL','Bleubird','Siaz','Marcus Graap','Nomad'): BY[n]['on'].append((r,None)) if not any(q[0] is r for q in BY[n]['on']) and r not in BY[n]['main'] else 0
# his own groups: their releases are releases of the members, not guest appearances
def own(n,r):
    if r not in BY[n]['main']: BY[n]['main'].append(r)
    BY[n]['on']=[q for q in BY[n]['on'] if q[0] is not r]
for r in R:
    if 'Rushya' in r['artist']: own('XNDL',r);own('Ancient Mith',r)
    if r['artist']=='Gunporn': own('XNDL',r)
    elif r['artist']=='Various':
        for x in r['tracks']:
            if x[0]=='t' and re.match(r'rush ?ya\b',x[2],re.I):
                for n in('XNDL','Rushya','Ancient Mith'):
                    if not any(q[0] is r and q[1] is x for q in BY[n]['on']): BY[n]['on']=[q for q in BY[n]['on'] if not(q[0] is r and q[1] is None)]+[(r,x)]
ART=[a for a in ART if a['main'] or a['on']]
ART.sort(key=lambda a:re.sub(r'^the ','',a['name'].lower()))
