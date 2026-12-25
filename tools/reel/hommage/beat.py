import numpy as np,wave
def rd(k):
    w=wave.open('otm/src/%s.wav'%k);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768;return x[:len(x)//4*4].reshape(-1,4).mean(1) # 12k
h=60;fr=200
def ons(x,lo,hi):
    n=512;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x,(n//2,n)),n)[::h]*np.hanning(n),axis=1));f=np.fft.rfftfreq(n,1/12000);S=S[:,(f>=lo)&(f<hi)]
    o=np.maximum(0,np.diff(np.log1p(30*S),axis=0)).sum(1);o=np.maximum(0,o-np.convolve(o,np.ones(80)/80,'same'));return o/o.std()
def fit(o,a,b,r):
    t=np.arange(len(o))/fr;best=[]
    m=(t>=a)&(t<b);T=t[m];O=np.convolve(o,np.hanning(9),'same')[m]
    for bpm in np.arange(r[0],r[1],.05):
        z=(O*np.exp(-2j*np.pi*T*bpm/60)).sum()+.6*(O*np.exp(-4j*np.pi*T*bpm/60)).sum()*0
        best.append((abs(z)/O.sum(),bpm,(-np.angle(z)/(2*np.pi))*60/bpm))
    return max(best)
if __name__=='__main__':
    for k,segs in dict(g=[(a,a+12,(104,112)) for a in range(56,152,8)],o=[(a,a+10,(80,98)) for a in range(6,80,6)],b=[(a,a+10,(98,106)) for a in range(2,32,5)]).items():
        x=rd(k);l=ons(x,30,200);h_=ons(x,1500,6000);a_=ons(x,30,6000)
        for a,b,r in segs:
            q=fit(l,a,b,r);p=fit(a_,a,b,r);
            print(k,a,b,'low %.2f bpm %.2f ph %.3f | all %.2f bpm %.2f ph %.3f | mid-high onset/s %.2f'%(*[q[0],q[1],q[2]%(60/q[1])],*[p[0],p[1],p[2]%(60/p[1])],(h_[a*fr:b*fr]>2.5).sum()/(b-a)))
