import json,os,subprocess,sys,time
# Instagram´ism: fetches all posts in the public view of the own accounts that are not stored yet -> ig/posts/CODE.jpg + ig/posts.json
src=open('/home/claude/sv/tools/insta_tags.py').read().split("acc=sys.argv[1]")[0];exec(src)
J='ig/posts.json';L=json.load(open(J)) if os.path.exists(J) else [];K={x['code'] for x in L};os.makedirs('ig/posts',exist_ok=True)
ACC=['xndl','subversivrec','stoich_project','subversiv_arts'];top=[]
def nodes(o):
    if isinstance(o,dict):
        if o.get('shortcode') and (o.get('display_url') or o.get('thumbnail_src')): top.append(o);return
        for v in o.values(): nodes(v)
    elif isinstance(o,list):
        for v in o: nodes(v)
for a in ACC:
    b=len(top);nodes(ctx(get('https://www.instagram.com/%s/embed/'%a)));print(a,'public view:',len(top)-b,'posts');time.sleep(2)
top=list({n['shortcode']:n for n in top}.values())
for n in top:
    s=n['shortcode']
    if s in K: continue
    d=ctx(get('https://www.instagram.com/p/%s/embed/captioned/'%s));m=next(find(d,'shortcode_media'),None) or next(find(d,'xdt_shortcode_media'),None) or n
    u=m.get('display_url') or n.get('display_url');f='ig/posts/%s.jpg'%s
    r=subprocess.run(['curl','-sS','-m','60','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    cap=next((x for e in find(m,'edge_media_to_caption') for x in find(e,'text')),'')
    own=(m.get('owner') or {}).get('username','');t=m.get('taken_at_timestamp') or n.get('taken_at_timestamp') or 0
    if own and own not in ACC: print('other owner, skipped',s,own);continue
    if r!='200': print('image failed',s,r);continue
    L.append(dict(code=s,video=bool(m.get('is_video') or n.get('is_video')),owner=own,time=t,cap=cap[:300]));print(s,own,time.strftime('%Y-%m-%d',time.gmtime(t)) if t else '-', 'VIDEO' if L[-1]['video'] else 'image',repr(cap[:70]));time.sleep(1.5)
L.sort(key=lambda x:-x['time']);json.dump(L,open(J,'w'),ensure_ascii=False,indent=1)
