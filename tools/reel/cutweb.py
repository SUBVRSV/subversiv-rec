# relaunch reel v5: real footage and live photos carry it, artwork in between. usage: cutweb.py s A|B beat.. / cutweb.py render A|B f0 f1 out
import sys,os,math,json,glob,subprocess,numpy as np,cv2
ARG=sys.argv[:];sys.argv=['x']
import cutbase as c
c.B=2/3;c.T=8/3;c.ENDF=58.25
import cutfast as m
from cutbase import W,H,BONE,INK,RED,WHITE,ink,typ,stack,bgp,rough,sticker,tone,page,P,load,noise
m.B=2/3;B=2/3;DR=m.DR;I='/home/claude/sv/src/Bilder/';SV='/home/claude/sv/'
VER='A'
# ---- real photos
PH={k:I+'04_People/'+v+'.webp' for k,v in dict(crowd='confusion3-pic03',point='nme02',cut='DSCN3852',mic='15',party='DSC00016',beard='IMG-1157',stage='DSC00057',mc='DSC00062',red='CIMG3225-scaled',xdj='CIMG3200-2',xm='xndl05',x8='xndl08',hood='otm-01',green='DSC01647').items()}
PH['shirt']='/home/claude/sv/src/Bilder/04_People/cocane-subversion-20060909-010.webp';PH['glas']='/home/claude/sv/src/Bilder/04_People/cocane-subversion-20060909-033.webp'
_c={}
def still(p,x,y,w,b,b0,L,dz=.10,k=1600):
    """slow push into a crop; x,y centre and w width in image widths/heights"""
    if p not in _c:
        a=load(p);s=k/a.shape[1];a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);_c[p]=cv2.addWeighted(a,1.4,cv2.GaussianBlur(a,(0,0),2.4),-.4,0)
        while len(_c)>4:del _c[next(iter(_c))]
    a=_c[p];H_,W_=a.shape[:2];w=w*(1+dz/2-dz*max(0,min(1,(b-b0)/L)));w=min(w,.5625*H_/W_);z=W/(w*W_);hw,hh=W/z/2,H/z/2;cx=min(max(x*W_,hw),W_-hw);cy=min(max(y*H_,hh),H_-hh)
    return cv2.warpAffine(a,np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR)
def live(p,x,y,w,b,b0,L,hi,g=.8):
    a=cv2.cvtColor(still(p,x,y,w,b,b0,L),cv2.COLOR_BGR2GRAY);lo,h9=np.percentile(a[::6,::6],[6,96]);a=cv2.LUT(a,(np.clip((np.arange(256)-lo)/max(30,h9-lo),0,1)**g*255).astype(np.uint8));return tone(cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),INK,hi,1.45,-4)
LV=dict(crowd=(.42,.5,.5),point=(.56,.5,.5),cut=(.33,.5,.5),mic=(.62,.5,.5),party=(.46,.5,.5),beard=(.62,.5,.75),stage=(.62,.5,.5),mc=(.60,.5,.5),red=(.46,.5,.5),xdj=(.36,.5,.5),xm=(.45,.5,.75),x8=(.42,.5,.75),hood=(.72,.5,.5),green=(.55,.5,.5),glas=(.5,.5,.84),shirt=(.5,.5,.84))
# ---- studio clips in their own colours
def colour(n,t):
    k='%'+n
    if k not in m._v:
        q=cv2.VideoCapture(m.F+'x_'+n+'.mp4');L=[]
        while True:
            ok,a=q.read()
            if not ok:break
            L.append(a)
        m._v[k]=L
    L=m._v[k];return cv2.resize(L[min(len(L)-1,int(max(0,t)*30))],(W,H),interpolation=cv2.INTER_CUBIC)
def trim():
    ks=[k for k in m._v]
    while len(ks)>5:del m._v[ks.pop(0)]
def dark(im,y=1190,lo=.12):
    k=('dk',y,lo)
    if k not in m._s:m._s[k]=cv2.merge([np.clip((y-c.yy)/330+.0,lo,1).astype(np.float32)]*3)
    return np.clip(im*m._s[k],0,255).astype(np.uint8)
# ---- film noir (second version)
def light(cx,cy,r,asp=1.4):return np.exp(-(((c.xx-cx)/r)**2+((c.yy-cy)/(r*asp))**2))
def blinds(ang,p,duty,ph):
    v=(c.yy*math.cos(math.radians(ang))+c.xx*math.sin(math.radians(ang))+ph)%p/p;return cv2.GaussianBlur((v<duty).astype(np.float32),(0,0),9)
def noir(a,mask=None,gam=1.45,gain=1.25,fog=0,seed=1,cl=1):
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    if cl:g=cv2.createCLAHE(1.8,(4,4)).apply(g)
    g=g.astype(np.float32)/255;g=np.clip(g**gam*gain-.03,0,1);g=g*g*(3-2*g)*.6+g*.4
    if mask is not None:g=g*np.clip(mask,0,1)
    if fog:
        k=('fog',seed)
        if k not in m._s:m._s[k]=np.clip(noise(260,seed)*.5+noise(90,seed+1)*.25+.5,0,1.3)*np.clip((c.yy-H*.35)/(H*.6),0,1)
        g=g+fog*m._s[k]
    g=np.clip(g,0,1);return np.clip(np.dstack([g*225,g*226,g*230])+[7,6,6],0,255).astype(np.uint8)
def wear(im,f):
    if 'nv' not in m._s:m._s['nv']=(1-.62*np.clip((((c.xx-W/2)/(W*.62))**2+((c.yy-H/2)/(H*.60))**2)-.30,0,1))[...,None]
    im=cv2.add(im,cv2.merge([c.GR[f%2][:H,:W]]*3),dtype=cv2.CV_8U);return np.clip(im*m._s['nv'],0,255).astype(np.uint8)
def xlogo(im,w,y,col,j=0):
    k=('xl',w,y)
    if k not in m._s:
        L,_=c.logo(w);Z=np.zeros((H,W),np.uint8);x=(W-w)//2;Z[y:y+L.shape[0],x:x+w]=L;m._s[k]=[rough(Z,i) for i in range(3)]
    return ink(im,m._s[k][j%3],col)
# ---- pictures
AR={k:I+v+'.webp' for k,v in dict(eye='02_SUBVRSV-ARTS/x',wonder='10_Instagram-Artworks/03-one-click-wonder',nost='10_Instagram-Artworks/11-xndl-nostalgie',head='10_Instagram-Artworks/19-headphones',clown='10_Instagram-Artworks/09-uar-clown',gents='10_Instagram-Artworks/24-subvrsv-gentlemen',puppet='10_Instagram-Artworks/04-synth-puppet',feet='10_Instagram-Artworks/06-stoich-carrot-feet',skel='10_Instagram-Artworks/16-stoich-skeletons',pilgrim='10_Instagram-Artworks/15-hooded-pilgrim').items()}
PR=sorted(glob.glob(I+'11_Instagram-Prints/*'))
CV=lambda n:SV+'site/img/cover/'+n
FIST=I+'10_Instagram-Artworks/01-vobis-numquam-subditus-ero.webp'
PPL=[(14,'point',BONE),(15,'cut',BONE),(16,'mic',DR),(17,'green',BONE),(18,'beard',BONE),(19,'glas',DR),(20,'shirt',None),(20.5,'party',BONE)]
COV=[(25,'wisdom'),(26,'shape'),(27,'boss'),(27.5,'goose3'),(28,'brz'),(28.5,'orgel')]
CP=dict(wisdom=('project-mooncircle-wisdom-in-chains',.40),shape=('the-shapeshifters-adopted-by-aliens',.5),boss=('the-chicharones-boss-hogs-ep',.5),goose3=('various-artists-goose-bumps-vol-3',.5),brz=('bleubird-sloppy-doctor',.42),orgel=('xndl-orgelstunde',.5))
ART=[(39,'p0'),(40,'wonder'),(41,'p1'),(42,'clown'),(43,'p2'),(43.5,'head'),(44,'p3'),(44.5,'gents'),(45,'p4'),(45.5,'nost')]
ln=lambda L,b,end:next(([y[0] for y in L if y[0]>b]+[end])[0] for _ in [0])-at(L,b)[0]
PX=[5,14,18,8,13]   # own photos of real prints on walls and floors
def at(L,b):return L[[z for z in range(len(L)) if L[z][0]<=b+1e-6][-1]]
def cp(n):
    q=glob.glob(SV+'site/img/cover/*'+n+'*') or glob.glob(SV+'site/img/**/*'+n+'*',recursive=True);return max(q,key=os.path.getsize)
def studio(n,b,b0,hi,o=0):return m.studio(n,(b-b0)*B+o,hi)
def base(b,f):
    j=f//3;trim()
    if b<0:return bgp('red',f),1
    if b<4:
        i=int(b);w=['NEW','WEBSITE.','SAME','ATTITUDE.'][i];k,cc=[('red',INK),('blk',BONE),('bone',INK),('red',WHITE)][i];im=bgp(k,f);n=[3,5,3,5][i];d_=np.array(c.BGR_[k][0][5,5],np.float32)*.55+np.array(cc,np.float32)*.27
        if (b%1)>.24:ink(im,typ('i%d'%i,[w]*n,w=1010,gap=34)[j%3],tuple(int(v) for v in d_))
        return ink(im,typ('I%d'%i,[w]*n,w=1010,gap=34,only=[(n-1)//2])[j%3],cc),0
    if b<8:
        i=int(b-4);n,o,hi=[('q3',.1,BONE),('w4',.15,BONE),('h2',.1,DR),('q4',.05,BONE)][i];im=dark(studio(n,b,i+4,hi,o),1330);t,w,cc=[('WE TORE',900,WHITE),('THE OLD',900,WHITE),('ONE',520,WHITE),('DOWN.',900,RED)][i]
        ink(im,typ('w%d'%i,[t],w=w,cy=.80)[j%3],cc)
        if b>7.5:
            e=int((b-7.5)/.5*6)/5;r=np.random.default_rng(9);y=0;out=im.copy()
            while y<H:
                h=int(r.integers(30,170));out[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,1)*620*e),1);y+=h
            im=out
        return im,0
    if b<12:
        im=page('dach',(b-8)*B);return sticker(im,'SUBVRSV.DE',54,1470,4,104,INK) if .5<=b-8<1.5 else im,1
    if b<14:
        q=b>=13;im=dark(live(PH['mc' if q else 'crowd'],*LV['mc' if q else 'crowd'],b,int(b),1,DR if q else BONE),1420,.10);ink(im,typ('sv',['SUBVERSIV*REC.'],w=1000,cy=.76)[j%3],WHITE if q else RED)
        return sticker(im,'THE ARCHIVE',60,1640,-3,92,WHITE,INK) if q else im,0
    if b<21:
        b0,n,hi=at(PPL,b);L=ln(PPL,b,21);im=live(PH[n],*LV[n],b,b0,L,hi) if hi else m.dirty(still(PH[n],*LV[n],b,b0,L),f);return sticker(im,'REAL PEOPLE',70,1560,-3,150,*((WHITE,INK) if hi is DR else (RED,WHITE))),0
    if b<25:return page('rel',(b-21)*B),1
    if b<29:
        b0,n=at(COV,b);q,x=CP[n];im=m.dirty(still(cp(q),x,.5,.54,b,b0,ln(COV,b,29)),f);return sticker(im,'THE RELEASES',60,1560,3,140),0
    if b<32:
        im=page('artists',(b-29)*B);return sticker(im,'THE ARTISTS',80,1500,-4,140,WHITE,INK) if b>=30 else im,1
    if b<33:return studio('w3',b,32,BONE,.1),0
    if b<34:return m.dirty(cv2.convertScaleAbs(colour('c4',(b-33)*B+.7),alpha=1.45),f),0
    if b<35:return studio('p2',b,34,BONE,.45),0
    if b<36:return studio('h5',b,35,DR,1.0),0
    if b<39:return m.goat(0 if b<37 else 1 if b<38 else 2 if b<38.5 else 3,f),0
    if b<46:
        b0,n=at(ART,b);p=PR[PX[int(n[1])]] if n[0]=='p' and len(n)==2 else AR[n];im=m.dirty(still(p,.5,.5,.54,b,b0,ln(ART,b,46)),f);return sticker(im,'SUBVRSV*RTS',60,1560,3,150),0
    if b<48:
        i=0 if b<47 else 1 if b<47.5 else 2;return m.dirty(still(FIST,[.52,.50,.47][i],[.5,.40,.30][i],[.56,.40,.26][i],b,[46,47,47.5][i],1,.06),f),0
    # ---- STOICH
    if b<52:
        if 'duo' not in m._s:m._s['duo']=cv2.imread('out/duo916 klein.jpg')
        z=1+.06*(b-48)/4;return cv2.warpAffine(m._s['duo'],np.float32([[z,0,W/2*(1-z)],[0,z,985*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR),1
    if b<53:return studio('p1',b,52,BONE,.33),0
    if b<54:return studio('arm',b,53,BONE,0),0
    if b<56:return sticker(m.dirty(m.calm('album',b,54,2),f),'REJECTION OF PLEASURE',60,1500,-3,100),0
    if b<59:return sticker(m.dirty(m.calm('plate',b,56,3),f),'VINYL',70,1520,3,190),1
    if b<59.5:return m.dirty(still(AR['feet'],.5,.5,.54,b,59,.5),f),0
    if b<60:return m.dirty(still(AR['skel'],.40,.5,.54,b,59.5,.5),f),0
    if b<66:return page('stoich',(b-60)*B),1
    # ---- XNDL
    if b<75:return (xa if VER=='A' else xb)(b,f,j)
    if b<79:return page('xndl',(b-75)*B),1
    if b<82:
        T_=[79,79.5,80.5,81];i=[q for q in range(4) if T_[q]<=b][-1];w=['NOISE FOR','THE EYES,','PICTURES FOR','THE EARS.'];im=bgp(['red','blk'][i//2],f)
        for q in range(i//2*2,i+1):ink(im,typ('n%d'%q,w[q//2*2:q//2*2+2],w=990,only=[q%2],gap=40)[(j+q)%3],INK if q==0 else RED if q==2 else WHITE)
        return im,0
    im=bgp('red',f);c.disc(im,(b-70)*B,W/2,690,880);ink(im,typ('e1',['SUBVRSV.DE'],w=900,cy=.685)[j%3],INK)
    if b>=83:ink(im,typ('e2b',['XNDL.DE'],w=560,cy=.795)[j%3],WHITE)
    if b>=84:
        if 'crw' not in m._s:
            p=c.Image.new('L',(W,H));d=c.ImageDraw.Draw(p);ft=c.font('cousine',34);t_='MUSIC: XNDL - BEAST FROM THE EAST';d.text(((W-d.textlength(t_,font=ft))/2,1636),t_,font=ft,fill=255);m._s['crw']=np.array(p)
        ink(im,m._s['crw'],WHITE)
    return im,0
BIO=['MUSICOLOGIST','& UNDERGROUND','EVANGELIST.']
def bio(im,b,j,last=WHITE):
    for q,t in enumerate(BIO):
        if b>=72+q:ink(im,typ('m%d'%q,[t],w=900,cy=[.70,.785,.872][q])[(j+q)%3],last if q==2 else WHITE)
    return im
def xa(b,f,j):
    if b<68:
        im=np.roll(m.face('xn',BONE),260,0);im[:260]=im[262:263];return xlogo(im,900,130,RED,j),0
    if b<69:return studio('h2',b,68,BONE,.0),0
    if b<71:return (studio('scrc',b,69,BONE) if b<70 else studio('scrb',b,70,BONE)),0
    if b<71.5:return live(PH['x8'],*LV['x8'],b,71,.5,DR),0
    if b<72:return m.dirty(still(PH['xdj'],*LV['xdj'],b,71.5,.5),f),0
    im=[lambda:studio('h1',b,72,BONE,.0),lambda:live(PH['xm'],.40,.42,.75,b,73,1,DR),lambda:m.face('xn2',BONE)][int(b-72)]();return bio(dark(im,1300,.07),b,j,RED),0
def ns(n,b,b0,o=0,**k):
    m.studio(n,0,BONE);L=m._v['$'+n];a=cv2.resize(L[min(len(L)-1,int(((b-b0)*B+o)*30))],(W,H),interpolation=cv2.INTER_CUBIC);return noir(cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),light(540,800,760,1.5)*1.15,1.5,1.05,.05,7,cl=0,**k)
CH=I+'02_SUBVRSV-ARTS/XNDL-film-noir-jesus-stands-in-front-of-a-church-creepy-dark-su-1eac87.webp'
def xb(b,f,j):
    if b<68.5:
        im=noir(still(CH,.5,.5,.56,b,66,2.5,.14),None,1.25,1.15,.10,3);im=(im*np.clip((1750-c.yy)/420,.05,1)[...,None]).astype(np.uint8);im=wear(im,f);return xlogo(im,620,1500,RED,j) if b>=67 else im,2
    if b<70:return wear(noir(still(I+'06_XNDL/XNDL-2020.webp',.56,.5,.56,b,68.5,1.5,.08),light(560,800,560,1.5)*(.07+.93*blinds(-15,215,.60,140+(b-68.5)*40))*1.25,1.25,1.25),f),2
    if b<72:return wear(ns('scrc',b,70) if b<71 else ns('scrb',b,71),f),2
    im=[lambda:noir(still(PH['x8'],*LV['x8'],b,72,1),None,1.1,1.05,.07,9),lambda:ns('h2',b,73,.0),lambda:noir(still('xn2full.png',.47,.42,.95,b,74,1,.06),None,1.7,1.0,.05,9)][int(b-72)]();return bio(wear(dark(im,1300,.07),f),b,j,RED),2
XC=dict(A=[66,68,69,70,71,71.5,72,73,74],B=[66,67,68.5,70,71,72,73,74])
def cuts():return CUTS[VER]
CUTS={v:sorted(set([0,1,2,3,4,5,6,7,8,12,13]+[x[0] for x in PPL+COV+ART]+[21,25,29,32,33,34,35,36,37,38,38.5,46,47,47.5,48,52,53,54,56,59,59.5,60]+XC[v]+[75,79,79.5,80.5,81,82,83,84])) for v in 'AB'}
DROP=(8,48,66)
def frame(f):
    t=f/30+1e-4-.2;b=t/B;im,pg=base(b,f);last=max([x for x in cuts() if x<=b+1e-3] or [-9]);dt=(b-last)*B;beat=(b%1)*B;hard=any(abs(last-d)<.01 for d in DROP);r=np.random.default_rng(f//2);n=pg==2
    z=1+(.10 if hard else .05 if not pg else .035)*math.exp(-dt*10)*(0 if n else 1)+(.012 if not pg else .008)*math.exp(-beat*9)*(0 if n else 1);amp=0 if n else (26 if hard else 9 if not pg else 5)*math.exp(-dt*8)+(1.8 if not pg else .8)
    ang=0 if n else (r.normal(0,.9 if hard else .35)*math.exp(-dt*8)+(r.normal(0,.10) if not pg else 0));z+=amp/900+abs(ang)*.012
    M=cv2.getRotationMatrix2D((W/2,H/2),ang,z);M[0,2]+=r.normal(0,1)*amp*.6;M[1,2]+=r.normal(0,1)*amp
    if z!=1 or amp:im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    s=0 if n else int(round((26 if hard else 12)*math.exp(-dt*14)))
    if s>0:im=im.copy();im[...,2]=np.roll(im[...,2],s,1);im[...,0]=np.roll(im[...,0],-s//2,0)
    if dt<.1 and not pg:
        for _ in range(4):
            y=int(r.integers(0,H-90));h=int(r.integers(10,80));im[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,90)),1)
    d,l=PLT[(f//3)%len(PLT)];q=.42 if pg else .95
    im=cv2.addWeighted(im,1,d,-q*.9,0);im=cv2.addWeighted(im,1,l,q*.5,0)
    ox,oy=np.random.default_rng(f).integers(0,64,2);g=c.GR[f%2][oy:oy+H,ox:ox+W]
    if pg:g=g//2
    im=cv2.add(im,cv2.merge([g]*3),dtype=cv2.CV_8U);im=cv2.multiply(im,VG,scale=1/255)
    if t>58.05:im=(im*max(0,1-(t-58.05)/.6)).astype(np.uint8)
    return im
VG=cv2.merge([c.VIG]*3)
def hair(seed):   # wear without white dots
    r=np.random.default_rng(seed);g=noise(1.6,seed)*.7+noise(4,seed+50)*.5;bl=noise(130,seed+90);d=np.zeros((H,W),np.uint8);d[g>2.0-.5*np.clip(bl,-1,1.6)]=150;l=np.zeros((H,W),np.uint8)
    for _ in range(8):
        x=r.integers(0,W);y=r.integers(-200,H);n=int(r.integers(150,1500));dr=r.normal(0,.03);wv=np.cumsum(r.normal(0,.5,n//40+1));cv2.polylines(l,[np.array([(int(x+i*dr+wv[i//40]),int(y+i)) for i in range(0,n,40)],np.int32)],False,int(r.integers(40,120)),1,cv2.LINE_AA)
    return cv2.merge([d]*3),cv2.merge([l]*3)
PLT=[hair(300+i*7) for i in range(6)]
if __name__=='__main__':
    VER=ARG[2]
    if ARG[1]=='s':
        os.makedirs('sw',exist_ok=True)
        for x in ARG[3:]:cv2.imwrite('sw/%s%05.2f.jpg'%(VER,float(x)),frame(int(round((float(x)*B+.2)*30))),[1,88])
    else:
        a,z,o=int(ARG[3]),int(ARG[4]),ARG[5]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(cv2.cvtColor(frame(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
