# O.T.M. reel: historic footage only, cut to its own live sound. usage: otm.py s T.. | otm.py render f0 f1 out
import sys
A=sys.argv[:];sys.argv=['x']
import cutweb as w,json,os,subprocess,numpy as np,cv2,math
from cutweb import *
sys.path.insert(0,'otm');m=w.m
U='/mnt/user-data/uploads/OTM_SihlAreal.wmv';SRC=dict(g=('otm/src/g.mp4',640,480),o=('otm/src/o.mp4',320,240),b=('otm/src/b.mp4',320,240),s=(U,640,480))
J=json.load(open('otm/tl.json'));CH=[(t0,t1,k,a) for k,a,t0,t1 in J['tl']];END=J['end']
# T, mode, crop(s), colour, optional foreign clip (source, in)
F_='F';S_='S';ALL=(.5,.5,.86)
SH=[(0,F_,[(.22,.5,.42)],'C'),(1.2,F_,[(.52,.5,.42)],'C'),(2.4,F_,[(.32,.5,.42)],'C'),
 (3.6,S_,[(.56,.40,.86),(.56,.64,.5)],'C'),(5.8,F_,[(.56,.55,.42)],'C'),(8.0,S_,[(.42,.36,.50),(.58,.66,.62)],'C'),(10.25,F_,[(.42,.5,.42)],'R'),(11.35,S_,[(.5,.40,.86),(.5,.64,.46)],'C'),
 (12.48,F_,[(.62,.5,.42)],'C'),(14.7,S_,[(.56,.38,.60),(.32,.70,.60)],'C'),(16.95,F_,[(.22,.5,.40)],'R'),(18.05,F_,[(.60,.44,.34)],'C'),(19.15,S_,[(.34,.66,.50),(.56,.40,.50)],'C'),
 (21.36,F_,[(.40,.5,.42)],'C'),(23.5,S_,[(.45,.45,.86),(.36,.55,.46)],'C'),(25.65,F_,[(.42,.5,.38)],'R'),(27.4,S_,[(.45,.42,.86),(.52,.55,.46)],'C'),(29.0,F_,[(.48,.5,.42)],'C'),
 (30.5,S_,[(.52,.45,.84),(.40,.50,.50)],'C',('o',9.3)),(32.0,F_,[(.36,.5,.42)],'C',('o',27.0)),(33.3,F_,[(.30,.5,.42)],'C'),(34.6,F_,[(.64,.5,.42)],'C',('o',20.0)),(36.0,S_,[(.60,.45,.80),(.80,.32,.40)],'C'),(37.4,F_,[(.36,.5,.42)],'C',('o',47.0)),(38.5,S_,[(.45,.60,.80),(.24,.80,.44)],'C'),
 (39.63,S_,[(.50,.36,.86),(.50,.64,.80)],'C'),(42.0,F_,[(.68,.5,.42)],'R'),(43.6,S_,[(.45,.45,.86),(.26,.42,.44)],'C',('b',11.6)),(44.8,S_,[(.45,.60,.86),(.40,.66,.50)],'C'),(47.0,F_,[(.36,.5,.42)],'C'),(48.7,S_,[(.34,.52,.58),(.76,.62,.50)],'C'),
 (50.2,F_,[(.42,.5,.42)],'B',('s',24.6)),(50.95,F_,[(.5,.5,.42)],'B',('s',15.0)),(51.6,F_,[(.40,.5,.42)],'R',('s',44.8)),(52.3,F_,[(.68,.5,.42)],'B',('s',129.6)),(53.12,F_,[(.42,.5,.42)],'C',('s',169.7)),(53.9,F_,[(.45,.5,.42)],'B',('s',27.6)),(54.4,F_,[(.36,.5,.42)],'C'),
 (END,F_,[(.5,.5,.42)],'R',('g',12.5))]
# every cut lands on the nearest strong hit of the live sound
import wave
from beat import ons,fr
x=wave.open('otm/mix.wav');x=np.frombuffer(x.readframes(x.getnframes()),np.int16).reshape(-1,2).mean(1)/32768;x=x[:len(x)//4*4].reshape(-1,4).mean(1);ON=ons(x,30,6000)
def snap(t):
    if t==0 or any(abs(t-c[0])<.02 for c in CH) or t==END:return t
    a,z=int((t-.32)*fr),int((t+.32)*fr);return (a+int(ON[a:z].argmax()))/fr
CT=[]
for s in SH:CT.append(snap([q for q in [c[0] for c in CH]+[END,s[0]] if abs(q-s[0])<.02][0]))
CT=[round(t*30)/30 for t in CT]
HIT=[i/fr for i in range(2,len(ON)-2) if ON[i]>4 and ON[i]==ON[max(0,i-20):i+21].max()]
_seg={}
def seg(k,a,L):
    q=(k,round(a,2))
    if q not in _seg:
        p,W_,H_=SRC[k];r=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%max(0,a),'-i',p,'-t','%.3f'%(L+.2),'-an','-vf','fps=30,scale=%d:%d:flags=bicubic'%(W_,H_),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        v=np.frombuffer(r,np.uint8).reshape(-1,H_,W_,3)
        y=v[:,::4,::4].max(3).reshape(len(v),-1);hi=np.percentile(y,96.5 if k!='g' else 98,axis=1);lo=np.percentile(y,18,axis=1);n=min(31,len(v)//2*2-1);pad=lambda z:np.convolve(np.pad(z,n//2,'edge'),np.ones(n)/n,'valid')
        _seg[q]=(v,pad(lo),pad(hi))
        while len(_seg)>2:del _seg[next(iter(_seg))]
    return _seg[q]
TOP=dict(g=.90,o=1.0,b=1.0,s=1.0)
def crop(a,k,cr,hh,z):
    h,W_=a.shape[:2];cx,cy,wd=cr;wd*=z;x0,x1,y0,y1=(.025*W_,.975*W_,.012*h,.962*h) if k=='g' else (.012*W_,.988*W_,.012*h,.988*h)
    pw=wd*W_;ph=pw*hh/W;s=min(1,(x1-x0)/pw,(y1-y0)/ph);pw*=s;ph*=s;X=min(max(cx*W_,x0+pw/2),x1-pw/2);Y=min(max(cy*h,y0+ph/2),y1-ph/2);s=W/pw
    return cv2.warpAffine(a,np.float32([[s,0,W/2-X*s],[0,s,hh/2-Y*s]]),(W,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def pic(i,T,f):
    s=SH[i];t0=CT[i];t1=(CT+[59])[i+1]
    if len(s)>4:k,a=s[4];v,lo,hi=seg(k,a,t1-t0);n=T-t0
    else:
        c_=[c for c in CH if c[0]-.02<=t0][-1];k=c_[2];v,lo,hi=seg(k,c_[3],c_[1]-c_[0]);n=T-c_[0]
    n=min(len(v)-1,max(0,int(round(n*30))));a=v[n]
    if k!='g':a=cv2.LUT(a,np.clip((np.arange(256)-lo[n]*.8)/max(40,hi[n]-lo[n]*.8),0,1)[:].__pow__(.82 if k=='o' else .56 if k=='b' else .75).__mul__(238).astype(np.uint8))
    elif c.H and s[3]=='C':a=cv2.convertScaleAbs(a,alpha=1.12)
    z=1.03-.07*min(1,(T-t0)/max(.5,t1-t0))
    if s[1]==F_:im=crop(a,k,s[2][0],H,z)
    else:im=np.vstack([crop(a,k,s[2][0],956,z),np.full((8,W,3),10,np.uint8),crop(a,k,s[2][1],956,2-z)])
    if s[3]=='C':
        im=m.dirty(im,f)
    else:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);l,h9=np.percentile(g[::8,::8],[8,97]) if k!='s' else (0,235);g=cv2.LUT(g,(np.clip((np.arange(256)-l)/max(30,h9-l),0,1)**.85*255).astype(np.uint8));im=tone(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),INK,DR if s[3]=='R' else BONE,1.45,-4)
    if s[1]==S_:im[956:964]=10
    return im
def W_(im,k,t,j,col,wd,cy):return ink(im,typ(k,[t],w=wd,cy=cy)[j%3],col)
def base(b,f):
    T=f/30;j=f//3;i=max(q for q in range(len(CT)) if CT[q]<=T+1e-4);im=pic(i,T,f)
    if T<CH[1][0]:
        q=min(i,2);return W_(dark(im,1330,.08),'t%d'%q,['OFFBEAT','TURNTABLE','MECHANICS.'][q],j,[WHITE,WHITE,RED][q],960,.79),0
    c0=CH[1][0]
    if c0+.0<=T<CT[4]:return sticker(im,'SCRATCH SESSION',60,1610,-3,132),0
    if CH[3][0]<=T<CT[14]:return sticker(im,'LIVE',70,1610,-4,240),0
    if CH[4][0]<=T<CT[26]:
        im=dark(im,1420,.10);W_(im,'bf','DJ BLOODFIRE',j,WHITE,960,.80)
        if T>=CH[4][0]+.6:W_(im,'bx','+ XNDL',j,RED,480,.90)
        return im,0
    if CT[31]<=T<CT[37]:return sticker(im,'Z\u00dcRICH 2003',70,1570,3,140,WHITE if SH[i][3]=='R' else RED,INK if SH[i][3]=='R' else WHITE),0
    if T>=CT[-1]:
        im=np.clip(im*.42,0,255).astype(np.uint8);W_(im,'e0','O.T.M.',j,WHITE,940,.42)
        if T>=END+.45:W_(im,'e1','OFFBEAT TURNTABLE MECHANICS',j,RED if 0 else WHITE,940,.585)
        if T>=END+.9:sticker(im,'100 % LIVE SOUND',190,1330,-3,96)
    return im,0
_CB=[(t-.2)/B for t in CT];w.base=base;w.cuts=lambda:_CB;w.DROP=tuple((c[0]-.2)/B for c in CH[1:2]+CH[3:])+((END-.2)/B,)
# picture kick follows the hits of the sound, not a fixed grid
import inspect
src=inspect.getsource(w.frame).replace('beat=(b%1)*B','beat=min([f/30-h for h in HIT if h<=f/30+.01] or [9])').replace("if t>58.05:im=(im*max(0,1-(t-58.05)/.6)).astype(np.uint8)","if f>1748:im=(im*max(0,1-(f-1748)/17)).astype(np.uint8)")
w.HIT=HIT;exec(compile(src,'fr','exec'),w.__dict__)
if __name__=='__main__':
    if A[1]=='s':
        os.makedirs('so',exist_ok=True)
        for x in A[2:]:cv2.imwrite('so/%05.2f.jpg'%float(x),w.frame(int(round(float(x)*30))),[1,88])
    elif A[1]=='cuts':print(CT)
    else:
        a,z,o=int(A[2]),int(A[3]),A[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(cv2.cvtColor(w.frame(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
