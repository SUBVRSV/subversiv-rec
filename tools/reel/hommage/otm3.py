# O.T.M. reel: historic footage only, cut to its own live sound. usage: otm.py s T.. | otm.py render f0 f1 out
import sys
A=sys.argv[:];sys.argv=['x']
import cutweb as w,json,os,subprocess,numpy as np,cv2,math
from cutweb import *
sys.path.insert(0,'otm');m=w.m
U='/mnt/user-data/uploads/OTM_SihlAreal.wmv';SRC=dict(g=('otm/src/g.mp4',640,480),o=('otm/src/o.mp4',320,240),b=('otm/src/b.mp4',320,240),s=(U,640,480),t=('/mnt/user-data/uploads/fe4f892a-subversion2_trailer01.wmv',640,480))
PB='/home/claude/sv/src/Bilder/';FL='03_Flyer-Artwork/';PE='04_People/';Q=2.6122;SW=28*Q;q_=lambda k:(25+k)*Q if k<3 else SW+2.664*(k-3);K=q_(0)   # both recordings complete, seam on the downbeat
TOT=140.2;END=q_(26)
CH=[(0,K,'s',0),(K,q_(5.5),'o',0),(q_(5.5),q_(8),'b',0),(q_(8),q_(15),'t',0),(q_(15),TOT,'s',0)]
SPD=dict(t=1.,g=.9,o=1.03,b=.9,s=1.)   # hands slowed or sped up to the tempo of the recording
F_='F';S_='S'
W3=(.5,.5,.86);M_=lambda k:Q*k
f=lambda x,c='B':(F_,[(x,.5,.42)],c)
d=lambda x,y,z,c='B':(S_,[W3,(x,y,z)],c)
P=lambda t,p,*q:(t,(F_,[(.5,.5,.42)],'C'),'p',p,*q)
X=lambda t,n:P(t,PE+n+'.webp')
Y=lambda t,a,x=.5:(t,f(x,'C'),'s',a)
L=[P(0,'OPEN'),X(M_(1),'komanndo6-otm03'),X(M_(2),'DSC00548'),X(M_(3),'marvin-xndl'),
 X(M_(5.25),'otm03'),X(M_(6.25),'DSC00664'),X(M_(7.25),'nme'),
 X(M_(8),'DSC01613'),X(M_(8.75),'eftf06'),X(M_(9.5),'DSC01156'),X(M_(10.25),'DSC01648'),X(M_(11),'DSCN0794'),
 X(M_(11.75),'DSC00651'),X(M_(12.5),'DSC00057'),X(M_(13.25),'DSC01599'),
 P(M_(14),'03-01-2003-5-001+eftf02','pp'),P(M_(15),'DSC00498+DSC00544','pp'),X(M_(15.75),'m-w-x'),P(M_(16.25),'abzappeln+7'),(M_(17),f(.45),'s',32.4),(M_(17.4),f(.55,'C'),'s',306.6),
 (M_(17.75),f(.50),'s',28.2),(M_(18.15),f(.40),'s',39.8),(M_(18.6),f(.60,'R'),'s',21.6),
 (M_(19),f(.50),'s',7.2),(M_(19.4),f(.42),'s',20.2),(M_(19.8),f(.62),'s',23.4),(M_(20.2),f(.45,'R'),'s',45.6),P(M_(20.6),FL+'sihlcity-mai2003.webp'),(M_(21.1),f(.50),'s',133.2),(M_(21.5),f(.55),'s',10.8),Y(M_(21.9),188.2),(M_(22.3),f(.55,'R'),'s',135.6),Y(M_(22.7),205.4),(M_(23.1),f(.72),'s',134.5),(M_(23.5),f(.36,'C'),'s',153.0),(M_(23.9),f(.62,'C'),'s',310.0),(M_(24.3),f(.55),'s',36.6),(M_(24.65),f(.66),'s',66.0),
 (K,d(.64,.40,.46,'C'),'o',14.4,'c'),(q_(1),f(.64,'C'),'o',31.0,'c'),(q_(1.5),f(.38,'C'),'o',41.6,'c'),(q_(2),f(.38,'R'),'o',50.0),(q_(2.5),f(.40,'C'),'o',77.6),X(q_(3),'20'),X(q_(4.25),'locke01'),
 (q_(5.5),d(.24,.36,.40,'C'),'b',14.6),(q_(6.5),f(.58),'b',9.0),(q_(7),f(.20,'R'),'b',16.2),(q_(7.5),f(.42,'C'),'b',35.2),
 X(q_(8),'DSC00475'),(q_(8.6),f(.48),'s',41.4),(q_(9.05),f(.55),'s',103.0),X(q_(9.5),'DSC00820'),
 (q_(10.25),f(.50),'s',34.8),(q_(10.75),f(.60),'s',125.0),(q_(11.25),f(.50,'R'),'s',158.6),(q_(11.75),f(.62),'s',71.0),(q_(12.1),f(.45),'s',43.4),
 X(q_(12.5),'P1010163'),P(q_(13.5),FL+'flyerC-01a.webp'),P(q_(14.1),FL+'flyerC-02a.webp'),(q_(14.7),f(.66),'s',63.0),P(q_(15.2),FL+'confusionV-Kopie.webp'),P(q_(15.95),FL+'confusion7.webp'),P(q_(16.45),FL+'confusion7-plakat-outlines-Kopie.webp'),X(q_(17),'confusion8-02'),(q_(17.75),f(.45,'R'),'s',24.6),P(q_(18.3),FL+'OTMNME-800x.webp'),
 (q_(19),f(.45),'s',48.6),X(q_(19.6),'15'),(q_(20.1),f(.50,'R'),'s',139.2),(q_(20.7),f(.42),'s',160.6),X(q_(21.2),'db-160904kantine-0641'),X(q_(21.7),'DSC00062'),
 X(q_(22.25),'eftf04'),X(q_(23.1),'nme01'),X(q_(24),'DSC00476'),X(END,'CIMG3225-scaled')]
TX=[(M_(1),M_(3),'RECORDED LIVE','AT THE PARTIES'),(M_(3),M_(5.25),'ALL RAPS BY','MC MARVELOUS'),
 (M_(5.25),M_(6.25),'FOUNDED BY','OTM3'),(M_(7.25),M_(8),'TOGETHER WITH','NME CLICK'),
 (M_(8),M_(9.5),'GUESTS FROM','OFFBEATERS'),(M_(9.5),M_(11),'GUESTS FROM','SUBVERSIV*REC'),(M_(11),M_(11.75),'ALWAYS','LIVE'),(M_(11.75),M_(13.25),'NO COMPROMISE','HARDEST SOUND'),(M_(13.25),M_(14),'NO LIMITS','ANYTHING GOES'),
 (-9,-8,'',''),(-9,-8,'',''),(M_(17.75),M_(19),'LIVE ON STAGE','OTM3'),(M_(19),M_(20.6),'LIVE IN ZÜRICH','MAY 2003'),
 (q_(2),q_(3),'100%','INDEPENDENT'),(q_(3),q_(4.25),'WE RENTED','THE CLUBS'),(q_(4.25),q_(5.5),'WE BOOKED','THE ACTS'),(q_(8),q_(9.5),'EVERY EVENT','ONE OF A KIND'),(q_(9.5),q_(10.25),'FAMILY','AND FRIENDS'),(q_(12.5),q_(13.5),'conFUSION','SINCE 1999'),
 (q_(13.5),q_(14.1),'10.09.99',''),(q_(14.1),q_(14.7),'21.01.00',''),(q_(15.2),q_(15.95),'09.02.01',''),(q_(15.95),q_(17),'27.07.02',''),(-9,-8,'',''),
 (q_(19),q_(19.6),'DRUM & BASS',''),(q_(19.6),q_(20.1),'UNDERGROUND','HIP HOP'),(q_(20.1),q_(20.7),'RAGGACORE',''),(q_(20.7),q_(21.2),'JUNGLE',''),(q_(21.2),q_(21.7),'DANCEHALL',''),(q_(21.7),q_(22.25),'LIVE ACTS',''),
 (q_(22.25),q_(23.1),'LEGENDARY','AFTER PARTIES'),(q_(23.1),q_(24),'SHOUTS TO','NME CLICK, ULM')]
SL=[(0,'SPLENDID','W',.31,760),(.35,'BOOTLEK','W',.42,700),(.7,'GRIM REAPER','W',.52,860),(1.05,'MC MARVELOUS','R',.62,900)]
SH=[(l[0],*l[1],(l[2],l[3]),*l[4:]) for l in L]
# every cut lands on the nearest strong hit of the live sound
import wave
from beat import ons,fr
x=wave.open('otm/mix3.wav');x=np.frombuffer(x.readframes(x.getnframes()),np.int16).reshape(-1,2).mean(1)/32768;x=x[:len(x)//4*4].reshape(-1,4).mean(1);ON=ons(x,30,6000)
def snap(t):
    if t==0 or any(abs(t-c[0])<.02 for c in CH) or t==END:return t
    a,z=int((t-.32)*fr),int((t+.32)*fr);return (a+int(ON[a:z].argmax()))/fr
CT=[]
for s in SH:CT.append(snap([q for q in [c[0] for c in CH]+[END,s[0]] if abs(q-s[0])<.02][0]))
CT=[round(t*30)/30 for t in CT]
near=lambda t:min(CT,key=lambda c:abs(c-t)) if min(abs(c-t) for c in CT)<.34 else t
TX=[(near(a),near(z),*q) for a,z,*q in TX]
HIT=[i/fr for i in range(2,len(ON)-2) if ON[i]>4 and ON[i]==ON[max(0,i-20):i+21].max()]
KEEP=min(c for c in CT if c>=30)
def split_():
    S={}
    for i,t0 in enumerate(CT):
        t1=(CT+[TOT])[i+1]
        if t0<KEEP-.01 or i==len(CT)-1 or any(abs(t0-near(q))<.02 for q in(q_(24),)):S[i]=[];continue
        tg=.95 if t0<SW-.1 else .74;n=max(1,int(round((t1-t0)/tg)));o=[]
        for k in range(1,n):
            c=t0+(t1-t0)*k/n;h=[(abs(x-c),x) for x in HIT if abs(x-c)<.24];x=min(h)[1] if h else c;x=round(x*30)/30
            if x-(o[-1] if o else t0)>.40 and t1-x>.40:o.append(x)
        S[i]=o
    return S
SUB=split_()
_seg={}
# every shot starts where its own scratches fall best on the scratches and hits of the recording
def match():
    if os.path.exists('otm/match3.json'):return json.load(open('otm/match3.json'))
    from beat import rd
    E={k:np.convolve(ons(rd(k),200,6000),np.hanning(15),'same') for k in 'gob'};N=np.convolve(ons(x,200,6000),np.hanning(15),'same');R=[]
    for i,s in enumerate(SH):
        t0=CT[i];L=min((CT+[TOT])[i+1]-t0,2.7)
        if len(s)>4:k,a=s[4];w_=.8
        else:c_=[c for c in CH if c[0]-.02<=t0][-1];k=c_[2];a=c_[3]+(t0-c_[0])*SPD[k];w_=.6
        if k in 'stp' or k=='g' and (a<22 or 53<a<56) or i==len(SH)-1:R.append(a);continue
        t=np.arange(0,L,1/fr);n=np.interp(t0+t,np.arange(len(N))/fr,N);best=max((np.corrcoef(n,np.interp(a+d+t*SPD[k],np.arange(len(E[k]))/fr,E[k]))[0,1]-.03*abs(d),a+d) for d in np.arange(-w_,w_,.01));print(i,k,round(a,2),'->',round(best[1],2),'corr %.2f'%best[0]);R.append(float(best[1]))
    json.dump(R,open('otm/match3.json','w'));return R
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
_P={}
# full bleed: every still fills its area and drifts slowly across. FX = where the important part sits (0 left .. 1 right)
FX={'DSC00651':.27,'DSC01648':.42,'DSC01647':.36,'nme01':.24,'confusionV-Kopie':.36,'DSC01613':.62,'otm03':.40}
def rd_(p):return cv2.imread(PB+p) if p.endswith('.jpg') else load(PB+p)
def cover(a,w2,h2,m_=1.0,p=''):
    h,w_=a.shape[:2];z=max(w2/w_,h2/h)*m_;up=z>1.6
    a=cv2.resize(a,(int(round(w_*z)),int(round(h*z))),interpolation=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA);a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),4 if up else 1.6),-.5,0)
    return cv2.convertScaleAbs(a,alpha=1.3) if any(q in p for q in('plakat','OTMNME','02a')) else a
def win(a,w2,h2,fx,fy,u,sg,rng=.16):
    h,w_=a.shape[:2];ex,ey=w_-w2,h-h2;x=min(max(w_*fx-w2/2+sg*(u-.5)*rng*w_,0),ex);y=min(max(h*fy-h2/2,0),ey)
    return cv2.warpAffine(a,np.float32([[1,0,-x],[0,1,-y]]),(w2,h2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def keep(k,fn):
    if k not in _P:
        _P[k]=fn()
        while len(_P)>4:del _P[next(iter(_P))]
    return _P[k]
def fx_(q,d_=.5):
    v=FX.get(q,d_);return v if isinstance(v,tuple) else (v,.5)
def pair(p,u):
    A_=keep(p,lambda:[cover(rd_(PE+q+'.webp'),W,960,1.02) for q in p.split('+')]);im=np.empty((H,W,3),np.uint8)
    for n,q in enumerate(p.split('+')):x,y=fx_(q);im[960*n:960*n+960]=win(A_[n],W,960,x,y,u,1-2*n,.10)
    im[956:964]=8;return im
def opener():return pair('03-01-2003-1-042+confusion8-03',.5)
def grid():
    im=np.empty((H,W,3),np.uint8)
    for n,q in enumerate(('flyerC-01a','confusionV-Kopie','confusion3-flyer','confusion7','flyerC-02a','flyerC-04a')):
        x,y=fx_(q);im[640*(n//2):640*(n//2)+640,540*(n%2):540*(n%2)+540]=win(cover(rd_(FL+q+'.webp'),540,640,1.,q),540,640,x,y,.5,1)
    return im
def whole(p,u):
    if p=='OPEN':return opener()
    if p=='GRID':return keep(p,grid).copy()
    if '+' in p:return pair(p,u)
    q=p.split('/')[-1].rsplit('.',1)[0];x,y=fx_(q);fl=FL in p
    return win(keep(p,lambda:cover(rd_(p),W,H,1.03,p)),W,H,x,y,u,1 if fl or len(p)%2 else -1,.30 if fl else .13)
def punch(im,i,T):
    c=SUB.get(i,[]);n=sum(T>=x-1e-4 for x in c)
    if not n:return im
    p=SH[i][4][1] if SH[i][4][0]=='p' else '';t0=c[n-1];t1=(c+[(CT+[TOT])[i+1]])[n];u=(T-t0)/max(.3,t1-t0)
    if p=='GRID':V=[(.25,.17,1.9),(.75,.5,1.9),(.25,.83,1.9),(.75,.17,1.9)]
    elif '+' in p:V=[(.5,.25,1.88),(.5,.75,1.88),(.5,.5,1.12)]
    elif FL in p:V=[(.45,.28,1.6),(.55,.66,1.6),(.5,.45,1.2)]
    elif p:V=[(.5,.36,1.5),(.44,.56,1.22),(.58,.32,1.75)]
    else:V=[(.42,.62,1.42),(.58,.40,1.7),(.5,.5,1.18)]
    if any(q in p for q in('DSC00651','DSC00820','DSC00475')):V=[(.5,.68,1.45),(.5,.62,1.2)]
    x,y,z=V[(n-1)%len(V)];z*=1+.06*u;w2,h2=W/z,H/z;X=min(max(x*W-w2/2,0),W-w2);Y_=min(max(y*H-h2/2,0),H-h2)
    return cv2.warpAffine(im,np.float32([[z,0,-X*z],[0,z,-Y_*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def crop(a,k,cr,hh,z):
    h,W_=a.shape[:2];cx,cy,wd=cr;wd*=z;x0,x1,y0,y1=(.025*W_,.975*W_,.012*h,.962*h) if k=='g' else (.012*W_,.988*W_,.012*h,.988*h)
    pw=wd*W_;ph=pw*hh/W;s=min(1,(x1-x0)/pw,(y1-y0)/ph);pw*=s;ph*=s;X=min(max(cx*W_,x0+pw/2),x1-pw/2);Y=min(max(cy*h,y0+ph/2),y1-ph/2);s=W/pw
    return cv2.warpAffine(a,np.float32([[s,0,W/2-X*s],[0,s,hh/2-Y*s]]),(W,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def pic(i,T,f):
    s=SH[i];t0=CT[i];t1=(CT+[TOT])[i+1]
    if len(s)>4 and s[4][0]=='p':
        im=punch(whole(s[4][1],(T-t0)/max(.4,t1-t0)),i,T)
        if s[3]!='C':g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);im=tone(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),INK,DR if s[3]=='R' else BONE,1.35,-14);return im
        return m.dirty(im,f)
    k=s[4][0] if len(s)>4 else [c for c in CH if c[0]-.02<=t0][-1][2];v,lo,hi=seg(k,MT[i],t1-t0);n=(T-t0)*SPD[k]
    n=min(len(v)-1,max(0,int(round(n*30))));a=v[n]
    if k=='t':a=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.LUT(a,(np.clip((np.arange(256)-lo[n]*1.02)/max(20,hi[n]-lo[n]),0,1)**.8*235).astype(np.uint8))
    elif k!='g':a=cv2.LUT(a,np.clip((np.arange(256)-lo[n]*.8)/max(40,hi[n]-lo[n]*.8),0,1)[:].__pow__(.82 if k=='o' else .56 if k=='b' else .7).__mul__(238).astype(np.uint8))
    elif c.H and s[3]=='C':a=cv2.convertScaleAbs(a,alpha=1.12)
    z=1.03-.07*min(1,(T-t0)/max(.5,t1-t0))
    if s[1]==F_:im=crop(a,k,s[2][0],H,z)
    else:im=np.vstack([crop(a,k,s[2][0],956,z),np.full((8,W,3),10,np.uint8),crop(a,k,s[2][1],956,2-z)])
    im=punch(im,i,T)
    if s[3]=='C':
        im=m.dirty(cv2.convertScaleAbs(im,alpha=.86),f)
    else:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);l,h9=np.percentile(g[::8,::8],[8,97]) if k not in 'st' else (0,235);g=cv2.LUT(g,(np.clip((np.arange(256)-l)/max(30,h9-l),0,1)**.85*255).astype(np.uint8));im=tone(cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),INK,DR if s[3]=='R' else BONE,1.5,-34 if s[3]=='B' else -22)
    if s[1]==S_:im[956:964]=10
    if s[-1]=='h':im=cv2.convertScaleAbs(im,alpha=.52)
    return im
def W_(im,k,t,j,col,wd,cy):return ink(im,typ(k,[t],w=wd,cy=cy)[j%3],col)
import cutbase as _cb
_ft=_cb.font('anton',200)
def rat(t):
    b=_ft.getbbox(t);return (b[2]-b[0])/200
WD=975
# moving type: slams in from both sides, jumps, tilts and changes colour and shape on the hits
ALLC=sorted(CT+[x for v in SUB.values() for x in v])
def grid_(a,z):
    E=[a]+[c for c in ALLC if a+.35<c<z-.35];o=[]
    for p,q in zip(E,E[1:]+[z]):
        o.append(p);n=int(round((q-p)/.85))
        for k in range(1,n):
            c=p+(q-p)*k/n;h=[(abs(x-c),x) for x in HIT if abs(x-c)<.25];x=min(h)[1] if h else c
            if x-o[-1]>.4 and q-x>.35:o.append(x)
    return o
_G={}
def state(a,z,T):
    if (a,z) not in _G:_G[(a,z)]=grid_(a,z)
    E=_G[(a,z)];e=max(i for i,t in enumerate(E) if t<=T+1e-4);return e,T-E[e]
def hb(T):return min([T-h for h in HIT if h<=T+.01] or [9])
def lay(im,parts,shade=.74):      # parts: (mask,colour,scale,angle,cx,cy,dx,dy) - cx,cy = pivot
    L=[]
    for A,c_,z,an,cx,cy,dx,dy in parts:
        if z!=1 or an or dx or dy:
            M=cv2.getRotationMatrix2D((cx,cy),an,z);M[0,2]+=dx;M[1,2]+=dy;A=cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_LINEAR)
        L.append((A,c_))
    if shade:
        q=cv2.resize(L[0][0],(135,240),interpolation=cv2.INTER_AREA)
        for A,_ in L[1:]:q=cv2.max(q,cv2.resize(A,(135,240),interpolation=cv2.INTER_AREA))
        q=cv2.GaussianBlur(cv2.dilate(q,np.ones((9,9),np.uint8)),(0,0),7);q=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR);q=255-cv2.convertScaleAbs(q,alpha=shade);im=cv2.multiply(im,cv2.merge([q]*3),scale=1/255)
    for A,c_ in L:
        y=np.where(A.any(1))[0]
        if len(y)==0:continue
        k=slice(y[0],y[-1]+1);a3=cv2.merge([A[k]]*3);im[k]=cv2.add(cv2.multiply(im[k],255-a3,scale=1/255),cv2.multiply(np.full_like(im[k],c_),a3,scale=1/255))
    return im
def geo(ls,mz,wd=WD):
    z=[min(mz,wd/rat(t)) for t in ls];h=[.985*q for q in z];return z,h
def place(pos,tot):return {'lo':1630-tot,'hi':250,'mid':.48*H-tot/2}[pos]
def mask(k,t,w_,cy,f):
    for q in [q for q in list(_cb._tc) if isinstance(q,str) and q.startswith('c_')][:-9]:del _cb._tc[q]
    return typ('%s_%s_%d_%d'%(k,t,w_,cy),[t],w=int(w_),cy=cy/H)[(f//3)%3]
def cap(im,n,x,y,f,a,z):
    T=f/30;e=0;dt=T-a;show=2.3 if y=='OTM3' else 1.9      # one entrance, short hold, gone
    if z-a<show+.45:show=9
    out=max(0,dt-show)
    if out>.2:return im
    ls=['OFFBEAT','TURNTABLE','MECHANICS'] if y=='OTM3' else [x]+([y] if y else [])
    mode=n%3 if y!='OTM3' else 0;sg=1 if (n+e)%2 else -1
    pos='lo'
    kick=1+.32*math.exp(-dt*17)+.040*math.exp(-hb(T)*13)+.012*min(dt,2);sl=560*math.exp(-dt*19)+(1300*(out/.2)**2 if out else 0)
    if mode==1:                                  # torn labels
        st=[int(min(235,900/rat(t))*.93) for t in ls];hh=[q*1.18+34 for q in st];tot=sum(hh);y0=place(pos,tot);j=.0
        for i,t in enumerate(ls):
            w_=rat(t)*st[i]+48;x0=(W-w_)/2+(26 if i%2 else -26)*sg+(sl if (i+e)%2 else -sl)+7*math.sin(T*9+i);bg=(RED,WHITE)[(i+e+n)%2]
            sticker(im,t,int(x0)-30,int(y0+hh[i]/2+6*math.exp(-hb(T)*12)),(-3,2)[i%2]*sg,st[i],bg,WHITE if bg is RED else INK);y0+=hh[i]
        return im
    wd=WD if mode==0 else 925;zz,hh=geo(ls,330,wd);tot=sum(hh);y0=place(pos,tot);an=0 if mode==0 else 4.0*sg;cx,cy=W/2,y0+tot/2;P=[]
    if mode==0:cols=[WHITE]*(len(ls)-1)+[RED] if len(ls)>1 else [WHITE]
    else:cols=[RED]+[WHITE]*(len(ls)-1) if len(ls)>1 else [RED if e%2 else WHITE]
    for i,t in enumerate(ls):
        P.append((mask('c',t,rat(t)*zz[i],y0+hh[i]/2,f),cols[i],kick,an,cx,cy,(sl if (i+e)%2 else -sl),0));y0+=hh[i]
    im=lay(im,P)
    if y=='OTM3':sticker(im,x,40+int(8*math.sin(T*8)),int(place(pos,tot))-74 if pos=='lo' else int(place(pos,tot)+tot+90),-3 if e%2 else 3,96)
    return im
def names(im,k,ls,T,f,a,z,step,mz,cy):           # list that builds up line by line, the red one jumps on the hits
    zz,hh=geo(ls,mz);y0=cy-sum(hh)/2;P=[]
    for i,t in enumerate(ls):
        dt=T-a-step*i
        if dt>=-1e-3:
            red=i==len(ls)-1
            P.append((mask(k,t,rat(t)*zz[i],y0+hh[i]/2,f),RED if red else WHITE,1+.5*math.exp(-max(0,dt)*16)+.025*math.exp(-hb(T)*13),0,W/2,y0+hh[i]/2,(1 if i%2 else -1)*420*math.exp(-max(0,dt)*18),0))
        y0+=hh[i]
    return lay(im,P,0) if P else im
def base(b,f):
    im,q=base0(b,f);T=f/30
    if T<CT[1]:im[700:1240]=(im[700:1240]*np.interp(np.arange(540),[0,190,350,540],[1,.22,.22,1]).astype(np.float32)[:,None,None]).astype(np.uint8)
    if snap(q_(24))<=T<END:im=np.clip(im*.34,0,255).astype(np.uint8)
    return im,q
O0,O1=near(M_(6.25)),near(M_(7.25))
def TXT(im,f):
    T=f/30
    if O0<=T<O1:
        im=np.clip(im*.34,0,255).astype(np.uint8)
        im=names(im,'ol',['SMOKE','WHY?','XNDL'],T,f,O0,O1,.36,430,.47*H)
        return im
    if T<CT[1]:
        W_(im,'op','conFUSION',f//3,WHITE,1000,.515);return sticker(im,'A TRIBUTE TO',50,815,-3,78)
    for n,(a,z,x,y) in enumerate(TX):
        if a<=T<z and T<END:im=cap(im,n,x,y,f,a,z)
    if snap(q_(24))<=T<END:
        im=names(im,'sl',[q[1] for q in SL],T,f,snap(q_(24)),END,.36,330,.47*H)
    if T>=END:
        P=[]
        for q,(t,y) in enumerate((('OFFBEAT',.30),('TURNTABLE',.435),('MECHANICS.',.555))):
            dt=T-END-.22*q
            if dt>=0:P.append((mask('v',t,1000,y*H,f),[WHITE,WHITE,RED][q],1+.6*math.exp(-dt*15)+.03*math.exp(-hb(T)*13),0,W/2,y*H,(1 if q%2 else -1)*500*math.exp(-dt*18),0))
        if P:im=lay(im,P,0)
        if T>=END+1.0:W_(im,'v8','SMOKE, WHY?, XNDL',f//3,WHITE,1000,.672);sticker(im,'conFUSION 1999-2007',120,1430,-2,84);W_(im,'v9','SUBVRSV.DE',f//3,WHITE,400,.815)
    return im
def base0(b,f):
    T=f/30;j=f//3;i=max(q for q in range(len(CT)) if CT[q]<=T+1e-4);im=pic(i,T,f);inv=SH[i][3]=='R'
    q=SH[i][5] if len(SH[i])>5 else ''
    if q and q in '12':return W_(dark(im,1330,.08),'u'+q,'O.T.M.' if q=='1' else 'LIVE.',j,WHITE,900 if q=='1' else 620,.80),0
    if q=='a':return sticker(im,'AUGSBURG 2006',70,1570,-3,140,WHITE if inv else RED,INK if inv else WHITE),0
    if q=='h':return sticker(im,'SIHL CITY',70,1570,-3,170,WHITE if inv else RED,INK if inv else WHITE),0
    if q=='f':return sticker(im,'FEAT. THE FAMOUS MANFREDO',50,1590,-2,82,WHITE if inv else RED,INK if inv else WHITE),0
    if q=='v':return sticker(im,'SUBVERSION VOL. 2',60,1590,3,130,WHITE if inv else RED,INK if inv else WHITE),0
    if q=='n':return sticker(im,'100 % LIVE SOUND',60,1590,-3,118),0
    if q=='x':return sticker(im,'X-LARGE FESTIVAL',60,1610,-3,124),0
    if q=='l':return sticker(im,'LIVE',70,1610,-4,240),0
    if q=='d':
        im=dark(im,1420,.10);W_(im,'bf','DJ BLOODFIRE',j,WHITE,960,.80)
        if T>=CT[i]+.6:W_(im,'bx','+ XNDL',j,RED,480,.90)
        return im,0
    if q=='z':return sticker(im,'Z\u00dcRICH 2003',70,1570,3,140,WHITE if inv else RED,INK if inv else WHITE),0
    if i==len(SH)-1:
        im=np.clip(im*.40,0,255).astype(np.uint8)
    return im,0
_CB=sorted((t-.2)/B for t in CT+[x for v in SUB.values() for x in v]);w.base=base;w.cuts=lambda:_CB;w.DROP=tuple((v-.2)/B for v in(CT[1],near(M_(5.25)),near(M_(19)),K,near(SW),q_(5.5),q_(8),near(q_(12.5)),near(q_(22.25)),END))
# picture kick follows the hits of the sound, not a fixed grid
import inspect
src=inspect.getsource(w.frame).replace('beat=(b%1)*B','beat=min([f/30-h for h in HIT if h<=f/30+.01] or [9])').replace("if t>58.05:im=(im*max(0,1-(t-58.05)/.6)).astype(np.uint8)","if f>4180:im=(im*max(0,1-(f-4180)/22)).astype(np.uint8)")
assert src.count('    d,l=PLT')==1;src=src.replace('    d,l=PLT','    im=TXT(im,f)\n    d,l=PLT');assert src.count('dt=(b-last)*B')==1;src=src.replace('dt=(b-last)*B','dt=(b-last)*B+(9 if f<60 else 0)');w.TXT=TXT;w.HIT=HIT;exec(compile(src,'fr','exec'),w.__dict__)
if __name__=='__main__':
    if A[1]=='s':
        os.makedirs('so3',exist_ok=True)
        for x in A[2:]:cv2.imwrite('so3/%05.2f.jpg'%float(x),w.frame(int(round(float(x)*30))),[1,88])
    elif A[1]=='cuts':print(CT)
    else:
        a,z,o=int(A[2]),int(A[3]),A[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(cv2.cvtColor(w.frame(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
