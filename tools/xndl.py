"builds xndl/ (https://xndl.de), the personal hub of XNDL: python3 tools/xndl.py"
import json,re,html,os,sys
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
O=R+'xndl/';E=html.escape;A='https://subvrsv.de/subversiv-rec/'
_f=TTFont(O+'fonts/anton-latin-400-normal.woff2');_c=_f.getBestCmap();_h=_f['hmtx'];_u=_f['head'].unitsPerEm
w=lambda s:'%.4f'%(sum(_h[_c[ord(c)]][0] for c in s.upper())/_u)
WALL=[('k','XNDL'),('','Musicologist'),('','& underground'),('','evangelist.')]
MAIN=[('Bandcamp','https://xndl.bandcamp.com/'),('Spotify','https://open.spotify.com/user/1167102850'),('YouTube','https://www.youtube.com/channel/UCfSwOnK5WikgI7LxJCPllNA'),('Instagram','https://www.instagram.com/xndl/')]
MUSIC=[('Subvert','https://www.subvert.fm/xndl/'),('Apple Music','https://music.apple.com/us/artist/xndl/100964417'),('SoundCloud','https://soundcloud.com/xndl'),('Mixcloud','https://www.mixcloud.com/xndl/'),('Jamendo','https://www.jamendo.com/artist/338122/xndl'),('Last.fm','https://www.last.fm/music/XNDL')]
SOC=[('Facebook','https://www.facebook.com/75.xndl/'),('TikTok','https://www.tiktok.com/@xndl_sv'),('Pinterest','https://pin.it/1UiVEx0Mb')]
PROJ=[('STOICH','with Drunken Child, since 2022','stoich',A+'artist/stoich/'),('RUSHYA','Plastic Rush-ya, with Mattr','rushya','https://open.spotify.com/album/6vzB3jpGgE8nMyo3Ks9Em6'),('GUNPORN','The instrumentals','gunporn','https://xndl.bandcamp.com/album/gunporn-instrumentals'),('SUBVERSIV*REC.','The label archive, 2002 to 2007','rec',A),('SUBVRSV*RTS','Concept art, video, visual design','rts-eye',A+'arts/'),('GREIF*XPEDITION','Krisenhandbuch, auf Deutsch','greif-logo','https://greif-xpedition.subvrsv.de/')]
TR=[('mmxiv-01','Azkes Malaikes'),('mmxiv-04','Materialistisch empirisch nicht belegbar'),('mmxiv-08','Attraktivität im ästhetischen Sinne'),('mmxiv-09','§ 212 II StGB'),('mmxiv-10','Hominisation'),('mmxiv-11','Brecher remix')]
VID=('cJVSLcBAX3c','XNDL - Logical consequence')
own=lambda u:u.startswith('https://subvrsv.de')
a=lambda u,t,c='':'<a%s href="%s" target="_blank" rel="%s">%s</a>'%(' class="%s"'%c if c else '',E(u),'noopener' if own(u) else 'noopener me',t)
bt=lambda L:''.join(a(u,E(n)) for n,u in L)
def size(f): return Image.open(O+'img/%s.webp'%f).size
desc='XNDL is a producer, turntablist, DJ and visual concepter from Germany, the head behind STOICH, GUNPORN and RUSHYA, SUBVERSIV*REC. and SUBVRSV*RTS. All music, links and projects.'
ld={'@context':'https://schema.org','@type':'ProfilePage','url':'https://xndl.de/','mainEntity':{'@type':'Person','@id':'https://xndl.de/#xndl','name':'XNDL','url':'https://xndl.de/','image':'https://xndl.de/img/xndl.webp','description':desc,'jobTitle':['Producer','Turntablist','DJ','Visual Concepter','Musicologist'],'sameAs':[u for n,u in MAIN+MUSIC+SOC]+['https://www.discogs.com/artist/48914',A+'artist/xndl/']}}
css='''@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:Cousine;src:url(fonts/cousine-latin-400-normal.woff2) format("woff2");font-display:swap}
:root{--red:#c01616;color-scheme:dark}*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}html,body{margin:0;background:#000;color:#fff}
body{font:15px/1.75 Cousine,monospace;letter-spacing:1px;text-transform:uppercase}a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #fff;outline-offset:4px}
.w{width:min(1140px,100% - 40px);margin:auto}h1,h2,p{margin:0;font-weight:400}h1{container-type:inline-size}
h1 span{display:block;font:400 calc(99.4cqw/var(--w))/1 Anton,Impact,sans-serif;font-kerning:none;letter-spacing:0;white-space:nowrap;margin:0 0 .06em}.k{color:var(--red)}
header{background:linear-gradient(#0000 34%,#000 74%),radial-gradient(34vw 68vh at 60% 32%,#2b2828,#141212 55%,#000);border-bottom:8px solid var(--red);padding:clamp(40px,4vw,64px) 0}header .w{display:grid;grid-template-columns:1.12fr 1fr;gap:clamp(30px,5vw,64px);align-items:center}
header img{display:block;align-self:end;justify-self:center;width:auto;max-width:100%}h1{max-width:440px}header p{margin:26px 0 0}header p a{text-decoration:underline 1px;text-underline-offset:4px}header p a:hover{color:var(--red)}
nav{display:flex;flex-wrap:wrap;gap:10px}nav a{font:400 17px/1 Anton,Impact,sans-serif;letter-spacing:.3px;background:var(--red);padding:15px 22px}nav a:hover{background:#fff;color:#000}header nav{margin-top:24px}
section{padding:64px 0 0}h2{font:400 clamp(38px,5vw,60px)/1 Anton,Impact,sans-serif;letter-spacing:0;color:var(--red);margin-bottom:26px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:start}.two h2{margin-bottom:20px}
.v{position:relative;display:block;width:100%;aspect-ratio:16/9;padding:0;border:1px solid #333;background:#000;cursor:pointer}.v img,.v iframe{display:block;width:100%;height:100%;object-fit:contain;border:0}
.v i{position:absolute;left:50%;top:50%;width:54px;height:54px;margin:-27px;border-radius:50%;background:#000a;border:1px solid #fff9}.v i:after{content:"";position:absolute;left:21px;top:17px;border:solid transparent;border-width:9px 0 9px 15px;border-left-color:#fff}.v:hover i{background:var(--red)}.cap{font-size:12px;color:#bdbdbd;margin-top:8px}
ol{list-style:none;margin:0;padding:0;border-top:1px dashed #8a8a8a}li{border-bottom:1px dashed #8a8a8a}.t{display:flex;align-items:center;gap:14px;width:100%;background:none;border:0;color:#fff;font:14px/1.4 Cousine,monospace;letter-spacing:.5px;text-align:left;text-transform:uppercase;padding:9px 0;cursor:pointer;min-height:48px}
.t i{flex:none;width:30px;height:30px;background:var(--red);position:relative}.t i:after{content:"";position:absolute;left:11px;top:9px;border:solid transparent;border-width:6px 0 6px 10px;border-left-color:#fff}.t.on i:after{border:0;width:10px;height:12px;left:10px;background:linear-gradient(90deg,#fff 35%,#0000 35% 65%,#fff 65%)}.t:hover,.t.on{color:var(--on,#fff)}.t:hover i{background:#fff}.t:hover i:after{border-left-color:#000}.t.on:hover i:after{background:linear-gradient(90deg,#000 35%,#0000 35% 65%,#000 65%)}
.t span{min-width:0;overflow-wrap:anywhere}.bar{height:3px;background:#333;cursor:pointer;display:none}.bar b{display:block;height:100%;width:0;background:var(--red)}li.on .bar{display:block}
.pr{display:grid;grid-template-columns:1fr 1fr;gap:0 44px;border-top:1px dashed #8a8a8a}.p{display:grid;grid-template-columns:96px 1fr;gap:20px;align-items:center;padding:16px 0;border-bottom:1px dashed #8a8a8a}
.p .im{display:grid;place-items:center;width:96px;height:96px;background:#000;border:1px solid #333}.p img{display:block;max-width:100%;max-height:100%;width:auto;height:auto}.p strong{display:block;font:400 clamp(26px,3.4vw,40px)/1.05 Anton,Impact,sans-serif;letter-spacing:0}.p small{font-size:13px;color:#d6d6d6;line-height:1.5;display:block}.p:hover strong{color:var(--red)}
footer{border-top:1px dashed #8a8a8a;margin-top:70px!important;padding:22px 0 40px;font-size:13px;color:#bdbdbd;display:flex;flex-wrap:wrap;gap:6px 24px}footer a:hover{color:#fff;text-decoration:underline}footer :first-child{margin-right:auto}
@media(min-width:761px){header{height:clamp(570px,88vh,770px);padding:0;overflow:hidden}header .w{height:100%;grid-template-rows:100%;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:40px;align-items:center}header img{height:min(94.5%,47vw);max-width:none;justify-self:start;margin-left:-16px}h1{width:min(100%,400px,max(250px,(92vh - 330px)/1.14))}h1 span:last-child{margin-bottom:0}}
@media(max-width:760px){h1{width:100%;max-width:none}header .w,.two,.pr{grid-template-columns:1fr}body{font-size:14px}header{padding-bottom:0;background:linear-gradient(#0000 70%,#000 88%),radial-gradient(75vw 280px at 46% 73%,#292626,#000)}header img{width:min(100%,380px);max-width:none;height:auto;margin:6px 0 0 -14px;justify-self:start}header{overflow:hidden}section{padding-top:52px}.two{gap:52px}.p{grid-template-columns:84px 1fr;gap:16px}.p .im{width:84px;height:84px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}'''
js='''(function(){var A=new Audio(),c=null;A.preload='none';function set(b,on){b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)}
document.querySelectorAll('.t').forEach(function(b,i,L){b.onclick=function(){if(c===b){A.paused?A.play():A.pause();return}if(c){set(c,false);c.parentNode.classList.remove('on')}c=b;b.parentNode.classList.add('on');A.src=b.dataset.s;A.play()};b.nextElementSibling.onclick=function(e){var r=this.getBoundingClientRect();if(A.duration)A.currentTime=(e.clientX-r.left)/r.width*A.duration}});
A.onplay=function(){set(c,true)};A.onpause=function(){set(c,false)};A.ontimeupdate=function(){c.nextElementSibling.firstChild.style.width=A.currentTime/(A.duration||1)*100+'%'};A.onended=function(){var n=c.parentNode.nextElementSibling;if(n)n.querySelector('.t').click()};
var v=document.querySelector('.v');v.onclick=function(){A.pause();var d=document.createElement('div');d.className='v';d.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+v.dataset.id+'?autoplay=1" title="'+v.dataset.t+'" allow="autoplay;encrypted-media;fullscreen" allowfullscreen></iframe>';v.replaceWith(d)}})()'''
def im(f): x,y=size(f);return '<img src="img/%s.webp" width="%d" height="%d" alt="" loading="lazy">'%(f,x,y)
H='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>XNDL | Producer, DJ and visual concepter</title><meta name="description" content="%s"><link rel="canonical" href="https://xndl.de/"><meta property="og:type" content="profile"><meta property="og:title" content="XNDL"><meta property="og:description" content="%s"><meta property="og:url" content="https://xndl.de/"><meta property="og:image" content="https://xndl.de/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#000000"><link rel="icon" href="favicon.ico" sizes="48x48"><link rel="preload" href="fonts/anton-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><script type="application/ld+json">%s</script><style>
%s
</style></head><body>
<header><div class="w"><div class="tx"><h1>%s</h1><p>Producer, DJ, turntablist and visual concepter. The head behind %s, %s and %s. Founder of %s, %s and %s.</p><nav aria-label="XNDL on">%s</nav></div><img src="img/xndl-portrait3.webp" width="920" height="928" alt="Portrait of XNDL"></div></header>
<main class="w"><section class="two"><div><h2>Listen</h2><ol>%s</ol><p class="cap">From the album %s</p></div><div><h2>Watch</h2><button class="v" data-id="%s" data-t="%s" aria-label="Play video: %s"><img src="img/video.webp" width="640" height="360" alt=""><i></i></button><p class="cap">%s. Loads from YouTube after your click.</p></div></section>
<section><h2>Projects</h2><div class="pr">%s</div></section>
<section class="two"><div><h2>More music</h2><nav aria-label="More music">%s</nav></div><div><h2>Social</h2><nav aria-label="Social">%s</nav></div></section></main>
<footer class="w"><a href="mailto:info@subvrsv.de">info@subvrsv.de</a>%s%s</footer>
<script>%s</script></body></html>'''%(E(desc),E(desc),json.dumps(ld,ensure_ascii=False).replace('<','\\u003c'),css,''.join('<span%s style="--w:%s">%s</span>'%(' class="k"' if c else '',w(t),E(t)) for c,t in WALL),
 *[a(PROJ[i][3],E(PROJ[i][0])) for i in range(6)],bt(MAIN),
 ''.join('<li><button class="t" data-s="audio/%s.mp3" aria-pressed="false"><i></i><span>%s</span></button><div class="bar"><b></b></div></li>'%(f,E(t)) for f,t in TR),a(A+'release/xndl-mmxiv/','MMXIV'),VID[0],E(VID[1]),E(VID[1]),E(VID[1]),
 ''.join(a(u,'<span class="im">%s</span><span><strong>%s</strong><small>%s</small></span>'%(im(f),E(n),E(d)),'p') for n,d,f,u in PROJ),bt(MUSIC),bt(SOC),a(A+'imprint/','Impressum'),a(A+'privacy/','Datenschutz'),js)
open(O+'index.html','w',encoding='utf8').write(H)
open(O+'robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://xndl.de/sitemap.xml\n')
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://xndl.de/</loc></url></urlset>')
open(O+'CNAME','w').write('xndl.de\n');open(O+'.nojekyll','w').close()
print(len(H))
