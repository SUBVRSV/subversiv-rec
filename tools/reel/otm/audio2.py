import numpy as np,wave,subprocess
SR=48000
def rd(k):
    w=wave.open('otm/src/%s.wav'%k);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
a,b=rd('m2'),rd('m5');T1=.54+8*2.664;S5=36.571-.033;X=int(.006*SR)
rms=lambda x:np.sqrt((x**2).mean());g=rms(a[:int(20*SR)])/rms(b[int(38*SR):int(60*SR)]);print('gain',20*np.log10(g));g=min(g,1.35)
out=np.zeros((int(58.9*SR),2),np.float32);n=int(T1*SR);r=np.linspace(0,1,2*X)[:,None]
x=a[:n+X].copy();x[-2*X:]*=np.cos(r*np.pi/2);out[:len(x)]+=x
y=b[int(S5*SR)-X:].copy()*g;y[:2*X]*=np.sin(r*np.pi/2);y=y[:len(out)-(n-X)];y[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None];out[n-X:n-X+len(y)]+=y;print(T1,(n-X+len(y))/SR)
out*=.7;w=wave.open('otm/raw2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','otm/raw2.wav','-af','volume=1.1dB,alimiter=limit=0.87:level=0','-ar','48000','-c:a','pcm_s16le','otm/mix2.wav'],check=True)
