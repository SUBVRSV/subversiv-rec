# STOICH reel v3: first look (dirty, fast) + rap version, both faces, footage as photocopy
import numpy as np,cv2,sys,os,math,subprocess
from cutbase import noise
import cutbase as c
from cutbase import W,H,B,BONE,INK,RED,WHITE,ink,typ,stack,bgp,rough,card,sticker,tone,page,P,load
old=c.scene;c.VC.f=c.VC.f[:1];F='/home/claude/stoichreel/foot/';_v={};DR=(20,20,170)
def foot(n,t,hi=BONE,mir=1,k=1.7,b=10):
    if n not in _v:
        q=cv2.VideoCapture(F+n+'.mp4');L=[]
        while len(L)<44:
            ok,a=q.read()
            if not ok:break
            L.append(a)
        _v[n]=L[1:-1]
    L=_v[n];a=cv2.resize(L[int(max(0,t)*30)%len(L)],(W,H),interpolation=cv2.INTER_CUBIC)
    if mir:a[:,W//2:]=a[:,:W//2][:,::-1]
    return tone(a,INK,hi,k,b)
def studio(n,t,hi):
    k='$'+n
    if k not in _v:
        q=cv2.VideoCapture(F+'x_'+n+'.mp4');L=[]
        while True:
            ok,a=q.read()
            if not ok:break
            L.append(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY))
        z=np.stack(L[::6]);lo,h9=np.percentile(z,[8,90 if n[0]=='p' and len(n)==2 else 97.5]);x=np.clip((np.arange(256)-lo)/max(20,h9-lo),0,1)**.62*255;_v[k]=[cv2.LUT(a,x.astype(np.uint8)) for a in L]
    L=_v[k];a=cv2.resize(L[min(len(L)-1,int(max(0,t)*30))],(W,H),interpolation=cv2.INTER_CUBIC);return tone(cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),INK,hi,1.45,-6)
# records turn in steps, like a flip book
def spin(n,k):
    p='/tmp/sp_%s_%d.jpg'%(n,k)
    if not os.path.exists(p):
        a=load(P[n]);s=a.shape[1]/300
        for x,y,r,ry,d in dict(heads=[(107,88,25,25,1),(192,88,25,25,-1)],plate=[(146,114,44,24,1)])[n]:
            x*=s;y*=s;r*=s;ry*=s;y0,y1,x0,x1=int(y-ry),int(y+ry),int(x-r),int(x+r);yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=(xx-x)/r;v=(yy-y)/ry;A=k*math.pi/4*d
            z=cv2.remap(a,(x+(u*math.cos(A)+v*math.sin(A))*r).astype(np.float32),(y+(v*math.cos(A)-u*math.sin(A))*ry).astype(np.float32),cv2.INTER_LINEAR);f=np.clip((1-np.sqrt(u*u+v*v))*r/3,0,1)[...,None];a[y0:y1,x0:x1]=(z*f+a[y0:y1,x0:x1]*(1-f)).astype(np.uint8)
        q=p+'.%d.jpg'%os.getpid();cv2.imwrite(q,a,[1,95]);os.rename(q,p)
    return p
SEED=dict(heads=5,plate=1)
def pic(n,i,f):
    if n not in SEED:return card(P[n],i)
    # same random tilt for all steps: card seeds on i only
    return card(spin(n,(f//3)%8),SEED[n])
# full-screen crops with camera moves: (x,y,width of crop in image widths,angle) from -> to
MV=dict(skel=[(.30,.60,.30,-9),(.36,.58,.42,-3)],forest=[(.47,.22,.30,8),(.47,.36,.50,-2)],
 plate=[(.49,.38,.26,-14),(.52,.40,.50,-3),(.90,.42,.24,10),(.80,.44,.36,4)],sleeve=[(.36,.44,.24,9),(.46,.44,.34,3),(.62,.46,.26,-8),(.56,.42,.40,-2)],
 inner=[(.30,.30,.26,-10),(.44,.36,.36,-3),(.74,.70,.24,9),(.64,.62,.36,3)],cd=[(.42,.42,.22,-8),(.46,.44,.32,-2),(.52,.84,.34,5),(.52,.66,.50,0)],
 cd2=[(.74,.34,.20,10),(.70,.40,.34,2),(.36,.36,.30,-8),(.46,.44,.44,-2)],cd3=[(.34,.24,.22,-10),(.38,.36,.36,-2),(.72,.22,.22,9),(.66,.40,.38,2)],
 tape=[(.62,.56,.30,-12),(.54,.52,.48,-4),(.38,.40,.28,8),(.48,.48,.50,2)],tape2=[(.44,.30,.28,12),(.46,.42,.50,3),(.36,.60,.28,-8),(.44,.50,.54,-2)],album=[(.30,.44,.24,-7),(.66,.43,.26,5),(.51,.30,.30,3),(.51,.48,.54,0)])
_im={}
def full(n,b,b0,L,f):
    if n not in _im:
        a=load(P[n]);k=2200/a.shape[1];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC) if k>1 else a;a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),2.2),-.5,0);_im[n]=cv2.LUT(a,np.clip((np.arange(256)-120)*1.22+112,0,255).astype(np.uint8))
        while len(_im)>3:del _im[next(iter(_im))]
    a=_im[n];p=(b-b0)/L;m=MV[n];h=0
    if len(m)==4 and p>=.5:p-=.5;h=2
    q=min(1,p*(2 if len(m)==4 else 1));e=1-(1-q)**2.6;x,y,w,g=[u+(v-u)*e for u,v in zip(m[h],m[h+1])]
    H_,W_=a.shape[:2];w=min(w,.5625*H_/W_*.985);z=W/(w*W_);r=abs(math.sin(math.radians(g)));z*=1+r*1.75   # no empty corners
    cx,cy=x*W_,y*H_;hw=W/z/2*(1+r*1.8);hh=H/z/2*(1+r*.6);cx=min(max(cx,hw),W_-hw) if hw*2<W_ else W_/2;cy=min(max(cy,hh),H_-hh) if hh*2<H_ else H_/2
    M=cv2.getRotationMatrix2D((cx,cy),g,z);M[0,2]+=W/2-cx;M[1,2]+=H/2-cy
    im=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if n=='plate' and h==0:pass
    d=q*L*B/(2 if len(m)==4 else 1)   # whip in from alternating sides, sliced
    if d<.13:
        o=int((1-d/.13)**2*620);t0=0
        for i,hgt in enumerate((420,260,560,300,380)):
            im[t0:t0+hgt]=np.roll(im[t0:t0+hgt],o*(1 if (i+h//2)%2 else -1),1);t0+=hgt
    return im
A12='/home/claude/sv/src/Bilder/12_Instagram-Vinyl/';import glob
P['mon']='/home/claude/stoichreel/img/0033659695.jpg';P['vset']=glob.glob(A12+'00*')[0];P['tbox']=glob.glob(A12+'08*')[0]
# calm: one slow push per picture, no slicing
CALM=dict(cd3=(.50,.42,.41,.47,.40,.365),album=(.51,.50,.56,.44,.505,.40),plate=(.50,.44,.56,.52,.42,.42),vset=(.47,.50,.56,.50,.56,.46),mon=(.66,.50,.56,.70,.42,.46),tape2=(.46,.50,.56,.45,.44,.48),cd2=(.66,.44,.56,.70,.38,.42),tbox=(.50,.52,.56,.50,.56,.46),tape=(.52,.50,.56,.54,.52,.46))
def calm(n,b,b0,L):
    if n not in _im:
        a=load(P[n]);k=2200/a.shape[1];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC) if k>1 else a;a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),2.2),-.5,0);_im[n]=cv2.LUT(a,np.clip((np.arange(256)-120)*1.18+110,0,255).astype(np.uint8))
        while len(_im)>3:del _im[next(iter(_im))]
    a=_im[n]
    if n=='plate':   # the label really turns
        k=a.shape[1]/1440;x,y,r,ry,T=689.3*k,549.7*k,209.2*k,110.8*k,math.radians(-3.96);A=(b-b0)*B*3.49;ct,st=math.cos(T),math.sin(T)
        if 'lab' not in _s:   # label without the spindle, spindle kept apart
            m=np.zeros(a.shape[:2],np.uint8);cv2.line(m,(int(683*k),int(512*k)),(int(682*k),int(572*k)),255,int(36*k));z=a[int(380*k):int(720*k),int(440*k):int(940*k)];_s['lab']=a.copy();_s['lab'][int(380*k):int(720*k),int(440*k):int(940*k)]=cv2.inpaint(z,m[int(380*k):int(720*k),int(440*k):int(940*k)],5,cv2.INPAINT_TELEA);_s['pin']=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9),np.uint8)),(0,0),3)
        y0,y1,x0,x1=int(y-ry*1.12),int(y+ry*1.12),int(x-r*1.02),int(x+r*1.02);yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=((xx-x)*ct+(yy-y)*st)/r;v=(-(xx-x)*st+(yy-y)*ct)/ry;U=(u*math.cos(A)+v*math.sin(A))*r;V=(v*math.cos(A)-u*math.sin(A))*ry
        z=cv2.remap(_s['lab'],(x+U*ct-V*st).astype(np.float32),(y+U*st+V*ct).astype(np.float32),cv2.INTER_LINEAR);f=np.clip((1.004-np.sqrt(u*u+v*v))*r/4,0,1)*(1-_s['pin'][y0:y1,x0:x1]/255.);f=f[...,None];a=a.copy();a[y0:y1,x0:x1]=(z*f+a[y0:y1,x0:x1]*(1-f)).astype(np.uint8)
        # dust and scratches travel with the record, so the vinyl itself is seen running
        if 'dust' not in _s:
            r_=np.random.default_rng(8);D=np.zeros((1200,1200),np.uint8)
            for _ in range(70):
                R=int(r_.uniform(255,545));t0=r_.uniform(0,360);cv2.ellipse(D,(600,600),(R,R),0,t0,t0+r_.uniform(2,22),int(r_.integers(70,170)),1,cv2.LINE_AA)
            for _ in range(900):
                R=r_.uniform(245,565);t0=r_.uniform(0,6.28);cv2.circle(D,(int(600+R*math.cos(t0)),int(600+R*math.sin(t0))),int(r_.choice([1,1,1,2,3])),int(r_.integers(90,245)),-1,cv2.LINE_AA)
            for t0 in(.6,3.4):   # two soft pressing marks
                L_=np.zeros_like(D);cv2.ellipse(L_,(600,600),(400,400),math.degrees(t0),0,16,60,260,cv2.LINE_AA);D=cv2.max(D,cv2.GaussianBlur(L_,(0,0),24))
            _s['dust']=D
        R1=lambda q:np.array([[math.cos(q),-math.sin(q)],[math.sin(q),math.cos(q)]]);G=R1(T)@np.diag([466*1.44*k/600,268*1.44*k/600])@R1(A);cc=np.array([478*1.44*k,471*1.44*k])-G@np.array([600.,600.]);M=np.float32(np.column_stack([G,cc]));d=cv2.warpAffine(_s['dust'],M,(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA);a=cv2.add(a,cv2.merge([cv2.convertScaleAbs(d,alpha=v) for v in(.80,.86,.86)]))
    p=max(0,min(1,(b-b0)/L));x,y,w,x2,y2,w2=CALM[n];x,y,w=x+(x2-x)*p,y+(y2-y)*p,w+(w2-w)*p;H_,W_=a.shape[:2];w=min(w,.5625*H_/W_);z=W/(w*W_);hw=W/z/2;hh=H/z/2;cx=min(max(x*W_,hw),W_-hw);cy=min(max(y*H_,hh),H_-hh)
    return cv2.warpAffine(a,np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],np.float32),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_d={}
def dirty(im,f,k=1.):
    # fine worn print, same grain as the lettering: pin-hole wear, hairlines, small raster, faded ink. no blots, no eaten edges
    if not _d:
        x=np.arange(256)/255.;_d['lut']=np.clip((x**1.12*1.10-.035)*255,0,228).astype(np.uint8)
        th=math.radians(33);u=(c.xx*math.cos(th)+c.yy*math.sin(th))*math.pi/4.6;v=(-c.xx*math.sin(th)+c.yy*math.cos(th))*math.pi/4.6;_d['scr']=((np.cos(u)*np.cos(v)+1)*127).astype(np.uint8);L=[]
        for q in range(3):
            r=np.random.default_rng(300+q);fine=noise(1.5,800+q)*.75+noise(3,810+q)*.45;den=np.clip(noise(170,820+q)*.35,-.5,.7)
            dk=np.where(fine>1.62-den,185,0).astype(np.uint8);li=np.where(fine<-1.78+den*.9,165,0).astype(np.uint8)
            fld=np.clip(noise(210,840+q)*.5+noise(60,850+q)*.35+.25,0,1.6);sp=noise(1.3,860+q);li=np.maximum(li,np.where(sp>2.35-fld*.75,195,0).astype(np.uint8))   # settled dust in drifts
            for _ in range(70):   # fibres
                x0,y0=r.uniform(0,W),r.uniform(0,H);an=r.uniform(0,6.28);cu=r.normal(0,.16);p=[(x0,y0)]
                for i in range(int(r.integers(8,26))):an+=cu+r.normal(0,.10);x0+=4*math.cos(an);y0+=4*math.sin(an);p.append((x0,y0))
                cv2.polylines(li if r.random()<.75 else dk,[np.array(p,np.int32)],False,int(r.integers(120,215)),1,cv2.LINE_AA)
            for _ in range(52):   # hairlines
                x0=r.uniform(-60,W);y0=r.uniform(-200,H);l=int(r.uniform(120,1100));an=r.normal(math.pi/2,.10);wv=np.cumsum(r.normal(0,.35,l//30+2));p=[(int(x0+i*30*math.cos(an)+wv[i]),int(y0+i*30*math.sin(an))) for i in range(l//30+1)]
                cv2.polylines(li,[np.array(p,np.int32)],False,int(r.integers(50,140)),1,cv2.LINE_AA)
            for _ in range(420):cv2.circle(li if r.random()<.65 else dk,(int(r.integers(0,W)),int(r.integers(0,H))),int(r.integers(1,3)),int(r.integers(120,220)),-1,cv2.LINE_AA)
            for _ in range(10):cv2.ellipse(li,(int(r.integers(0,W)),int(r.integers(0,H))),(int(r.integers(8,30)),int(r.integers(4,16))),int(r.integers(0,360)),0,int(r.integers(60,200)),130,1,cv2.LINE_AA)
            L.append((cv2.merge([dk]*3),cv2.merge([li]*3)))
        _d['p']=L
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);y=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR);o=cv2.LUT(cv2.addWeighted(im,.60,y,.40,0),_d['lut'])
    h=np.clip((g.astype(np.int16)-_d['scr'].astype(np.int16)+30)*3+128,0,255).astype(np.uint8);h=cv2.addWeighted(h,.36,np.full_like(h,255),.64,0);o=cv2.multiply(o,cv2.merge([h]*3),scale=1.12/255);o=cv2.add(o,(15,18,20,0))
    d,l=_d['p'][(f//4)%3];o=cv2.addWeighted(o,1,d,-.8,0);o=cv2.addWeighted(o,1,cv2.multiply(l,(214/255.,226/255.,232/255.,0)),.72*k,0)
    if 'air' not in _d:
        r=np.random.default_rng(77);_d['air']=[(r.uniform(0,W),r.uniform(0,H),r.uniform(-26,26),r.uniform(-34,14),r.uniform(1.2,4.6),r.uniform(0,6.28)) for _ in range(150)]
    A=np.zeros((H//2,W//2),np.uint8);t=f/30.
    for x,y_,vx,vy,rd,ph in _d['air']:   # dust in the air, drifting
        X_=(x+vx*t+22*math.sin(t*.9+ph))%W;Y_=(y_+vy*t+14*math.sin(t*1.3+ph*2))%H;cv2.circle(A,(int(X_*8),int(Y_*8)),int(rd*8),int(120+95*math.sin(t*2+ph)),-1,cv2.LINE_AA,4)
    A=cv2.resize(cv2.GaussianBlur(A,(0,0),.9),(W,H));return cv2.addWeighted(o,1,cv2.merge([A]*3),.75,0)
_b={}
def band(im,s,b,b0,y=1330,ang=-7,bg=RED,fg=WHITE,h=190):   # tape across the whole screen, text runs through
    if len(s)>9:h=138
    k=(s,bg)
    if k not in _b:
        ft=c.font('anton',int(h*.74));u=s+'   ';w=int(ft.getlength(u));n=int(3400/w)+2;p=c.Image.new('L',(w*n,h),0);d=c.ImageDraw.Draw(p);bb=ft.getbbox('H')
        for i in range(n):d.text((i*w,(h-(bb[3]-bb[1]))/2-bb[1]),u,font=ft,fill=255)
        _b[k]=(rough(np.pad(np.array(p),((0,0),(0,0)))[:, :W*3] if 0 else np.array(p),0,0) if 0 else np.array(p),w)
    T,w=_b[k];g=(b-b0)*B;o=int((g*420)%w);S=T[:,o:o+1700];L=np.full((h,1700),255,np.uint8);r=np.random.default_rng(len(s));e=(cv2.GaussianBlur(r.standard_normal((2,1700)).astype(np.float32),(0,0),6)*22+6).clip(0,16).astype(int)
    for x in range(1700):L[:e[0,x],x]=0;L[h-e[1,x]:,x]=0
    inx=int((1-min(1,g/.12))**2*1500);M=cv2.getRotationMatrix2D((850,h/2),-ang,1);M[0,2]+=W/2-850+inx*(1 if ang<0 else -1);M[1,2]+=y-h/2
    A=cv2.warpAffine(L,M,(W,H));Q=cv2.warpAffine(S,M,(W,H));N=c.ROUGH[1]>1.9;A[N]=0;ink(im,A,bg);Q=np.minimum(Q,A);return ink(im,Q,fg)
_s={}
def face(who,hi,dx=0):
    k=(who,hi)
    if k not in _s:
        C=np.zeros((H,W,3),np.uint8);C[:]=238
        if who=='xn2':C[:]=cv2.imread('xn2full.png')
        elif who=='dc2':
            p=cv2.imread(who+'.png',-1);z=dict(dc2=(1500,-330,90),xn2=(1440,-290,310))[who];p=cv2.resize(p,(z[0],z[0]),interpolation=cv2.INTER_CUBIC);x=z[1];y=z[2]+0;h=min(H-y,z[0]);q=p[:h,-x:-x+W];al=q[...,3:].astype(np.float32)/255;C[y:y+h]=(q[...,:3]*al+C[y:y+h]*(1-al)).astype(np.uint8);C[y+h:]=20
        elif who=='dc':a=cv2.resize(cv2.imread('dc.jpg'),(1080,1080),interpolation=cv2.INTER_CUBIC);C[330:1410]=a;C[1410:]=a[-1:].mean((0,1)).astype(np.uint8)
        else:
            p=c.POR;s=1160/p.shape[0];p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);h,w=p.shape[:2];x=(W-w)//2;X0,X1=max(0,x),min(W,x+w);p=p[:,X0-x:X1-x];y=1410-h;q=p[...,3:].astype(np.float32)/255;C[y:1410,X0:X1]=(p[...,2::-1]*q+C[y:1410,X0:X1]*(1-q)).astype(np.uint8);C[1410:]=20
        _s[k]=tone(C,INK,hi,1.55,-10)
    return _s[k].copy()
def birds(t,hi=None,d=1080,cy=.45):
    a=c.VB.at(t);a=cv2.resize(a,(d,d),interpolation=cv2.INTER_AREA) if d!=1080 else a;im=np.zeros((H,W,3),np.uint8);x=(W-d)//2;y=int(H*cy-d/2);im[y:y+d,x:x+d]=np.clip((a.astype(np.int16)-6)*1.12,0,255).astype(np.uint8)
    return tone(im,INK,hi,1.9,48) if hi else cv2.max(im,bgp('blk',int(t*30)))
def tri(w,k,cc,j,f):   # three times the word, as in the opening
    h=c.line(w,1010,520).shape[0]+34;n=3 if 3*h<=H-200 else 1;d=tuple(int(v) for v in np.array(c.BGR_[k][0][5,5],np.float32)*.55+np.array(cc,np.float32)*.27);im=bgp(k,f)
    ink(im,typ('t'+w,[w]*n,w=1010,gap=34)[j%3],d);return ink(im,typ('T'+w,[w]*n,w=1010,gap=34,only=[(n-1)//2])[j%3],cc)
LG=None
def logo(im,w,y):
    global LG
    if LG is None:
        L=cv2.resize(cv2.imread('stlogo.png',0)[40:716,64:1998],(w,int(w*676/1934)),interpolation=cv2.INTER_AREA);Z=np.zeros((H,W),np.uint8);x=(W-w)//2;Z[y:y+L.shape[0],x:x+w]=L;O=cv2.dilate(Z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)));LG=(Z,O)
    ink(im,LG[1],INK);return ink(im,LG[0],WHITE)
_g=[]
def goat(v,f):   # the SUBVRSV goat, whole figure, four colourings
    if not _g:
        q=cv2.imread('goat.png');h,w=q.shape[:2];x=(W-w)//2;y=400;M=[]
        for ch in(0,1,2):
            Z=np.zeros((H,W),np.uint8);Z[y:y+h,x:x+w]=q[...,ch]
            if ch==0:   # body runs on to the lower edge
                xs=np.where(Z[y+h-60]>127)[0];Z[y+h-40:,xs.min():xs.max()]=255
            M.append(Z)
        _g.append([rough(M[0],i,.10) for i in range(3)]);_g.append(M[1])
        k=np.zeros((H,W),np.uint8);k[14:,:-34]=_g[0][0][:-14,34:];_g.append(k);_g.append(M[2])
    D=_g[0][(f//3)%3]
    if v==0:im=ink(bgp('bone',f),_g[2],RED);ink(im,_g[3],BONE);ink(im,D,INK);return ink(im,_g[1],RED)
    if v==1:im=ink(bgp('red',f),_g[3],WHITE);return ink(im,D,INK)
    return ink(bgp('blk',f),D,BONE if v==2 else RED)
def seq(L,b):return L[[z for z in range(len(L)) if L[z][0]<=b+1e-6][-1]]
def S(b0,step,names):return [(b0+i*step,n) for i,n in enumerate(names)]
A1=[(4,'$barm'),(5,'$bscra'),(6,'@r'),(7,'@c')]
A0=[(3,'$bp1'),(3.5,'$bp2')]
A2=[(12,'$bp3'),(12.5,'$rhead2'),(13,'!0'),(14,'!1'),(15,'!2'),(15.5,'!3')]
A3=S(46,.5,['skel','forest','!1','!3'])
PR=[(48,'plate','VINYL'),(49,'#','VINYL'),(50,'sleeve','VINYL'),(51,'inner','VINYL'),(52,'#','CD'),(53,'cd','CD'),(54,'cd2','CD'),(55,'cd3','CD'),(56,'#','TAPE'),(57,'tape','TAPE'),(58,'tape2','ONLY A FEW TAPES'),(59,'tape','ONLY A FEW TAPES')]
def shot(n,b,b0,f,i):
    if n[0]=='$':return studio(n[2:],(b-b0)*B+dict(p1=.33,p2=.62,p3=.42).get(n[2:],0),dict(r=DR,b=BONE)[n[1]])
    if n[0]=='!':return goat(int(n[1]),f)
    if n[0]=='@':return birds(b*B,dict(r=DR,b=BONE,c=None)[n[1]])
    return foot(n[1:],(b-b0)*B+.1,[BONE,DR][i%2],n!='~bull') if n[0]=='~' else full(n,b,b0,.5,f)
def run(L,b,f):
    i=[z for z in range(len(L)) if L[z][0]<=b+1e-6][-1];return shot(L[i][1],b,L[i][0],f,i//2)
def base(b,f):
    j=f//3;o=lambda x:old(x*B+1e-4,f)[0]
    if b<0:return o(max(.26,min(.99,.26+(b+1.4)*.52)))
    if b<3:return o(b+1)
    if b<4:return run(A0,b,f)
    if b<8:return sticker(run(A1,b,f),'NEW TRACKS',70,1560,-4,150)
    if b<12:return o(b-4)
    if b<16:return run(A2,b,f)
    if b<20:return o(b+4)
    if b<21:return stack('wa',['WE ARE','STOICH'],1+(b>=20.5),j,[BONE,WHITE],w=960,gap=36,im=bgp('red',f))
    if b<25:
        i=min(3,int(b-21));w=['dc','dc2','xn','xn2'][i];return sticker(face(w,[BONE,DR,BONE,BONE][i]),['XNDL','DRUNKEN CHILD'][w[0]=='d'],80,1560,[3,-3][w[0]=='d'],[190,140][w[0]=='d'],RED,WHITE)
    if b<28:
        a=face('dc2',BONE);x=face('xn',DR);im=np.empty_like(a);im[:960]=cv2.resize(a[300:1170],(1080,960));im[960:]=cv2.resize(x[290:1160],(1080,960));return sticker(im,'WE ARE STOICH',55,955,-3,165,INK,WHITE)
    if b<28:
        im=page('newsst',(b-26)*B+.9);return sticker(im,'SUBVRSV.DE',60,1500,3,110,WHITE,INK) if b>=27 else im
    if b<32:return o(min(19.99,16+(b-28)*1.6))
    if b<36:
        im=studio('scrc',(b-32)*B,BONE) if b<33 else shot('$bp2',b,33,f,0) if b<33.5 else shot('$bp1',b,33.5,f,0) if b<34 else studio('scrb',(b-34)*B,BONE)
        if 'gr' not in _s:_s['gr']=cv2.merge([np.clip((1190-c.yy)/330,.10,.92).astype(np.float32)]*3)
        im=np.clip(im*_s['gr'],0,255).astype(np.uint8);return stack('wd',['BE A','WEIRDO','AS FU*K!'],min(3,int(b-32)+1),j,[WHITE,WHITE,WHITE],w=560,cy=.685,gap=24,im=im)
    if b<42:return birds((b-35.4)*B*.9)
    if b<44:return stack('al',['THE ALBUM','IS OUT.'],int(b-42)+1,j,[BONE,RED],w=940,im=bgp('blk',f))
    if b<47:
        im=dirty(calm('album',b,43.6,3.6),f);return sticker(im,'REJECTION OF PLEASURE',60,1500,-3,100) if b>=45 else im
    if b<48:return goat(1 if b<47.5 else 3,f)
    if b<60:
        S5=[(48,4,'plate','VINYL',210),(52,2,'mon','CD',210),(54,2,'cd3','DIGIPACK',190),(56,2,'tape2','TAPE',210),(58,2,'tape','ONLY A FEW LEFT',130)]
        i=[z for z in range(5) if S5[z][0]<=b+1e-6][-1];b0,L,n,t,z=S5[i];return sticker(dirty(calm(n,b,b0,L),f),t,60,1500,[-3,3][i%2],z)
    if b<64:
        q=int(b-60);k,cc=[('red',WHITE),('blk',BONE),('bone',INK),('blk',BONE)][q]
        if q<3:return ink(bgp(k,f),typ('by%d'%q,[['BUY'],['THAT'],['SH*T']][q],w=1000)[j%3],cc)
        return stack('bc',['ON','BANDCAMP!'],2,j,[BONE,RED],w=960,im=bgp('blk',f))
    if b<67:return stack('pl',['STOICH ON','SPOTIFY.','APPLE MUSIC.','AMAZON MUSIC.','EVERYWHERE.'],[1,2,3,4,5,5][int((b-64)*2)],j,[INK,RED,INK,RED,INK],w=800,cy=.45,gap=30,im=bgp('bone',f))
    im=birds((b-67)*B+.6,None,940,.30);logo(im,800,985)
    for x,k,l,w,cy,cc in((67.5,'e1',['STOICH.BANDCAMP.COM'],980,.705,RED),(68.5,'e2',['VINYL. CD. TAPE. STREAMING.'],900,.775,WHITE)):
        if b>=x:ink(im,typ(k,l,w=w,cy=cy)[j%3],cc)
    if b>=69:ink(im,cred(),WHITE)
    return im
XF=[(36,1.9),(42,1.4),(44,.7)]   # rap fades into the singing: picture fades with it
def cred():
    if 'cr' not in _s:
        p=c.Image.new('L',(W,H));d=c.ImageDraw.Draw(p);ft=c.font('cousine',32)
        for y,q in((1590,'MUSIC: STOICH - OPERATION WEIRDO'),(1634,'FOOTAGE: 05H03 BY ERMINA'),(1678,'SUBVRSV.DE'),(1722,'@STOICH_PROJECT @XNDL @DRUNKENCHILD1212')):d.text(((W-d.textlength(q,font=ft))/2,y),q,font=ft,fill=255)
        _s['cr']=np.array(p)
    return _s['cr']
def scene(t,f):
    b=t/B
    for x,l in XF:
        if abs(b-x)<l/2:
            k=(b-x+l/2)/l;k=k*k*(3-2*k);return cv2.convertScaleAbs(base(b,f),alpha=max(0,abs(2*k-1))),1
    return base(b,f),1 if 36<=b<47 or 48<=b<60 else 0
c.scene=scene;c.DROP=(12,48)
c.CUT=sorted(set([-2,0,1,2,3]+[x for x,_ in A0+A1+A2]+[8,9,10,11,16,17,18,19]+[28+(1+i*.5)/1.6 for i in range(6)]+[20,20.5,21,22,23,24,25,28,29,30,31,33,33.5,34,35,43]+[45,47,47.5,48,52,54,56,58,60,61,62,63]+[64,64.5,65,65.5,66,67,67.5,68.5,69]))
N=int((74*B+1.1)*30)
if __name__=='__main__':
    if sys.argv[1]=='s':
        for x in sys.argv[2:]:cv2.imwrite('st/f%05.2f.jpg'%float(x),c.frame(int((float(x)*B+1.1)*30)),[1,88])
    else:
        a,z,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(c.frame(f)[...,::-1].tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
