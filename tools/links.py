import json,subprocess,time,urllib.parse,sys,os,re
# official Instagram and Bandcamp links per artist, matched by Discogs id via Wikidata and MusicBrainz -> tools/links.json
sys.path.insert(0,'/home/claude/sv/tools')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from build import ART
UA='SubversivArchive/1.0 (info@subvrsv.de)'
def get(u,*h): 
    r=subprocess.run(['curl','-sS','-m','40','-A',UA,'-w','\n%{http_code}',u]+[x for y in h for x in('-H',y)],capture_output=True,text=True);b,_,c=r.stdout.rpartition('\n');return c,b
_g=get
def get(u,*h):
    for k in range(7):
        c,b=_g(u,*h)
        if c not in('503','429','000'): return c,b
        time.sleep(2+k*2)
    return c,b
O={};ids={a['id']:a['name'] for a in ART if a['id']}
q='SELECT ?d ?ig ?bc ?yt WHERE { VALUES ?d { %s } ?i wdt:P1953 ?d . OPTIONAL{?i wdt:P2003 ?ig} OPTIONAL{?i wdt:P3283 ?bc} OPTIONAL{?i wdt:P2397 ?yt} }'%' '.join('"%s"'%i for i in ids)
c,b=get('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q));print('wikidata',c)
if c=='200':
    for x in json.loads(b)['results']['bindings']:
        d=O.setdefault(x['d']['value'],{})
        if 'ig' in x: d['ig']='https://www.instagram.com/%s/'%x['ig']['value']
        if 'yt' in x: d['yt']='https://www.youtube.com/channel/'+x['yt']['value']
        if 'bc' in x: d['bc']='https://%s.bandcamp.com/'%x['bc']['value']
n=0
for i,name in ids.items():
    c,b=get('https://musicbrainz.org/ws/2/url?fmt=json&inc=artist-rels&resource='+urllib.parse.quote('https://www.discogs.com/artist/'+i,safe=''));time.sleep(1.1)
    if c!='200':
        if c not in('404',): print(name,c)
        continue
    for r in json.loads(b).get('relations',[]):
        if not r.get('artist'): continue
        n+=1;c,b2=get('https://musicbrainz.org/ws/2/artist/%s?fmt=json&inc=url-rels'%r['artist']['id']);time.sleep(1.1)
        if c!='200': continue
        for u in json.loads(b2).get('relations',[]):
            if u.get('ended'): continue
            v=u['url']['resource']
            if 'instagram.com/' in v: O.setdefault(i,{}).setdefault('ig',v)
            if re.search(r'youtube\.com/(channel/|user/|c/|@)',v): O.setdefault(i,{}).setdefault('yt',v)
            if re.match(r'https?://[\w-]+\.bandcamp\.com/?$',v): O.setdefault(i,{}).setdefault('bc',v)
        break
O={k:v for k,v in O.items() if v};json.dump(O,open('/home/claude/sv/tools/links.json','w'),indent=1)
print('musicbrainz matches',n,'| artists with links',len(O),'ig',sum('ig' in v for v in O.values()),'bc',sum('bc' in v for v in O.values()),'yt',sum('yt' in v for v in O.values()))
for k,v in O.items(): print(ids[k],v)
