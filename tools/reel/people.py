import re,json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
s=open('cutreal.py').read();ns={};exec(s[s.index('SH=['):s.index('COV2=')],ns);SH=ns['SH'];L=json.load(open('ppl.json'))
ends=sorted([q[0] for q in SH]+[8,24,48,69,82]+[23,33,60,73]);c=cv2.VideoCapture('out/Relaunch Reel REAL PEOPLE.mp4')
W,H=300,470;f=ImageFont.truetype('anton.ttf',44);g=ImageFont.truetype('cousine.ttf',22);T=[];out=[];n=0
for q in SH:
    if not isinstance(q[1],int):continue
    n+=1;e=next(x for x in ends if x>q[0]+1e-6);t0=q[0]*2/3+.2;t1=e*2/3+.2
    a=cv2.cvtColor(np.array(Image.open(L[q[1]]).convert('RGB')),cv2.COLOR_RGB2BGR)
    c.set(cv2.CAP_PROP_POS_FRAMES,int((t0+t1)/2*30));_,v=c.read();v=cv2.resize(v,(225,400),interpolation=cv2.INTER_AREA)
    h=400;w=int(a.shape[1]*h/a.shape[0]);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    if w>534:a=a[:,(w-534)//2:(w-534)//2+534];w=534
    t=np.full((H,780,3),14,np.uint8);t[60:460,10:235]=v;t[60:460,245:245+w]=a;im=Image.fromarray(t[...,::-1]);d=ImageDraw.Draw(im);d.text((10,0),str(n),font=f,fill=(214,40,40));d.text((80,18),'%0.1f s'%t0,font=g,fill=(235,235,235));T.append(np.array(im));out.append((n,round(t0,1),q[1],L[q[1]].split('/')[-1]))
json.dump(out,open('people.json','w'));print(n,len({o[2] for o in out}))
P=[T[i:i+18] for i in range(0,len(T),18)]
for k,p in enumerate(P,1):
    while len(p)%3:p.append(np.full_like(T[0],14))
    Image.fromarray(np.vstack([np.hstack(p[i:i+3]) for i in range(0,len(p),3)])).save('out/Leute im Relaunch Reel %d.jpg'%k,quality=88)
print(out)
