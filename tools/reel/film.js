const {chromium}=require('/home/claude/sv/npm/node_modules/playwright'),fs=require('fs');const B=.8;
// steps: [beat, scrollY]; the page snaps to y on the beat. taps: [beat, selector]
const S={
 dach:{u:'/',b:6,s:[[0,0],[2,460],[3,1120],[4.5,1610]],t:[]},
 label:{u:'/subversiv-rec/',b:4,s:[[0,0],[1.5,420],[2,640],[3,1500]],t:[]},
 rel:{u:'/subversiv-rec/releases/',b:6,s:[[0,0],[.5,300],[3.5,760],[4.5,1300],[5.25,1900]],t:[[1,'.yrs [data-y="2008"]'],[2,'.yrs [data-y="2004"]'],[3,'.yrs [data-y=""]']]},
 artists:{u:'/subversiv-rec/artists/',b:4,s:[[0,0],[1,480],[2,960],[3,1440]],t:[]},
 arts:{u:'/subversiv-rec/arts/',b:2,s:[[0,760],[.5,1200],[1,1640],[1.5,2080]],t:[]},
 stoich:{u:'/subversiv-rec/artist/stoich/',b:4,s:[[0,60],[2,540],[3,1150]],t:[]},
 xndl:{u:'/x/',b:6,s:[[0,0],[1.5,1120],[4,1600],[5,2050]],t:[[2,'.t']]}};
const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
await Promise.all([0,1].map(async w=>{const names=Object.keys(S).filter(n=>!only.length||only.includes(n)).filter((_,i)=>i%2===w);
for(const n of names){const d=S[n],c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,hasTouch:true,isMobile:true}),p=await c.newPage();
await p.goto('http://127.0.0.1:8200'+d.u);await p.addStyleTag({content:'body.sub-page .up,.up,#up,.top{display:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}#tap{position:fixed;z-index:9999;width:64px;height:64px;margin:-32px;border:5px solid #fff;border-radius:50%;background:#fff6;opacity:0;pointer-events:none}'});
await p.evaluate(async()=>{document.querySelectorAll('video').forEach(v=>{v.autoplay=false;v.pause()});for(const m of document.images){m.loading='eager'}await Promise.all([...document.images].slice(0,260).map(m=>m.decode().catch(()=>0)));const e=document.createElement('div');e.id='tap';document.body.append(e)});await p.waitForTimeout(500);
fs.mkdirSync('f/'+n,{recursive:true});const N=Math.ceil(d.b*B*30)+1;let done=0,fresh=null;
for(let f=0;f<N;f++){const t=f/30/B;for(const [tb,sel] of d.t)if(t>=tb&&done<tb+.001&&fresh!==tb){fresh=tb;done=tb+.01;await p.evaluate(s=>{const e=document.querySelector(s),r=e.getBoundingClientRect(),q=document.getElementById('tap');q.style.left=r.left+r.width/2+'px';q.style.top=r.top+r.height/2+'px';q.dataset.on=1;e.click()},sel)}
await p.evaluate(async({t,s,fresh,f})=>{let y=s[0][1];for(let i=1;i<s.length;i++)if(t>=s[i][0])y+= (s[i][1]-s[i-1][1])*(1-Math.exp(-(t-s[i][0])*7));scrollTo(0,y+ (t%1)*6);
const q=document.getElementById('tap');if(fresh!==null){const a=t-fresh;q.style.opacity=Math.max(0,1-a*1.6);q.style.transform='scale('+(.6+a*1.5)+')'}
const v=document.querySelector('video');if(v){const r=v.getBoundingClientRect();if(r.bottom>0&&r.top<768){const T=(f/30)%(v.duration-.1);if(Math.abs(v.currentTime-T)>.02){await new Promise(k=>{v.onseeked=k;v.currentTime=T;setTimeout(k,400)})}}}},{t,s:d.s,fresh,f});
await p.screenshot({path:'f/'+n+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92})}
console.log(n,N);await c.close()}}));await b.close()})()
