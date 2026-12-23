# STOICH picture: both faces, original logo in the middle. everything drawn at S times 1080 so dots and edges stay sharp
import numpy as np,cv2,sys,math
from PIL import Image
S=3;W=1080*S;INK=np.array((10,10,10),np.float32);BONE=np.array((214,226,232),np.float32);RED=np.array((22,22,192),np.float32);DR=np.array((22,22,178),np.float32)
def noise(h,w,s,seed):
    r=np.random.default_rng(seed);k=max(1,s*S);a=cv2.resize(r.standard_normal((int(h/k)+4,int(w/k)+4)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);return a/a.std()
def place(g,a,H,size,x,y,rot=0,bg=238,pl=0,pr=0):   # g gray, a alpha, size = width at 1080
    C=np.full((H,W),bg,np.float32);k=size*S/(g.shape[1]-pl-pr);M=np.float32([[k,0,x*S],[0,k,y*S]])
    if rot:   # turn around the middle of the face
        fx,fy=(x+.55*size)*S,(y+.38*size)*S;R=np.vstack([cv2.getRotationMatrix2D((fx,fy),rot,1),[0,0,1]]);M=np.float32((R@np.vstack([M,[0,0,1]]))[:2])
    if pl:M=np.float32((np.vstack([M,[0,0,1]])@np.array([[1,0,-pl],[0,1,0],[0,0,1.]]))[:2])
    G=cv2.warpAffine(g.astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=cv2.warpAffine(a.astype(np.float32)/255,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return np.clip(G,0,255)*A+C*(1-A)
def tone(g,hi,seed,cell=8.,c=1.55,b=-10):
    h,w=g.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32);t=math.radians(33);p=math.pi/(cell*S);scr=(np.cos((x*math.cos(t)+y*math.sin(t))*p)*np.cos((-x*math.sin(t)+y*math.cos(t))*p)+1)*127
    g=cv2.GaussianBlur(g,(0,0),2*S);v=np.clip((g-128)*c+128+b,0,255)+noise(h,w,2,seed)*5+noise(h,w,120,seed+1)*7;m=np.clip((v-scr)*(3./S*2)+128,0,255)/255;return INK*(1-m[...,None])+hi*m[...,None]
def ink(im,A,c,seed,eat=.10):   # worn edge
    h,w=A.shape;a=cv2.GaussianBlur(A.astype(np.float32)/255,(0,0),1.2*S);n=noise(h,w,2,seed)*.55+noise(h,w,6,seed+1)*.45;q=np.clip((a-.5-n*eat*.5)*5+.5,0,1)[...,None];return im*(1-q)+np.array(c,np.float32)*q
def label(im,lines,cx,cy,ang,h,bg,fg,seed):   # torn paper strips as in the reel
    from PIL import ImageFont,ImageDraw
    H=im.shape[0];f=ImageFont.truetype('anton.ttf',int(h*S*.98));A=np.zeros((H,W),np.uint8);T=np.zeros((H,W),np.uint8);r=np.random.default_rng(seed);bb=f.getbbox('H');th=bb[3]-bb[1];px,py=int(.30*h*S),int(.20*h*S);st=th+2*py;y=cy*S-len(lines)*st/2
    for i,t in enumerate(lines):
        b=f.getbbox(t);w=b[2]-b[0]+2*px;x=cx*S-w/2+(i-(len(lines)-1)/2)*.45*h*S
        n=60;tp=[(x+w*q/n,y+r.normal(0,1.3)*S) for q in range(n+1)];bo=[(x+w*q/n,y+st+r.normal(0,1.3)*S) for q in range(n,-1,-1)];rt=[(x+w+r.uniform(-7,3)*S,y+st*q/9) for q in range(1,9)];lf=[(x+r.uniform(-3,7)*S,y+st*q/9) for q in range(8,0,-1)]
        cv2.fillPoly(A,[np.array(tp+rt+bo+lf,np.int32)],255,cv2.LINE_AA);q=Image.fromarray(T);ImageDraw.Draw(q).text((x+px-b[0],y+py-bb[1]),t,font=f,fill=255);T=np.array(q);y+=st*.97
    M=cv2.getRotationMatrix2D((cx*S,cy*S),ang,1);A,T=[cv2.warpAffine(z,M,(W,H),flags=cv2.INTER_CUBIC) for z in(A,T)]
    sh=cv2.GaussianBlur(np.roll(A,(4*S,3*S),(0,1)),(0,0),5*S).astype(np.float32)/255;im=im*(1-.45*sh[...,None]);im=ink(im,A,bg,seed+50,.06);return ink(im,T,fg,seed+60,.16)
def make(Hh,name,seam,top,bot,lw=960,ang=0,off=0,tear=1,la=None,arm=1,dy=0,names=()):
    la=ang if la is None else la
    H=Hh*S;d=cv2.imread('dc2.png',-1);T=place(d[...,0],d[...,3],H,*top);p=np.array(Image.open('/home/claude/sv/xndl/img/xndl-portrait6.webp').convert('RGBA'));g=cv2.cvtColor(p[...,:3],cv2.COLOR_RGB2GRAY)
    if arm<1:   # left upper arm falls into shadow, the tattoo is too small for the dots
        m=np.zeros(g.shape,np.uint8);cv2.fillPoly(m,[np.array([(0,928),(0,690),(330,690),(385,672),(400,700),(330,760),(330,928)],np.int32)],255);m=cv2.GaussianBlur(m,(0,0),9).astype(np.float32)/255
        soft=cv2.GaussianBlur(g,(0,0),16).astype(np.float32);g=np.clip(g*(1-m)+(soft*arm)*m,0,255).astype(np.uint8)
    # the photo ends at the elbow side: carry the shoulder line on below its lower edge
    PL,PB=420,420;h0,w0=g.shape;PR=500;g2=np.zeros((h0+PB,w0+PL+PR),np.uint8);a2=np.zeros_like(g2);g2[:h0,PL:PL+w0]=g;a2[:h0,PL:PL+w0]=p[...,3]
    a2[h0-2:]=a2[h0-3];g2[h0-2:]=g2[h0-3]//2
    yq=np.arange(700,h0-12,4);xq=np.array([np.where(p[v,:,3]>128)[0].min() for v in yq]);sel=yq>840;m_=np.polyfit(yq[sel],xq[sel],1)
    for v in range(h0-14,h0+PB):
        d_=v-(h0-14);e_=int(PL+np.polyval(m_,h0-14)+m_[0]*(d_-d_*d_/1500.));a2[v,max(0,e_):PL+300]=255;a2[v,:max(0,e_)]=0;g2[v,max(0,e_):PL+60]=np.minimum(g2[v,max(0,e_):PL+60],30)if v<h0 else 10
    xr=[np.where(p[v,:,3]>128)[0].max() if (p[v,:,3]>128).any() else 0 for v in range(h0)];v0=max(range(600,720),key=lambda v:xr[v])
    for v in range(v0-16,h0+PB):   # right shoulder: same, the photo ends there as well
        e_=int(PL+xr[v0-16]+(v-v0+16)*1.75);b_=PL+xr[min(v,h0-1)]-10;e_=min(e_,g2.shape[1]);a2[v,PL+500:e_]=255
        if e_>b_:g2[v,b_:e_]=14
    a2=cv2.GaussianBlur(a2,(0,0),1.2);X=place(g2,a2,H,*bot,pl=PL,pr=PR)
    s=seam*S;Y,Xx=np.mgrid[0:H,0:W].astype(np.float32);ta=math.tan(math.radians(ang));r=np.random.default_rng(12)
    j=lambda sg,am,sd:(lambda q:q/q.std()*am*S)(cv2.GaussianBlur(np.random.default_rng(sd).standard_normal((1,W)).astype(np.float32),(0,0),sg*S)[0])
    ed=(j(60,5,3)+j(9,2.6,4)+j(1.6,1.1,5))*tear;ed2=ed+(np.abs(j(14,3.2,6))+np.abs(j(2.5,1.4,7))+1.5*S)*tear   # torn edge with a thin strip of bare paper
    D=Y-(s-(Xx-W/2)*ta);up=np.clip((ed[None]-D)/S*1.5+.5,0,1)[...,None];pa=np.clip((ed2[None]-D)/S*1.5+.5,0,1)[...,None]
    lo=tone(T,DR,9,6.6,1.6,-8);sh=np.clip(1-(D-ed2[None])/(13*S),0,1);lo=lo*(1-.45*np.where(D>ed2[None],sh,0))[...,None]
    im=lo*(1-pa)+np.array((226,234,238),np.float32)*pa;im=tone(X,BONE,1,6.6,1.6,-16)*up+im*(1-up)
    L=cv2.imread('stlogo.png',0)[40:716,64:1998];k=lw*S/L.shape[1];L=cv2.resize(L,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);L=cv2.GaussianBlur(L,(0,0),1.6*S/2);L=np.clip((L.astype(np.float32)-128)*4+128,0,255).astype(np.uint8);lh,lwp=L.shape
    Z=np.zeros((H,W),np.uint8);x=(W-lwp)//2;y=s-int(lh*.56)+dy*S;Z[y:y+lh,x:x+lwp]=L;Z=cv2.warpAffine(Z,cv2.getRotationMatrix2D((W/2,s),la,1),(W,H),flags=cv2.INTER_CUBIC)
    if off:Z=np.roll(Z,off*S,1)
    r=int(17*S*lw/880);O=cv2.dilate(Z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));im=ink(im,O,INK,31,.12);im=ink(im,Z,(255,255,255),41,.05)
    for a_ in names:im=label(im,*a_)
    # paper wear, hairlines, grain, soft vignette
    n=noise(H,W,1.6,60)*.7+noise(H,W,4,61)*.5+noise(H,W,130,62)*.45;im=np.where((n>2.25)[...,None],im*.35,im);im=np.where((n<-2.45)[...,None],im*.4+BONE*.6,im)
    li=np.zeros((H,W),np.uint8);r=np.random.default_rng(5)
    for _ in range(16):
        x0=r.uniform(0,W);y0=r.uniform(-.2*H,H);l=r.uniform(.1,.6)*H;wv=np.cumsum(r.normal(0,.5*S,40));q=[(int(x0+wv[i]),int(y0+l*i/39)) for i in range(40)];cv2.polylines(li,[np.array(q,np.int32)],False,int(r.integers(40,120)),max(1,S//2),cv2.LINE_AA)
    im=im+li[...,None]*.5;im+=(noise(H,W,.8,70)*8)[...,None]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=1-.34*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2)-.35,0,1);im=np.clip(im*v[...,None],0,255).astype(np.uint8)
    Image.fromarray(im[...,::-1]).save('out/%s.jpg'%name,quality=94,subsampling=0,dpi=(300,300));Image.fromarray(cv2.resize(im,(1080,Hh),interpolation=cv2.INTER_AREA)[...,::-1]).save('out/%s klein.jpg'%name,quality=93,subsampling=0)
NM=[(['XNDL'],900,425,9,60,RED,(255,255,255),1),(['DRUNKEN','CHILD'],180,1130,9,48,BONE,INK,2)]
if __name__=='__main__':
    for n,l in(('STOICH Duo mit Namen',NM),('STOICH Duo ohne Namen',())):make(1350,n,704,(980,-27,590),(728,163,22,-13),665,ang=9,la=0,arm=.3,dy=20,names=l)
