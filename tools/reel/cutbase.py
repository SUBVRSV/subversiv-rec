import numpy as np,cv2,json,sys,subprocess,os,math
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(2)
ENDF=57.1;W,H=1080,1920;FPS=30;B=.78145;T=4*B;RED=(22,22,192);BONE=(214,226,232);INK=(10,10,10)   # BGR
rng=np.random.default_rng(5);SV='/home/claude/sv/'
IM=json.load(open('imgs.json'))
def noise(s,seed):
    r=np.random.default_rng(seed);k=max(1,int(s));a=r.standard_normal((H//k+3,W//k+3)).astype(np.float32);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);return a/a.std()
# --- dirt plates: alpha maps, swapped every few frames
def plate(seed):
    r=np.random.default_rng(seed);dark=np.zeros((H,W),np.uint8);light=np.zeros((H,W),np.uint8)
    g=noise(1.6,seed)*.7+noise(4,seed+50)*.5;blot=noise(130,seed+90)
    dark[(g>2.0-.5*np.clip(blot,-1,1.6))]=150;light[(g<-2.1-.4*np.clip(blot,-1.6,1))]=150
    for _ in range(9):   # scratches
        x=r.integers(0,W);y=r.integers(-200,H);l=int(r.integers(150,1500));dr=r.normal(0,.03);wv=np.cumsum(r.normal(0,.5,l//40+1));pts=[(int(x+i*dr+wv[i//40]),int(y+i)) for i in range(0,l,40)]
        cv2.polylines(light,[np.array(pts,np.int32)],False,int(r.integers(40,130)),1 if r.random()<.75 else 2,cv2.LINE_AA)
    for _ in range(26):  # dust, hairs
        x,y=int(r.integers(0,W)),int(r.integers(0,H));m=light if r.random()<.6 else dark
        if r.random()<.6: cv2.circle(m,(x,y),int(r.integers(1,6)),220,-1,cv2.LINE_AA)
        else: cv2.ellipse(m,(x,y),(int(r.integers(8,34)),int(r.integers(4,20))),int(r.integers(0,360)),0,int(r.integers(60,200)),200,1,cv2.LINE_AA)
    return dark,light
PL=[plate(100+i*7) for i in range(7)]
GR=[cv2.GaussianBlur(np.random.default_rng(i).standard_normal((H+64,W+64)).astype(np.float32),(0,0),.9) for i in range(2)];GR=[(g/g.std()*13).astype(np.int16) for g in GR]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vig=1-.42*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2)-.35,0,1);VIG=(vig*255).astype(np.uint8)
def paper(c,seed,amp=1.):
    n=noise(2,seed)*4+noise(9,seed+1)*4+noise(260,seed+2)*4.5;a=np.array(c,np.float32)[None,None]*(1+amp*n[...,None]/120)
    r=np.random.default_rng(seed)   # folds
    for _ in range(3):
        if r.random()<.5: y=int(r.integers(200,H-200));a[y:y+2]*=1.25;a[y+2:y+7]*=.8
        else: x=int(r.integers(150,W-150));a[:,x:x+2]*=1.25;a[:,x+2:x+7]*=.8
    return np.clip(a,0,255).astype(np.uint8)
BGR_=dict(red=[paper(RED,i*11+1) for i in range(3)],blk=[paper((17,17,17),i*11+4,2.2) for i in range(3)],bone=[paper(BONE,i*11+7,.7) for i in range(2)])
ROUGH=[noise(2.2,200+i)*.55+noise(6,230+i)*.5+noise(60,260+i)*.35 for i in range(3)]
# --- photocopied type: line fitted to a width, edges eaten by toner
_f={}
def font(n,s):
    return _f.setdefault((n,s),ImageFont.truetype(n+'.ttf',s))
def line(t,w,mxh=9999):
    f=font('anton',400);b=f.getbbox(t);s=int(min(400*w/(b[2]-b[0]),1200));f=font('anton',s);b=f.getbbox(t)
    if b[3]-b[1]>mxh: s=int(s*mxh/(b[3]-b[1]));f=font('anton',s);b=f.getbbox(t)
    m=Image.new('L',(b[2]-b[0]+4,b[3]-b[1]+4));ImageDraw.Draw(m).text((2-b[0],2-b[1]),t,font=f,fill=255);return np.array(m)
def block(ls,w=900,gap=26,cy=.5,only=None,x0=None):
    ms=[line(t,w,520) for t in ls];h=sum(m.shape[0] for m in ms)+gap*(len(ms)-1);y=int(H*cy-h/2);A=np.zeros((H,W),np.uint8)
    for i,m in enumerate(ms):
        if only is None or i in only:
            x=(W-m.shape[1])//2 if x0 is None else x0;A[y:y+m.shape[0],x:x+m.shape[1]]=np.maximum(A[y:y+m.shape[0],x:x+m.shape[1]],m)
        y+=m.shape[0]+gap
    return A
def rough(A,k=0,eat=.17):
    a=cv2.GaussianBlur(A,(0,0),2.2).astype(np.float32)/255;q=a-ROUGH[k%3]*eat*(.35+a*.75)
    return (np.clip((q-.42)*7,0,1)*255).astype(np.uint8)
def ink(img,A,c):
    y0,y1=np.where(A.any(1))[0][[0,-1]] if A.any() else (0,0);
    if y1<=y0:return img
    s=slice(y0,y1+1);a=A[s][...,None].astype(np.uint16);img[s]=((img[s].astype(np.uint16)*(255-a)+np.array(c,np.uint16)*a)//255).astype(np.uint8);return img
_tc={}
def typ(key,ls,**k):
    if key not in _tc:_tc[key]=[rough(block(ls,**k),i) for i in range(3)]
    return _tc[key]
def sticker(img,t,x,y,ang,s=74,bg=RED,fg=(255,255,255)):
    k=('st',t,ang,s,bg)
    if k not in _tc:
        f=font('anton',s);b=f.getbbox(t);w,h=b[2]-b[0]+48,b[3]-b[1]+40;p=Image.new('RGBA',(w+60,h+60));d=ImageDraw.Draw(p);r=np.random.default_rng(len(t)*7)
        top=[(30+i*w/16,30+r.uniform(-3,3)) for i in range(17)];bot=[(30+i*w/16,30+h+r.uniform(-3,3)) for i in range(16,-1,-1)];jag=[(30+w+r.uniform(-9,5),30+h*j/7) for j in range(1,7)];jl=[(30+r.uniform(-5,9),30+h*j/7) for j in range(6,0,-1)]
        d.polygon(top+jag+bot+jl,fill=bg[::-1]+(255,));d.text((54-b[0],50-b[1]),t,font=f,fill=fg[::-1]+(255,));p=p.rotate(ang,expand=True,resample=Image.BICUBIC);a=np.array(p)
        n=ROUGH[1][:a.shape[0],:a.shape[1]];al=a[...,3].astype(np.float32)*(n<2.0);_tc[k]=(a[...,2::-1].copy(),al.astype(np.uint8))
    c,al=_tc[k];h,w=al.shape;y0,x0=int(y-h/2),int(x);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0:return img
    q=al[Y0-y0:Y1-y0,X0-x0:X1-x0][...,None].astype(np.uint16);r=img[Y0:Y1,X0:X1]
    img[Y0:Y1,X0:X1]=((r.astype(np.uint16)*(255-q)+c[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(np.uint16)*q)//255).astype(np.uint8);return img
# --- pictures
def load(p):
    a=Image.open(p).convert('RGB');return np.array(a)[...,::-1].copy()
def cover(a,z=1.,fx=.5):
    h,w=a.shape[:2];s=max(W/w,H/h)*z;b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);y=(b.shape[0]-H)//2;x=int(np.clip(b.shape[1]*fx-W/2,0,b.shape[1]-W));return b[y:y+H,x:x+W]
cell=9;th=math.radians(33);u=(xx*math.cos(th)+yy*math.sin(th))*math.pi/cell;v=(-xx*math.sin(th)+yy*math.cos(th))*math.pi/cell;SCR=((np.cos(u)*np.cos(v)+1)*127).astype(np.uint8)
def tone(a,lo=INK,hi=RED,c=1.35,b=0):
    g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(0,0),2);g=np.clip((g.astype(np.float32)-128)*c+128+b,0,255);m=np.clip((g-SCR.astype(np.float32))*3+128,0,255).astype(np.uint16)[...,None]
    return ((np.array(lo,np.uint16)*(255-m)+np.array(hi,np.uint16)*m)//255).astype(np.uint8)
_pc={}
def card(src,i):
    if src not in _pc:
        a=load(src);r=np.random.default_rng(i*13+3);bg=tone(cv2.GaussianBlur(cover(a,1.15),(0,0),3),(12,12,12),[(20,20,150),(70,70,70),(20,20,150)][i%3],1.2,-50);bg=(bg*.62).astype(np.uint8)
        s=min(930/a.shape[1],1150/a.shape[0]);c=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);c=np.clip((c.astype(np.float32)-118)*1.15+118,0,255).astype(np.uint8);h,w=c.shape[:2];e=16
        F=np.zeros((h+2*e,w+2*e,3),np.uint8);F[:]=BONE;F[e:e+h,e:e+w]=c;m=np.full(F.shape[:2],255,np.uint8)
        for side in range(4):   # torn edge
            n=F.shape[1] if side<2 else F.shape[0];q=cv2.GaussianBlur(r.standard_normal((1,n)).astype(np.float32),(0,0),5)[0];q=np.clip(5+q/q.std()*4,0,15).astype(int)
            for j in range(n):
                if side==0:m[:q[j],j]=0
                elif side==1:m[m.shape[0]-q[j]:,j]=0
                elif side==2:m[j,:q[j]]=0
                else:m[j,m.shape[1]-q[j]:]=0
        M=cv2.getRotationMatrix2D((F.shape[1]/2,F.shape[0]/2),float(r.uniform(-4.5,4.5)),1);M[0,2]+=W/2-F.shape[1]/2+r.uniform(-14,14);M[1,2]+=H*.47-F.shape[0]/2+r.uniform(-50,50)
        P=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR);A=cv2.warpAffine(m,M,(W,H));sh=cv2.GaussianBlur(np.roll(A,(16,12),(0,1)),(0,0),12);bg=(bg.astype(np.uint16)*(255-sh[...,None].astype(np.uint16)*7//10)//255).astype(np.uint8);al=A[...,None].astype(np.uint16)
        _pc[src]=((bg.astype(np.uint16)*(255-al)+P.astype(np.uint16)*al)//255).astype(np.uint8)
    return _pc[src].copy()
class Vid:
    def __init__(s,p):
        c=cv2.VideoCapture(p);s.f=[]
        while True:
            ok,a=c.read()
            if not ok:break
            s.f.append(a)
    def at(s,t):return s.f[int(t*24)%len(s.f)]
VB=Vid(SV+'birds-web.mp4');VC=Vid(SV+'clown.mp4')
def disc(img,t,cx,cy,d):
    a=cv2.resize(VB.at(t),(d,d),interpolation=cv2.INTER_AREA);k=('disc',d)
    if k not in _tc:
        m=np.zeros((d,d),np.uint8);cv2.circle(m,(d//2,d//2),d//2-2,255,-1,cv2.LINE_AA);_tc[k]=m[...,None].astype(np.uint16)
    m=_tc[k];y,x=int(cy-d/2),int(cx-d/2);r=img[y:y+d,x:x+d];img[y:y+d,x:x+d]=((r*(255-m)+a.astype(np.uint16)*m)//255).astype(np.uint8);return img
def page(n,t):
    i=int(round(t*FPS));L=len(os.listdir('f/'+n));return cv2.imread('f/%s/%04d.jpg'%(n,min(i,L-1)))
LOGO=None
def logo(w):
    global LOGO
    if LOGO is None:
        import re
        s=open(SV+'xndl-logo.svg').read();open('logo.svg','w').write(s);subprocess.run(['/usr/bin/google-chrome','--headless=new','--no-sandbox','--default-background-color=00000000','--window-size=1000,360','--screenshot=logo.png','file:///home/claude/clip/logo.svg'],capture_output=True)
        LOGO=np.array(Image.open('logo.png'))[...,3]
    m=cv2.resize(LOGO,(w,int(w*.36)),interpolation=cv2.INTER_AREA);A=np.zeros((H,W),np.uint8);return m,A
POR=np.array(Image.open(SV+'xndl/img/xndl-portrait6.webp').convert('RGBA'))
def bgp(k,f):L=BGR_[k];return L[(f//4)%len(L)].copy()

Q='/home/claude/stoichreel/img/';I='/home/claude/sv/src/Bilder/'
P=dict(heads=I+'10_Instagram-Artworks/10-stoich-record-heads.webp',birds=I+'10_Instagram-Artworks/00-stoich-mushroom-heads.webp',eye=I+'10_Instagram-Artworks/05-stoich-eye-man.webp',feet=I+'10_Instagram-Artworks/06-stoich-carrot-feet.webp',skel=I+'10_Instagram-Artworks/16-stoich-skeletons.webp',
 album=Q+'0033638075.jpg',back=Q+'0033638077.jpg',plate=Q+'0035057336.jpg',sleeve=Q+'0035057339.jpg',inner=Q+'0035057340.jpg',cd=Q+'0033659685.jpg',cd2=Q+'0033659690.jpg',cd3=Q+'0033659691.jpg',tape=Q+'0033637740.jpg',tape2=Q+'0033637741.jpg')
import glob
for n,q in dict(think='Kopie-von-SUBVERSIVARTS-STOICH-teaser01',sit='SUBVERSIVARTS-stoich-sitout-1',endure='02_SUBVERSIVARTS-STOICH-endure',nothing='02_SUBVERSIVARTS-stoich-donothing-1',radar='02_SUBVERSIVARTS-stoich-undertheradar',forest='21-stoich-forest-skull').items():
    P[n]=[f for f in glob.glob(I+'*/*') if q in f][0]
WHITE=(255,255,255)
def stack(key,ls,n,j,cols,w=900,cy=.47,gap=26,im=None):
    for q in range(min(n,len(ls))): ink(im,typ('%s%d'%(key,q),ls,w=w,only=[q],cy=cy,gap=gap)[(j+q)%3],cols[q%len(cols)])
    return im
PIC=[(10,'think'),(11,'sit'),(12,None),(44,'heads'),(44.5,'plate'),(45,'feet'),(45.5,'tape'),(46,'eye'),(46.5,'cd'),(47,'radar'),(47.25,'forest'),(47.5,'inner'),(47.75,'skel')]
def scene(t,f):
    b=max(0,t/B);j=f//3
    if b<4:
        i=int(b);w=['STOICH','ARE BACK','IN THE','LAB.'][i];k,c=[('red',INK),('blk',BONE),('bone',INK),('red',WHITE)][i];im=bgp(k,f);h_=line(w,1010,520).shape[0]+34;n=max(z for z in(1,3,5) if z*h_<=H+30-34 or z==1);d_=np.array(BGR_[k][0][5,5],np.float32)*.55+np.array(c,np.float32)*.27
        if (b%1)>.24 or t<0:ink(im,typ('i%d'%i,[w]*n,w=1010,gap=34)[j%3],tuple(int(v) for v in d_))
        return ink(im,typ('I%d'%i,[w]*n,w=1010,gap=34,only=[(n-1)//2])[j%3],c),0
    if b<8:
        im=bgp('blk',f);stack('w',['NO DATE.','NO PRESSURE.','DONE WHEN',"IT'S DONE."],int(b-4)+1,j,[BONE,BONE,RED,RED],w=880,im=im)
        if b>7.5:
            e=int((b-7.5)/.5*6)/5;r=np.random.default_rng(9);y=0;out=im.copy()
            while y<H:
                h=int(r.integers(30,170));out[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,1)*620*e),1);y+=h
            im=out
        return im,0
    if b<10:
        im=card(P['birds'],1);return sticker(im,'NEW TRACKS',70,1570,-4,150),0
    if b<12:return card(P[['think','sit'][int(b-10)]],int(b)),0
    if b<16:
        im=page('newsst',t-12*B);return sticker(im,'SUBVRSV.DE',60,1500,3,110,(255,255,255),INK) if b>=14 else im,1
    if b<20:
        im=bgp('red',f);q=int((b-16)*2);ink(im,typ('op',['OPERATION'],w=960,cy=.2)[j%3],INK)
        if q>=2:
            L='WEIRDO';n=q-1
            if 'wl' not in _tc:
                _tc['wl']=[]
                for z in range(6):
                    wd=['WEI','RDO'][z//3];m=line(wd,960,520);sz=m.shape[1]/font('anton',400).getlength(wd);x0=int(font('anton',400).getlength(wd[:z%3])*sz);x1=int(font('anton',400).getlength(wd[:z%3+1])*sz) if z%3<2 else m.shape[1]
                    m2=np.zeros_like(m);m2[:,x0:x1]=m[:,x0:x1];A=np.zeros((H,W),np.uint8);y=[560,560+m.shape[0]+44][z//3];x=(W-m.shape[1])//2;A[y:y+m.shape[0],x:x+m.shape[1]]=m2;_tc['wl'].append([rough(A,i) for i in range(3)])
            for z in range(min(n,6)):ink(im,_tc['wl'][z][(j+z)%3],WHITE)
        return im,0
    if b<24:
        q=int(b-20);im=bgp('bone',f)
        if q==0:ink(im,typ('ft',['FROM THE','FORTHCOMING','RELEASE'],w=900,cy=.47)[j%3],INK)
        else:stack('td',['TAPE','DUST','MANIFESTO'],q,j,[INK,INK,RED],w=940,gap=36,im=im)
        return im,0
    if b<26:
        im=bgp('blk',f);return stack('ou',['THE ALBUM','IS OUT.'],int(b-24)+1,j,[BONE,RED],w=940,im=im),0
    if b<28:
        im=card(P['album'],2);return sticker(im,'REJECTION OF PLEASURE',56,1590,-2,98),0
    if b<40:
        S=[(28,'plate','VINYL'),(30,'sleeve','VINYL'),(31,'inner','VINYL'),(32,'cd','CD'),(34,'cd2','CD'),(35,'cd3','CD'),(36,'tape','TAPE'),(38,'tape2','ONLY A FEW TAPES')]
        i=[z for z in range(len(S)) if S[z][0]<=b+1e-6][-1];im=card(P[S[i][1]],i*3+1);s=S[i][2];return sticker(im,s,60,1560,[3,-3][i%2],104 if len(s)>9 else 190),0
    if b<44:
        if b<40.9:return bgp('blk',f),0
        im=bgp('blk',f);return stack('bu',['BUY','DIRECT','FROM THE','ARTISTS.'],int((b-40.9)/.75)+1,j,[BONE,BONE,BONE,RED],w=760,im=im),0
    if b<48:
        i=[z for z in range(len(PIC)) if PIC[z][0]<=b+1e-6][-1];return card(P[PIC[i][1]],i+20),0
    im=bgp('blk',f)
    if 'endb' not in _pc:
        a=cv2.resize(load(P['birds']),(1080,1080),interpolation=cv2.INTER_AREA);_pc['endb']=np.clip((a.astype(np.float32)-22)*1.1,0,255).astype(np.uint8)
    im[130:1210]=np.maximum(im[130:1210],_pc['endb']);
    if b>=49:ink(im,typ('e1',['STOICH.BANDCAMP.COM'],w=980,cy=.69)[j%3],RED)
    if b>=50:ink(im,typ('e2',['VINYL. CD. TAPE.'],w=700,cy=.765)[j%3],WHITE)
    if b>=52:
        if 'cr' not in _tc:
            p=Image.new('L',(W,H));d=ImageDraw.Draw(p);f_=font('cousine',32)
            for y,s in((1560,'MUSIC: STOICH - OPERATION WEIRDO'),(1606,'FOOTAGE: 05H03 BY ERMINA'),(1652,'@STOICH_PROJECT @XNDL @DRUNKENCHILD1212')):d.text(((W-d.textlength(s,font=f_))/2,y),s,font=f_,fill=255)
            _tc['cr']=np.array(p)
        ink(im,_tc['cr'],WHITE)
    return im,0
CUT=sorted(set(list(range(0,8))+[8,10,11,12,16]+[17+i*.5 for i in range(6)]+[20,21,22,23,24,25,26,28,30,31,32,34,35,36,38,40]+[40.9+.75*i for i in range(4)]+[x for x,_ in PIC if x>=44]+[48,49,50,52]))
DROP=(8,44)
def frame(f):
    t=f/FPS+1e-4-1.1;b=t/B;im,pg=scene(t,f);last=max(c for c in CUT if c<=b+1e-3);dt=(b-last)*B;beat=(b%1)*B;hard=any(abs(last-d)<.01 for d in DROP);r=np.random.default_rng(f//2)
    z=1+(.10 if hard else .05 if not pg else .035)*math.exp(-dt*10)+(.012 if not pg else .008)*math.exp(-beat*9);amp=(26 if hard else 9 if not pg else 5)*math.exp(-dt*8)+(1.8 if not pg else .8)
    ang=(r.normal(0,.9 if hard else .35)*math.exp(-dt*8)+(r.normal(0,.10) if not pg else 0));z+=amp/900+abs(ang)*.012
    M=cv2.getRotationMatrix2D((W/2,H/2),ang,z);M[0,2]+=r.normal(0,1)*amp*.6;M[1,2]+=r.normal(0,1)*amp;im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    s=int(round((26 if hard else 12)*math.exp(-dt*14)))   # misprint: red plate slips
    if s>0:im[...,2]=np.roll(im[...,2],s,1);im[...,0]=np.roll(im[...,0],-s//2,0)
    if dt<.1 and not pg:   # torn copier strips on the cut
        for _ in range(4):
            y=int(r.integers(0,H-90));h=int(r.integers(10,80));im[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,90)),1)
    d,l=PL[int(np.random.default_rng(f//3).integers(0,len(PL)))]
    if (f//3)%2:d,l=d[::-1],l[::-1]
    q=.42 if pg else .95
    im=cv2.addWeighted(im,1,cv2.merge([d,d,d]),-q*.9,0);im=cv2.addWeighted(im,1,cv2.merge([l,l,l]),q*.62,0)
    ox,oy=np.random.default_rng(f).integers(0,64,2);g=GR[f%2][oy:oy+H,ox:ox+W]
    if pg:g=g//2
    im=np.clip(im.astype(np.int16)+g[...,None],0,255).astype(np.uint8);im=cv2.multiply(im,cv2.merge([VIG]*3),scale=1/255)
    if t>ENDF: im=(im*max(0,1-(t-ENDF)/.6)).astype(np.uint8)
    return im
if __name__=='__main__':
    if sys.argv[1]=='s':
        for x in sys.argv[2:]: cv2.imwrite('st/%06.2f.jpg'%float(x),frame(int(float(x)*30)),[1,90])
    else:
        a,z,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(frame(f).tobytes())
        p.stdin.close();
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
