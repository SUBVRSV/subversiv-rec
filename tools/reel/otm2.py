# O.T.M. reel: historic footage only, cut to its own live sound. usage: otm.py s T.. | otm.py render f0 f1 out
import sys
A=sys.argv[:];sys.argv=['x']
import cutweb as w,json,os,subprocess,numpy as np,cv2,math
from cutweb import *
sys.path.insert(0,'otm');m=w.m
U='/mnt/user-data/uploads/OTM_SihlAreal.wmv';SRC=dict(g=('otm/src/g.mp4',640,480),o=('otm/src/o.mp4',320,240),b=('otm/src/b.mp4',320,240),s=(U,640,480),t=('/mnt/user-data/uploads/fe4f892a-subversion2_trailer01.wmv',640,480))
K=21.852;Q=2.6122;q_=lambda k:K+Q*k   # bars of the second live recording
END=q_(13)
CH=[(0,3.2,'g',2.0),(3.2,12.52,'g',59.33),(12.52,K,'g',150.36),(K,q_(6),'o',57.2),(q_(6),q_(9),'b',18.16),(q_(9),q_(11),'s',0),(q_(11),END,'b',28.6)]
SPD=dict(t=1.,g=.9,o=1.03,b=.9,s=1.)   # hands slowed or sped up to the tempo of the recording
F_='F';S_='S'
W3=(.5,.5,.86);M_=lambda k:.54+2.664*k
W3=(.5,.5,.86);M_=lambda k:.54+2.664*k
SH=[(0,F_,[(.52,.5,.42)],'B',('s',9.0),'1'),(1.2,F_,[(.25,.5,.42)],'R',('s',16.6),'2'),
 (M_(1),S_,[W3,(.72,.72,.46)],'B',('s',31.2),'z'),(M_(1.75),F_,[(.60,.5,.42)],'B',('s',38.6),'z'),(M_(2.25),F_,[(.45,.5,.42)],'R',('s',47.0),'z'),(M_(3),F_,[(.36,.5,.42)],'B',('s',11.4)),(M_(3.5),F_,[(.26,.5,.42)],'B',('s',18.6)),
 (M_(4),F_,[(.70,.5,.42)],'B',('s',68.0)),(M_(4.5),S_,[W3,(.30,.45,.50)],'B',('s',21.2)),(M_(5.25),F_,[(.52,.5,.42)],'R',('s',41.0)),(M_(5.75),F_,[(.58,.5,.42)],'B',('s',96.0)),(M_(6.25),F_,[(.74,.5,.42)],'B',('s',131.4)),(M_(6.75),F_,[(.62,.5,.42)],'R',('s',127.4)),(M_(7.3),F_,[(.38,.5,.42)],'B',('s',35.2)),
 (K,S_,[W3,(.64,.40,.46)],'C',('o',14.4)),(q_(.75),F_,[(.64,.5,.42)],'C',('o',31.0)),(q_(1.25),F_,[(.38,.5,.42)],'C',('o',41.6)),(q_(1.75),F_,[(.38,.5,.42)],'R',('o',50.0)),(q_(2.25),S_,[W3,(.40,.50,.46)],'C',('o',37.6)),(q_(3),F_,[(.62,.5,.42)],'C',('o',54.0)),(q_(3.5),F_,[(.40,.5,.42)],'B',('o',77.6)),(q_(4),S_,[W3,(.80,.32,.36)],'C',('o',82.0)),(q_(4.75),F_,[(.36,.5,.42)],'C',('o',23.0)),(q_(5.25),F_,[(.64,.5,.42)],'B',('o',17.0)),
 (q_(6),S_,[W3,(.24,.36,.40)],'C',('b',14.6)),(q_(6.75),F_,[(.58,.5,.42)],'B',('b',9.0)),(q_(7.25),F_,[(.20,.5,.42)],'R',('b',16.2)),(q_(7.75),F_,[(.42,.5,.42)],'C',('b',35.2)),
 (q_(8.25),F_,[(.60,.5,.42)],'B',('t',5.4),'a'),(q_(9),F_,[(.42,.5,.42)],'B',('t',8.3),'a'),(q_(9.75),F_,[(.42,.5,.42)],'R',('t',71.4),'a'),(q_(10.4),F_,[(.52,.5,.42)],'B',('t',79.0)),
 (q_(11),F_,[(.66,.5,.42)],'B',('t',86.6)),(q_(11.5),F_,[(.40,.5,.42)],'B',('t',44.4)),(q_(12),S_,[W3,(.50,.55,.46)],'R',('t',92.4)),(q_(12.5),F_,[(.58,.5,.42)],'B',('t',81.0)),
 (END,F_,[(.45,.5,.42)],'R',('s',42.0))]
# every cut lands on the nearest strong hit of the live sound
import wave
from beat import ons,fr
x=wave.open('otm/mix2.wav');x=np.frombuffer(x.readframes(x.getnframes()),np.int16).reshape(-1,2).mean(1)/32768;x=x[:len(x)//4*4].reshape(-1,4).mean(1);ON=ons(x,30,6000)
def snap(t):
    if t==0 or any(abs(t-c[0])<.02 for c in CH) or t==END:return t
    a,z=int((t-.32)*fr),int((t+.32)*fr);return (a+int(ON[a:z].argmax()))/fr
CT=[]
for s in SH:CT.append(snap([q for q in [c[0] for c in CH]+[END,s[0]] if abs(q-s[0])<.02][0]))
CT=[round(t*30)/30 for t in CT]
HIT=[i/fr for i in range(2,len(ON)-2) if ON[i]>4 and ON[i]==ON[max(0,i-20):i+21].max()]
_seg={}
# every shot starts where its own scratches fall best on the scratches and hits of the recording
def match():
    if os.path.exists('otm/match2.json'):return json.load(open('otm/match2.json'))
    from beat import rd
    E={k:np.convolve(ons(rd(k),200,6000),np.hanning(15),'same') for k in 'gob'};N=np.convolve(ons(x,200,6000),np.hanning(15),'same');R=[]
    for i,s in enumerate(SH):
        t0=CT[i];L=min((CT+[59])[i+1]-t0,2.7)
        if len(s)>4:k,a=s[4];w_=.8
        else:c_=[c for c in CH if c[0]-.02<=t0][-1];k=c_[2];a=c_[3]+(t0-c_[0])*SPD[k];w_=.6
        if k in 'st' or k=='g' and (a<22 or 53<a<56) or i==len(SH)-1:R.append(a);continue
        t=np.arange(0,L,1/fr);n=np.interp(t0+t,np.arange(len(N))/fr,N);best=max((np.corrcoef(n,np.interp(a+d+t*SPD[k],np.arange(len(E[k]))/fr,E[k]))[0,1]-.03*abs(d),a+d) for d in np.arange(-w_,w_,.01));print(i,k,round(a,2),'->',round(best[1],2),'corr %.2f'%best[0]);R.append(float(best[1]))
    json.dump(R,open('otm/match2.json','w'));return R
MT=match()
def seg(k,a,L):
    q=(k,round(a,2))
    if q not in _seg:
        p,W_,H_=SRC[k];r=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%max(0,a),'-i',p,'-t','%.3f'%(L+.2),'-an','-vf','fps=30,scale=%d:%d:flags=bicubic'%(W_,H_),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        v=np.frombuffer(r,np.uint8).reshape(-1,H_,W_,3)
        y=v[:,::4,::4].max(3).reshape(len(v),-1);hi=np.percentile(y,96.5 if k!='g' else 98,axis=1);lo=np.percentile(y,18,axis=1);n=min(31,len(v)//2*2-1);pad=lambda z:np.convolve(np.pad(z,n//2,'edge'),np.ones(n)/n,'valid')
        if k=='t':   # strobe: hold the last lit frame through the blackouts
            e=y.mean(1);ok=np.where(e>=np.percentile(e,97)*.6)[0];v=v[[ok[max(0,np.searchsorted(ok,i,'right')-1)] for i in range(len(v))]];y=v[:,::4,::4].max(3).reshape(len(v),-1)
        _seg[q]=(v,np.percentile(y,30,axis=1),np.percentile(y,96.5,axis=1)) if k=='t' else (v,pad(lo),pad(hi))   # strobe: own exposure per frame
        while len(_seg)>2:del _seg[next(iter(_seg))]
    return _seg[q]
TOP=dict(t=1.,g=.90,o=1.0,b=1.0,s=1.0)
def crop(a,k,cr,hh,z):
    h,W_=a.shape[:2];cx,cy,wd=cr;wd*=z;x0,x1,y0,y1=(.025*W_,.975*W_,.012*h,.962*h) if k=='g' else (.012*W_,.988*W_,.012*h,.988*h)
    pw=wd*W_;ph=pw*hh/W;s=min(1,(x1-x0)/pw,(y1-y0)/ph);pw*=s;ph*=s;X=min(max(cx*W_,x0+pw/2),x1-pw/2);Y=min(max(cy*h,y0+ph/2),y1-ph/2);s=W/pw
    return cv2.warpAffine(a,np.float32([[s,0,W/2-X*s],[0,s,hh/2-Y*s]]),(W,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def pic(i,T,f):
    s=SH[i];t0=CT[i];t1=(CT+[59])[i+1]
    k=s[4][0] if len(s)>4 else [c for c in CH if c[0]-.02<=t0][-1][2];v,lo,hi=seg(k,MT[i],t1-t0);n=(T-t0)*SPD[k]
    n=min(len(v)-1,max(0,int(round(n*30))));a=v[n]
    if k=='t':a=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.LUT(a,(np.clip((np.arange(256)-lo[n]*1.02)/max(20,hi[n]-lo[n]),0,1)**.8*235).astype(np.uint8))
    elif k!='g':a=cv2.LUT(a,np.clip((np.arange(256)-lo[n]*.8)/max(40,hi[n]-lo[n]*.8),0,1)[:].__pow__(.82 if k=='o' else .56 if k=='b' else .7).__mul__(238).astype(np.uint8))
    elif c.H and s[3]=='C':a=cv2.convertScaleAbs(a,alpha=1.12)
    z=1.03-.07*min(1,(T-t0)/max(.5,t1-t0))
    if s[1]==F_:im=crop(a,k,s[2][0],H,z)
    else:im=np.vstack([crop(a,k,s[2][0],956,z),np.full((8,W,3),10,np.uint8),crop(a,k,s[2][1],956,2-z)])
    if s[3]=='C':
        im=m.dirty(cv2.convertScaleAbs(im,alpha=.86),f)
    else:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);l,h9=np.percentile(g[::8,::8],[8,97]) if k not in 'st' else (0,235);g=cv2.LUT(g,(np.clip((np.arange(256)-l)/max(30,h9-l),0,1)**.85*255).astype(np.uint8));im=tone(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),INK,DR if s[3]=='R' else BONE,1.5,-34 if s[3]=='B' else -22)
    if s[1]==S_:im[956:964]=10
    return im
def W_(im,k,t,j,col,wd,cy):return ink(im,typ(k,[t],w=wd,cy=cy)[j%3],col)
def base(b,f):
    T=f/30;j=f//3;i=max(q for q in range(len(CT)) if CT[q]<=T+1e-4);im=pic(i,T,f);inv=SH[i][3]=='R'
    q=SH[i][5] if len(SH[i])>5 else ''
    if q and q in '12':return W_(dark(im,1330,.08),'u'+q,'O.T.M.' if q=='1' else 'LIVE.',j,WHITE,900 if q=='1' else 620,.80),0
    if q=='a':return sticker(im,'AUGSBURG 2006',70,1570,-3,140,WHITE if inv else RED,INK if inv else WHITE),0
    if q=='x':return sticker(im,'X-LARGE FESTIVAL',60,1610,-3,124),0
    if q=='c':return sticker(im,'SCRATCH SESSION',60,1610,-3,132),0
    if q=='l':return sticker(im,'LIVE',70,1610,-4,240),0
    if q=='d':
        im=dark(im,1420,.10);W_(im,'bf','DJ BLOODFIRE',j,WHITE,960,.80)
        if T>=CT[i]+.6:W_(im,'bx','+ XNDL',j,RED,480,.90)
        return im,0
    if q=='z':return sticker(im,'Z\u00dcRICH 2003',70,1570,3,140,WHITE if inv else RED,INK if inv else WHITE),0
    if i==len(SH)-1:
        im=np.clip(im*.40,0,255).astype(np.uint8)
        for q,(t,y) in enumerate((('OFFBEAT',.36),('TURNTABLE',.485),('MECHANICS.',.60))):
            if T>=END+.33*q:W_(im,'v%d'%q,t,j,[WHITE,WHITE,RED][q],860,y)
    return im,0
_CB=[(t-.2)/B for t in CT];w.base=base;w.cuts=lambda:_CB;w.DROP=tuple((v-.2)/B for v in(CT[2],K,q_(6),q_(11),END))
# picture kick follows the hits of the sound, not a fixed grid
import inspect
src=inspect.getsource(w.frame).replace('beat=(b%1)*B','beat=min([f/30-h for h in HIT if h<=f/30+.01] or [9])').replace("if t>58.05:im=(im*max(0,1-(t-58.05)/.6)).astype(np.uint8)","if f>1748:im=(im*max(0,1-(f-1748)/17)).astype(np.uint8)")
w.HIT=HIT;exec(compile(src,'fr','exec'),w.__dict__)
if __name__=='__main__':
    if A[1]=='s':
        os.makedirs('so2',exist_ok=True)
        for x in A[2:]:cv2.imwrite('so2/%05.2f.jpg'%float(x),w.frame(int(round(float(x)*30))),[1,88])
    elif A[1]=='cuts':print(CT)
    else:
        a,z,o=int(A[2]),int(A[3]),A[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(cv2.cvtColor(w.frame(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
