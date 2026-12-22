# profile portrait for the label archive: cut from the press kit cover (scratches, grain), fading into the black page
import numpy as np,cv2
a=cv2.imread('/home/claude/kit/c1.jpg').astype(np.float32);h,w=a.shape[:2];s=1190;c=a[h-s:h,w-s:w].copy()
rng=np.random.default_rng(12);L=np.zeros((s,s),np.float32)
for _ in range(16):   # more fine film scratches, same direction as on the cover
    x=rng.uniform(30,s-30);y0=int(rng.uniform(-200,s*.7));n=int(rng.uniform(200,800));v=rng.uniform(22,60);d=rng.uniform(-.012,.012);ph=rng.uniform(0,6)
    p=[(int((x+d*i+1.5*np.sin(i/90+ph))*8),(y0+i)*8) for i in range(0,n,8)]
    l=np.zeros_like(L);cv2.polylines(l,[np.array(p,np.int32)],False,1.,1,cv2.LINE_AA,3);f=np.convolve(rng.uniform(.2,1,s+60),np.ones(61)/61,'valid')[:s,None];L=np.maximum(L,l*f*v)
c=c+L[...,None]*(1-c/255*.55)
e=lambda t,n:np.clip(t/n,0,1)**2*(3-2*np.clip(t/n,0,1));y,x=np.mgrid[:s,:s].astype(np.float32)
m=e(x,260)*e(s-1-x,170)*e(y,200)*e(s-1-y,240);c=c*m[...,None]
cv2.imwrite('covers/xndl-portrait2.jpg',np.clip(c,0,255).astype(np.uint8),[1,93])
