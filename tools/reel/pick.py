import json,cv2,base64,numpy as np
from PIL import Image
O=json.load(open('people.json'));L=json.load(open('ppl.json'));c=cv2.VideoCapture('out/Relaunch Reel REAL PEOPLE.mp4')
b=lambda a,q:'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',a,[1,q])[1]).decode()
C=''
for i,(n,t,k,f) in enumerate(O):
    t1=O[i+1][1] if i+1<len(O) and O[i+1][1]-t<.8 else t+.4
    c.set(1,int((t+min(.33,(t1-t)/2))*30));_,v=c.read();v=cv2.resize(v,(180,320),interpolation=cv2.INTER_AREA)
    a=cv2.cvtColor(np.array(Image.open(L[k]).convert('RGB')),cv2.COLOR_RGB2BGR);a=cv2.resize(a,(int(a.shape[1]*320/a.shape[0]),320),interpolation=cv2.INTER_AREA)
    C+='<article data-n="%d"><button class="p" aria-pressed="false" aria-label="Foto %d, Sekunde %s"><span class="i"><img src="%s" alt="" width="180" height="320"><img class="o" src="%s" alt="" width="%d" height="320"></span><span class="h"><b>%d</b><em>%s s</em><i>raus</i></span></button><label><input type="checkbox"> auch von der Webseite</label></article>'%(n,n,str(t).replace('.',','),b(v,72),b(a,74),a.shape[1],n,str(t).replace('.',','))
H='''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Leute im Relaunch Reel</title><style>
*{box-sizing:border-box}body{margin:0;background:#000;color:#e8e2d6;font:16px/1.5 system-ui,sans-serif;padding:24px 24px 190px}h1{font:400 40px/1.1 Anton,Impact,"Arial Narrow",sans-serif;margin:0 0 8px}p{margin:0 0 24px;max-width:70ch}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:18px}article{min-width:0;background:#141414;border:3px solid #2a2a2a}article.x{border-color:#c01616}
.p{display:block;width:100%;padding:0;border:0;background:none;color:inherit;font:inherit;cursor:pointer;text-align:left}.i{display:flex;height:230px;overflow:hidden;gap:4px;background:#000}.i img{height:230px;width:auto;flex:none;display:block}.i .o{flex:1 1 0;min-width:0;object-fit:contain;object-position:left center}
.x .i{opacity:.35}.h{display:flex;align-items:center;gap:12px;padding:8px 12px}.h b{font:400 30px/1 Anton,Impact,sans-serif}.h em{font-style:normal;color:#aaa}.h i{margin-left:auto;font-style:normal;border:2px solid #666;padding:2px 14px;color:#aaa}.x .h i{background:#c01616;border-color:#c01616;color:#fff}
label{display:flex;gap:10px;align-items:center;padding:10px 12px;border-top:1px solid #2a2a2a;cursor:pointer}input{width:20px;height:20px;accent-color:#c01616}:focus-visible{outline:3px solid #fff;outline-offset:2px}
footer{position:fixed;left:0;right:0;bottom:0;background:#141414;border-top:3px solid #c01616;padding:14px 24px;display:flex;gap:14px;align-items:stretch;flex-wrap:wrap}textarea{flex:1 1 320px;height:84px;background:#000;color:#fff;border:1px solid #555;padding:10px;font:16px/1.4 ui-monospace,monospace;resize:none}
footer button{border:0;background:#c01616;color:#fff;font:600 17px system-ui;padding:0 26px;min-height:48px;cursor:pointer}footer .r{background:#333}
@media(max-width:600px){body{padding:16px 16px 230px}main{grid-template-columns:minmax(0,1fr)}.i,.i img{height:200px}}
</style></head><body><h1>Leute im Relaunch Reel</h1><p>Klick auf ein Foto, wenn es aus dem Video raus soll. Links siehst du den Ausschnitt im Video, rechts das Original. Unten entsteht der Text, den du in den Chat kopierst.</p><main>'''+C+'''</main><footer><textarea id="t" readonly aria-label="Text zum Kopieren"></textarea><button id="c">Kopieren</button><button class="r" id="r">Zurücksetzen</button></footer><script>
const A=[...document.querySelectorAll('article')],T=document.getElementById('t'),B=document.getElementById('c'),K='relaunch-leute';
function txt(){const v=A.filter(a=>a.classList.contains('x')).map(a=>a.dataset.n),w=A.filter(a=>a.querySelector('input').checked).map(a=>a.dataset.n);
T.value=v.length||w.length?'Relaunch Reel\\nRaus aus dem Video: '+(v.join(', ')||'keine')+'\\nAuch von der Webseite: '+(w.join(', ')||'keine'):'Noch nichts ausgewählt';B.textContent='Kopieren';try{localStorage.setItem(K,JSON.stringify([v,w]))}catch(e){}}
function set(a,on){a.classList.toggle('x',on);a.querySelector('.p').setAttribute('aria-pressed',on)}
A.forEach(a=>{a.querySelector('.p').onclick=()=>{const on=!a.classList.contains('x');set(a,on);if(!on)a.querySelector('input').checked=false;txt()};a.querySelector('input').onchange=e=>{if(e.target.checked)set(a,true);txt()}});
B.onclick=async()=>{let ok=false;try{await navigator.clipboard.writeText(T.value);ok=true}catch(e){T.focus();T.select();try{ok=document.execCommand('copy')}catch(e){}}B.textContent=ok?'Kopiert':'Text ist markiert, Strg+C';if(!ok){T.focus();T.select()}};
document.getElementById('r').onclick=()=>{A.forEach(a=>{set(a,false);a.querySelector('input').checked=false});txt()};
try{const [v,w]=JSON.parse(localStorage.getItem(K)||'[[],[]]');A.forEach(a=>{set(a,v.includes(a.dataset.n));a.querySelector('input').checked=w.includes(a.dataset.n)})}catch(e){}txt();
</script></body></html>'''
open('out/Leute zum Ankreuzen.html','w').write(H);print(len(H)//1000,'KB')
