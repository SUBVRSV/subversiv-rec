import re,sys,html,time,json,subprocess,os
# public embed view of the own Instagram posts -> insta/NNN_k.jpg
L=sys.argv[1].split();out='insta/';J=out+'meta.json';M=json.load(open(J)) if os.path.exists(J) else {}
def get(u,o): return subprocess.run(['curl','-sS','-m','40','-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
for x in L:
    n,c=x.split(':')
    if c in M: continue
    k=get('https://www.instagram.com/p/%s/embed/captioned/'%c,'/tmp/e.html')
    if k!='200': print('stop',n,k);break
    t=open('/tmp/e.html',encoding='utf8').read();urls=[]
    m=re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"',t)
    if m:
        try:
            g=(json.loads(json.loads('"'+m[1]+'"')) or {}).get('gql_data') or {}
            s=g.get('shortcode_media') or g.get('xdt_shortcode_media') or {}
            ch=[e['node'] for e in (s.get('edge_sidecar_to_children') or {}).get('edges',[])] or [s]
            urls=[q['display_url'] for q in ch if q.get('display_url') and not q.get('is_video')]
        except Exception as e: print(n,'ctx',e)
    src='ctx' if urls else 'img'
    if not urls: urls=[html.unescape(u) for u in re.findall(r'class="EmbeddedMediaImage"[^>]*?src="([^"]+)"',t)][:1]
    cap=re.search(r'class="Caption"[^>]*>(.*?)<div class="CaptionComments',t,re.S);cap=html.unescape(re.sub(r'<br ?/?>','\n',cap[1])) if cap else '';cap=re.sub(r'<[^>]+>','',cap).strip()
    fs=[]
    for i,u in enumerate(urls):
        f='%s%03d_%d.jpg'%(out,int(n),i);r=get(u,f);fs.append(f) if r=='200' else print(n,'img',r)
    M[c]=dict(n=int(n),files=fs,cap=cap,src=src);json.dump(M,open(J,'w'),ensure_ascii=False,indent=1);time.sleep(1.5)
print(len(M),'posts',sum(len(v['files']) for v in M.values()),'images',sum(v['src']=='img' for v in M.values()),'without context')
