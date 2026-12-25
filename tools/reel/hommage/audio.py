# slow recording (m5) first, then drum and bass (m2): m2's first downbeat (.54) lands on bar 28 of m5
import numpy as np,wave,subprocess
SR=48000
def rd(k):
    w=wave.open('otm/src/%s.wav'%k);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
a,b=rd('m2'),rd('m5');rms=lambda x:float(np.sqrt((x**2).mean()))
b=b*min(rms(a[:int(20*SR)])/rms(b[int(38*SR):int(60*SR)]),1.35)
print('len m2 %.3f m5 %.3f'%(len(a)/SR,len(b)/SR))
S=28*2.6122;st=S-.54;n0=int(st*SR);N=n0+len(a);o=np.zeros((N,2),np.float32)
b=b[:int(S*SR)];F=int(.05*SR);j=len(b)
print('m2 Anfang rms',[round(rms(a[int(q*SR):int((q+.05)*SR)]),3) for q in(0,.05,.1,.2,.3,.4,.5,.54,.6)],'m5 Ende',[round(rms(b[j-int(q*SR):j-int((q-.05)*SR)]),3) for q in(.6,.5,.4,.3,.2,.1,.05)])
e=int(.012*SR);cut=min(j,int((S-.002)*SR));b=b[:cut].copy();b[-e:]*=np.linspace(1,0,e)[:,None];o[:len(b)]+=b
c=a.copy();lead=int(.54*SR)-int(.004*SR);c[:lead]*=(np.linspace(0,1,lead)**3)[:,None];c[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None];o[n0:n0+len(c)]+=c
o*=.7;print('gesamt %.3f'%(N/SR),'Naht %.3f'%S)
w=wave.open('otm/raw3.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','otm/raw3.wav','-af','volume=1.1dB,alimiter=limit=0.87:level=0','-ar','48000','-c:a','pcm_s16le','otm/mix3.wav'],check=True)
