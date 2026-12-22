import re,json,html,subprocess,sys,time
# lists the latest public posts of an account (official embed view) and marks those with one of our hashtags
TAGS={'xndl','subversivrec','subversivrts','subvrsvrts','subversivarts','stoichproject','stoich_project'}
def get(u): return subprocess.run(['curl','-sS','-m','30',u],capture_output=True,text=True).stdout
def ctx(t):
    m=re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"',t)
    try: return json.loads(json.loads('"'+m[1]+'"')) if m else {}
    except Exception: return {}
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from find(b,k)
    elif isinstance(o,list):
        for b in o: yield from find(b,k)
acc=sys.argv[1];c=ctx(get('https://www.instagram.com/%s/embed/'%acc))
codes=list(dict.fromkeys(find(c,'shortcode')))
print(acc,len(codes),'posts in public view')
for s in codes[:12]:
    t=get('https://www.instagram.com/p/%s/embed/captioned/'%s);d=ctx(t)
    cap=' '.join(x for e in find(d,'edge_media_to_caption') for x in find(e,'text')) or html.unescape(re.sub('<[^>]+>',' ',(re.search(r'class="Caption"[^>]*>(.*?)<div class="CaptionComments',t,re.S) or ['',''])[1]))
    tags={h.lower() for h in re.findall(r'#\s?([\w]+)',cap)};v=any(find(d,'video_url'))
    print(s,'VIDEO' if v or 'is_video":true' in t.replace('\\','') else 'image','| hit:',sorted(tags&TAGS),'| all:',sorted(tags)[:9],'|',len(cap));time.sleep(1.5)
