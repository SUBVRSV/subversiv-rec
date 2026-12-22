(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const top=$('#top'),onS=()=>top.classList.toggle('on',scrollY>60);addEventListener('scroll',onS,{passive:true});onS();
const nav=$('#nav'),bur=$('#burger');bur.onclick=()=>bur.setAttribute('aria-expanded',nav.classList.toggle('open'));
$$('.dd>button').forEach(b=>b.onclick=()=>{const o=b.getAttribute('aria-expanded')!=='true';$$('.dd>button').forEach(x=>x.setAttribute('aria-expanded','false'));b.setAttribute('aria-expanded',o)});
/* search */
const box=$('#search'),q=$('#q'),res=$('#res');let back;
const norm=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,'').replace(/(.)\1+/g,'$1');
let idx;const load=()=>idx||(idx=window.SVIX.map(r=>[...r,norm(r[1]+' '+r[4]),norm(r[1]+r[2]+r[4])]));
const open=()=>{back=document.activeElement;box.hidden=false;document.body.style.overflow='hidden';q.focus();run()},close=()=>{box.hidden=true;document.body.style.overflow='';back&&back.focus()};
const run=()=>{const v=norm(q.value);res.textContent='';if(!v)return;
 const hits=load().map(r=>[r[5]===v?0:r[5].startsWith(v)?1:r[5].includes(v)?2:r[6].includes(v)?3:9,r]).filter(h=>h[0]<9).sort((a,b)=>a[0]-b[0]||['Artist','Release','News','Track'].indexOf(a[1][0])-['Artist','Release','News','Track'].indexOf(b[1][0])).slice(0,40);
 if(!hits.length){res.textContent='No match. Try part of the name or a different spelling.';return}
 hits.forEach(([,r])=>{const a=document.createElement('a');a.href=window.SVURL(r[3]);[['i',r[0]],['b',r[1]],['span',r[2]]].forEach(([t,x])=>{if(!x)return;const e=document.createElement(t);e.textContent=x;a.append(e)});res.append(a)})};
$('#find').onclick=open;$('#sclose').onclick=close;q.oninput=run;res.onclick=e=>{if(e.target.closest('a'))close()};
addEventListener('keydown',e=>{if(e.key==='Escape'){if(!box.hidden)close();lbx&&shut()}if(e.key==='/'&&!/INPUT/.test(document.activeElement.tagName)){e.preventDefault();open()}if(lbx&&e.key==='ArrowRight')step(1);if(lbx&&e.key==='ArrowLeft')step(-1);
 if(e.key==='Tab'&&!box.hidden){const f=$$('input,button,a',box);if(e.shiftKey&&document.activeElement===f[0]){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===f.at(-1)){e.preventDefault();f[0].focus()}}});
/* lightbox */
let lbx,li=0,ls=[],lf;const shut=()=>{lbx.remove();lbx=null;lf&&lf.focus()},show=()=>{$('img',lbx).src=ls[li].getAttribute('href');$('img',lbx).alt=$('img',ls[li]).alt},step=d=>{li=(li+d+ls.length)%ls.length;show()};
const lb=a=>{lf=a;ls=$$('.gal a');li=ls.indexOf(a);lbx=document.createElement('div');lbx.id='lb';lbx.setAttribute('role','dialog');lbx.setAttribute('aria-label','Image viewer');lbx.innerHTML='<img alt=""><button class="p">Previous</button><button class="n">Next</button><button class="x">Close</button>';document.body.append(lbx);$('.p',lbx).onclick=()=>step(-1);$('.n',lbx).onclick=()=>step(1);$('.x',lbx).onclick=shut;lbx.onclick=e=>{if(e.target===lbx)shut()};show();$('.x',lbx).focus()};
/* audio */
let au,bar,cur;const mark=()=>$$('.pl').forEach(b=>b.classList.toggle('play',b.dataset.src===cur&&!au.paused));
const play=b=>{if(!au){au=new Audio();bar=document.createElement('div');bar.id='bar';bar.innerHTML='<button>Pause</button><b></b><input type="range" min="0" max="1000" value="0" aria-label="Position"><button>Close</button>';document.body.append(bar);const[pp,cl]=$$('button',bar),r=$('input',bar);
  pp.onclick=()=>au.paused?au.play():au.pause();cl.onclick=()=>{au.pause();bar.hidden=true};r.oninput=()=>{if(au.duration)au.currentTime=r.value/1000*au.duration};
  au.ontimeupdate=()=>{if(au.duration)r.value=au.currentTime/au.duration*1000};au.onplay=()=>{pp.textContent='Pause';mark()};au.onpause=()=>{pp.textContent='Play';mark()};au.onended=()=>{const l=$$('.pl'),i=l.findIndex(x=>x.dataset.src===cur);if(i>-1&&l[i+1])play(l[i+1])}}
 if(cur===b.dataset.src){au.paused?au.play():au.pause()}else{cur=b.dataset.src;au.src=window.SVMEDIA?window.SVMEDIA(cur):cur;$('b',bar).textContent=b.dataset.t.replace(/^ - /,'');au.play().catch(()=>{$('b',bar).textContent='This track could not be loaded.'})}bar.hidden=false};
document.addEventListener('click',e=>{const p=e.target.closest('.pl');if(p)return play(p);
 const g=e.target.closest('.gal a');if(g){e.preventDefault();return lb(g)}
 const f=e.target.closest('.filt button,.yrs button');if(f){$$('button',f.parentNode).forEach(b=>b.setAttribute('aria-pressed',b===f));const y=$('.yrs [aria-pressed=true]').dataset.y,l=$('.filt [aria-pressed=true]').dataset.f;let n=0;$$('.rels .tile').forEach(t=>{t.hidden=!!(y&&t.dataset.y!==y||l&&t.dataset.cat!==l);n+=!t.hidden});$('.count').textContent=n+(n===1?' release':' releases');$('.none').hidden=!!n;return}
 const al=e.target.closest('.az [data-l]');if(al){$$('.az [data-l]').forEach(b=>b.setAttribute('aria-pressed',b===al));$$('.wall li').forEach(l=>l.hidden=!!al.dataset.l&&l.dataset.l!==al.dataset.l);const w=$('.wall').getBoundingClientRect().top;if(w<100)scrollBy(0,w-190);return}
 const m=e.target.closest('.emb button');if(m&&!window.SVPREVIEW){const w=m.parentNode,fr=document.createElement('iframe');fr.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';fr.title=m.dataset.n;if(m.dataset.bc)fr.className='bcp';fr.referrerPolicy='strict-origin-when-cross-origin';fr.src=m.dataset.yt?'https://www.youtube-nocookie.com/embed/'+m.dataset.yt+'?autoplay=1':'https://bandcamp.com/EmbeddedPlayer/album='+m.dataset.bc+'/size=large/bgcol=000000/linkcol=ff0000/artwork=small/transparent=true/';m.remove();w.prepend(fr);w.classList.add('live')}
 else if(m){(m.parentNode.querySelector('span')).textContent='Not available in this preview. Use the link below.'}});
if(matchMedia('(prefers-reduced-motion:reduce)').matches)$$('video').forEach(v=>{v.autoplay=false;v.pause()});
window.SVCLOSE=()=>{nav.classList.remove('open');$$('.dd>button').forEach(x=>x.setAttribute('aria-expanded','false'));bur.setAttribute('aria-expanded','false');lbx&&shut()};
})();

/* artists wall: whole names per row, every row scaled to the box width */
(()=>{const w=document.querySelector('.wall');if(!w)return;let last=0;
const lay=()=>{const W=w.clientWidth;last=W;w.classList.remove('fitted');const it=[...w.children];it.forEach(l=>{l.style.fontSize=l.style.marginLeft=''});w.classList.add('fitted');
const v=it.filter(l=>!l.hidden),B=parseFloat(getComputedStyle(w).fontSize),G=.26*B,x=v.map(l=>l.getBoundingClientRect().width),n=v.length,c=[0],f=[0];
for(let i=1;i<=n;i++){c[i]=1/0;let s=-G;for(let j=i-1;j>=0;j--){s+=x[j]+G;const k=W/s;if(k<.55&&j<i-1)break;let e=Math.log(k)**2;if(i===n&&k>1)e*=.3;if(c[j]+e<c[i]){c[i]=c[j]+e;f[i]=j}}}
for(let i=n;i>0;i=f[i]){let s=-G;for(let j=f[i];j<i;j++)s+=x[j]+G;let k=Math.min(W/s*.998,i===n?1.7:9);const R=v.slice(f[i],i),set=()=>R.forEach((l,q)=>{l.style.fontSize=B*k+'px';l.style.marginLeft=q?G*k+'px':''});set();for(let t=0;t<2;t++){const m=R.reduce((a,l,q)=>a+l.getBoundingClientRect().width+(q?G*k:0),0);if(m>W-.5||(m<W-3&&(i<n||k<1.69))){k*=(W-1)/m;set()}}}};
document.fonts.load('40px Anton').then(lay,lay);addEventListener('resize',()=>{if(w.clientWidth!==last)lay()});document.addEventListener('click',e=>{if(e.target.closest('.az [data-l]'))lay()});})();

/* back to top */
(()=>{const b=document.createElement('button');b.id='up';b.type='button';b.setAttribute('aria-label','Back to top');document.body.append(b);
b.onclick=()=>{scrollTo({top:0});const s=document.querySelector('.logo');s&&s.focus({preventScroll:true})};
const f=()=>{b.classList.toggle('on',scrollY>innerHeight*.8);const p=document.querySelector('#bar');if(p&&p.offsetHeight)document.body.style.setProperty('--bar',p.offsetHeight+'px')};addEventListener('scroll',f,{passive:true});f()})();

/* back link: returns to the previous page of this site, lists keep filter and position */
(()=>{const b=document.querySelector('.back');let same=false;try{same=!!document.referrer&&new URL(document.referrer).origin===location.origin&&new URL(document.referrer).pathname!==location.pathname&&history.length>1}catch(e){}
if(b&&same){b.querySelector('span').textContent='Back';b.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();history.back()})}
const F=()=>[...document.querySelectorAll('.az button,.filt button')],K='sv:'+location.pathname;if(!F().length)return;
addEventListener('pagehide',()=>{try{sessionStorage[K]=JSON.stringify({y:scrollY,f:F().map((x,i)=>x.getAttribute('aria-pressed')==='true'?i:-1).filter(i=>i>=0)})}catch(e){}});
const n=performance.getEntriesByType('navigation')[0];if(!n||n.type!=='back_forward')return;let s;try{s=JSON.parse(sessionStorage[K])}catch(e){}if(!s)return;
document.fonts.load('40px Anton').then(()=>setTimeout(()=>{s.f.forEach(i=>{const x=F()[i];if(x&&x.getAttribute('aria-pressed')!=='true')x.click()});scrollTo({top:s.y,behavior:'instant'})},60))})();

/* internal picture selection page (test phase only) */
(()=>{const g=document.querySelector('.sel');if(!g)return;const o=document.querySelector('.selbar output'),K='sv:sel';let s=new Set();try{s=new Set(JSON.parse(localStorage[K]||'[]'))}catch(e){}
const d=()=>{g.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',s.has(+b.dataset.n)));o.textContent=s.size?'Weg: '+[...s].sort((a,b)=>a-b).join(', '):'Noch nichts ausgewählt';try{localStorage[K]=JSON.stringify([...s])}catch(e){}};
g.onclick=e=>{const b=e.target.closest('button');if(!b)return;const n=+b.dataset.n;s.has(n)?s.delete(n):s.add(n);d()};
document.querySelector('#selcopy').onclick=async e=>{try{await navigator.clipboard.writeText(o.textContent);e.target.textContent='Kopiert'}catch(x){getSelection().selectAllChildren(o)}};d()})();

/* self-hosted Instagram videos: load only after the click */
document.addEventListener('click',e=>{const b=e.target.closest('.igv button');if(!b)return;const v=document.createElement('video');v.src=b.dataset.v;v.controls=true;v.playsInline=true;v.poster=b.querySelector('img').src;b.replaceWith(v);v.play().catch(()=>{});v.focus()});
document.addEventListener('play',e=>{if(e.target.matches&&e.target.matches('.igv video')){if(typeof au!=='undefined'&&au)au.pause();document.querySelectorAll('.igv video').forEach(v=>v!==e.target&&v.pause())}},true);
