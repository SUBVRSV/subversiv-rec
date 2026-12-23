import numpy as np,subprocess
B=.78145;SR=48000
def rd(p,a,d):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ss',str(a),'-t',str(d),'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
L=int((74*B+1.1)*SR);o=np.zeros((L,2),np.float32);t=np.arange(L)/SR-1.1;b=t/B
r=rd('/home/claude/subversiv-rec/video/ig/DgkBaP7x-Ob.mp4',94.335-1.1,1.1+41*B)
s0=244.312-(40-36)*B;s=rd('/mnt/user-data/uploads/STOICH-operation_weirdo_externded_final_inst.wav',s0,40*B)*10**(-6.1/20)
R=np.zeros_like(o);R[:len(r)]=r[:L];S=np.zeros_like(o);i=int((36*B+1.1)*SR);S[i:i+len(s)]=s[:L-i]
from scipy.signal import butter,sosfilt,sosfiltfilt
bp=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=0)
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
# the voice of the second part rises thin (no bass) under the last rap line, full sound only from beat 40
hp=sosfiltfilt(butter(4,420,'high',fs=SR,output='sos'),S,axis=0)
rise=sm((b-36.2)/3.4)*.9;full=sm((b-39.72)/.26);So=hp*(rise*(1-full))[:,None]+S*full[:,None]
# rap ends with its line, last word echoes away on the beat
end=39.78;gr=1-sm((b-end)/.16);Ro=R*gr[:,None]
w=(sm((b-38.7)/.1)*(1-sm((b-end)/.1)))[:,None]*bp(R,380,3800);E=np.zeros_like(o)
for n in range(1,6):
    d=int(n*B*.75*SR);x=bp(w,420,3400/(1+.35*n))*1.15*.58**(n-1);E[d:]+=x[:-d]
E*=sm((b-39.6)/.2)[:,None]
o=Ro+So+E
for q in np.arange(35,44,.5):
    z=(b>=q)&(b<q+.5);print('Schlag %.1f  rap %.1f  gesang %.1f  echo %.1f  summe %.1f dB'%(q,*[20*np.log10(np.sqrt((v[z]**2).mean())+1e-6) for v in(Ro,So,E,o)]))
T=L/SR;tt=np.arange(L)/SR;o*=(np.clip(tt/.015,0,1)*np.clip((T-tt)/2.2,0,1))[:,None]
print('peak',np.abs(o).max(),'len',T);p=np.abs(o).max()
if p>.89:o=np.where(np.abs(o)>.75,np.sign(o)*(.75+.14*np.tanh((np.abs(o)-.75)/.14)),o)
import wave;w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes());w.close()
