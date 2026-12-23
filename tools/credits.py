# credits, extra scans and missing tracklists, all taken from the Discogs pages (credits.txt, dgimg.txt, tracks.txt)
import re,os,glob
T='/home/claude/sv/tools/'
def _blocks(f,pat):
    o={};k=None
    for l in open(T+f,encoding='utf8').read().split('\n'):
        m=re.match(pat,l)
        if m: k=m[1];o[k]=[]
        elif l.strip(): o[k].append(l)
    return o
RAW=_blocks('credits.txt',r'^(\d+)$');TR={k:[x.split(' ~ ',1) for x in v] for k,v in _blocks('tracks.txt',r'^## (\d+)$').items()}
num=lambda r:(r['dg'] or '').split('/')[-1]
ROLE=[('Producer','Produced by'),('Co-producer','Co-produced by'),('DJ Mix','DJ mix'),('Remix','Remix'),('Rap','Rap'),('MC','Rap'),('Vocals','Vocals'),('Performer','Performed by'),('Featuring','Featuring'),('Lyrics By','Lyrics by'),('Written-By','Written by'),('Written By','Written by'),('Songwriter','Written by'),('Composed By','Composed by'),('Music By','Music by'),('Arranged By','Arranged by'),('Beats','Beats'),('Instruments','Instruments'),('Scratches','Scratches'),('Turntables','Turntables'),('Backing Vocals','Backing vocals'),('Mixed By','Mixed by'),('Recorded By','Recorded by'),('Edited By','Edited by'),('Mastered By','Mastered by'),('Lacquer Cut By','Lacquer cut by'),('Compiled By','Compiled by'),('Executive Producer','Executive producer'),('Artwork','Artwork'),('Artwork By','Artwork'),('Cover','Artwork'),('Design','Design'),('Design Concept','Design'),('Art Direction','Art direction'),('Graphics','Graphics'),('Illustration','Illustration'),('Painting','Painting'),('Typography','Typography'),('Layout','Layout'),('Photography By','Photography')]
END=[('Recorded At','Recorded at'),('Mixed At','Mixed at'),('Mastered At','Mastered at'),('Lacquer Cut At','Lacquer cut at'),('Pressed By','Pressed by'),('Distributed By','Distributed by')]
MAP=dict(ROLE+END);ORD=[b for a,b in ROLE]
def credits(r):
    """list of (role, [(name, positions)])"""
    d={}
    for l in RAW.get(num(r),[]):
        a,b=l.split(' > ',1)
        for x in re.split(r', (?![^\[]*\])',a):
            q=re.match(r'^(.*?)(?: \[(.*)\])?$',x);n,br=q[1],q[2] or ''
            if br in('Featuring','Uncredited') and n in('Rap','Vocals','Featuring'): n='Featuring'
            k=MAP.get(n,n)
            if br=='Additional' and k=='Artwork': k='Additional artwork'
            for y in b.split(' / '):
                m=re.match(r'^(.*?)(?: \(((?:[A-D]?\d|[AB]\b|BI|Video)[^()]*)\))?$',y);p=d.setdefault(k,{}).setdefault(m[1],[])
                if m[2] and m[2] not in p: p.append(m[2])
    if r['artist']=='XNDL' and 'DJ mix' not in d:   # his own releases: he did everything himself (his word), named exceptions stay
        for k in('Produced by','Mastered by','Artwork'): d.setdefault(k,{'XNDL':[]})
    z=lambda k:(len(ORD)+10+[b for a,b in END].index(k)) if k in dict((b,a) for a,b in END) else ORD.index(k)-.5 if k in ORD else ORD.index('Artwork')+.2 if k=='Additional artwork' else len(ORD)
    return [(k,[(n,', '.join(p)) for n,p in d[k].items()]) for k in sorted(d,key=z)]
def mine(r):
    """track positions produced or remixed by XNDL"""
    o={}
    for k,v in credits(r):
        if k in('Produced by','Remix','Instruments'):
            for n,p in v:
                if n.startswith('XNDL') and re.match(r'^[A-D]?\d+(, [A-D]?\d+)*$',p):
                    for x in p.split(', '): o[x.lstrip('0')]='remix by XNDL' if k=='Remix' else 'produced by XNDL'
    return o
def scans(r): return sorted(glob.glob('/home/claude/sv/covers/dg/%s-*.jpg'%num(r)),key=lambda f:int(f.rsplit('-',1)[1][:-4])) if r['dg'] else []
