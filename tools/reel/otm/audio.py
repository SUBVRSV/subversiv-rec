import sys;sys.path.insert(0,'otm')
import numpy as np,wave,json,subprocess
from beat import ons,fr
SR=48000
def rd(k):
    w=wave.open('otm/src/%s.wav'%k);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
import os
# clean and level every source first
F=dict(g='highpass=f=45,afftdn=nr=9:nf=-38,equalizer=f=90:t=q:w=1:g=3,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=-34dB:ratio=3:attack=6:release=120:makeup=8dB',o='highpass=f=35,acompressor=threshold=-16dB:ratio=2:attack=10:release=150',b='highpass=f=35,acompressor=threshold=-16dB:ratio=2:attack=10:release=150')
for k,f in F.items():subprocess.run(['ffmpeg','-v','error','-y','-i','otm/src/%s.wav'%k,'-af',f+',loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-c:a','pcm_s16le','otm/src/%sc.wav'%k],check=True)
G=rd('gc');mono=lambda x:x[:len(x)//4*4].mean(1).reshape(-1,4).mean(1)
g=mono(G);feat=np.stack([ons(g,30,180),ons(g,180,900),ons(g,900,5000)])
a0=59.33;bar=4*60/108.1;a1=a0+4*bar
# splice: what follows s should sound like what followed a1, on the same place of the bar
w=int(bar*2*fr);R=feat[:,int((a1-bar)*fr):int((a1-bar)*fr)+w];best=[]
for s in np.arange(146,151.2,1/fr):
    q=feat[:,int((s-bar)*fr):int((s-bar)*fr)+w];best.append((np.mean([np.corrcoef(R[i],q[i])[0,1] for i in range(3)]),s))
best.sort(reverse=True);print(best[:6]);s0=best[0][1];s1=s0+4*bar
# timeline: (source, in, out)
TL=[('gc',2.0,2.0+3.6),('gc',a0,a1),('gc',s0,s1),('oc',57.2,57.2+18.27),('bc',18.16,18.16+15.85)]
X=int(.012*SR);out=np.zeros((int(60*SR),2),np.float32);pos=0.;meta=[]
for k,a,b in TL:
    x=rd(k)[int(a*SR)-X:int(b*SR)+X].copy();r=np.linspace(0,1,2*X)[:,None];x[:2*X]*=np.sin(r*np.pi/2);x[-2*X:]*=np.cos(r*np.pi/2)
    p=int(pos*SR)-X
    if p<0:x=x[-p:];p=0
    out[p:p+len(x)]+=x;meta.append((k[0],a,round(pos,4),round(pos+b-a,4)));pos+=b-a
# end: the square again, crowd and MC, under the end card
x=rd('gc')[int(12.5*SR):int(16.9*SR)].copy();n=len(x);e=np.ones(n);e[:int(.35*SR)]=np.linspace(0,1,int(.35*SR));e[-int(1.5*SR):]=np.linspace(1,0,int(1.5*SR))**1.5
p=int((pos-.25)*SR);out[p:p+n]+=x*e[:,None]*.8
json.dump(dict(tl=meta,end=pos),open('otm/tl.json','w'));print(meta,pos)
out=out[:int(58.9*SR)]
w=wave.open('otm/raw.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','otm/raw.wav','-af','loudnorm=I=-13.5:TP=-1.2:LRA=8,alimiter=limit=0.89','-ar','48000','otm/mix.wav'],check=True)
y=rd('../mix') if 0 else None
