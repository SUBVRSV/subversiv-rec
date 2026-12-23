# XNDL master (film noir): deep black, hard side light, fog, one red element, slow. same type and same fine wear as the STOICH master
import numpy as np,cv2,math,sys
sys.argv=['x']
import cutfast as m,cutbase as c
from cutbase import W,H,ink,typ,noise,RED,BONE,load,rough
S='/home/claude/sv/src/Bilder/'
def fit(p,x=.5,y=.5,z=1.):
    a=load(p) if isinstance(p,str) else p;h,w=a.shape[:2];s=max(W/w,H/h)*z;M=np.float32([[s,0,W/2-x*w*s],[0,s,H/2-y*h*s]]);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def light(cx,cy,r,asp=1.4,soft=1.):return np.exp(-(((c.xx-cx)/r)**2+((c.yy-cy)/(r*asp))**2)**soft)
def blinds(ang=-9,p=132,duty=.56,ph=0):
    v=(c.yy*math.cos(math.radians(ang))+c.xx*math.sin(math.radians(ang))+ph)%p/p;return cv2.GaussianBlur((v<duty).astype(np.float32),(0,0),9)
def noir(a,mask=None,gam=1.45,gain=1.25,fog=0,seed=1):
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);g=cv2.createCLAHE(1.8,(4,4)).apply(g).astype(np.float32)/255;g=np.clip(g**gam*gain-.03,0,1);g=g*g*(3-2*g)*.6+g*.4
    if mask is not None:g=g*np.clip(mask,0,1)
    if fog:g=g+fog*np.clip(noise(260,seed)*.5+noise(90,seed+1)*.25+.5,0,1.3)*np.clip((c.yy-H*.35)/(H*.6),0,1)
    g=np.clip(g,0,1);o=np.dstack([g*225,g*226,g*230]);return np.clip(o+[7,6,6],0,255).astype(np.uint8)
def wear(im,q=0,k=.8):
    m.dirty(np.zeros((H,W,3),np.uint8),0);d,l=m._d['p'][q%3];im=cv2.addWeighted(im,1,d,-.7*k,0);im=cv2.addWeighted(im,1,l,.34*k,0);G=c.GR[q%2][:H,:W];im=cv2.add(im,cv2.merge([G]*3),dtype=cv2.CV_8U)
    v=1-.62*np.clip((((c.xx-W/2)/(W*.62))**2+((c.yy-H/2)/(H*.60))**2)-.30,0,1);return np.clip(im*v[...,None],0,255).astype(np.uint8)
def logo(im,w,y,col=RED):
    L,_=c.logo(w);Z=np.zeros((H,W),np.uint8);x=(W-w)//2;Z[y:y+L.shape[0],x:x+w]=L;return ink(im,Z,col)
F=[];PH=float(__import__('os').environ.get('PH',140))
a=noir(fit(S+'02_SUBVRSV-ARTS/XNDL-film-noir-jesus-stands-in-front-of-a-church-creepy-dark-su-1eac87.webp',.5,.5,1.02),None,1.25,1.15,.10,3);a=(a*np.clip((1750-c.yy)/420,.05,1)[...,None]).astype(np.uint8);F.append(logo(wear(a,0),620,1500))
p=fit(S+'06_XNDL/XNDL-2020.webp',.56,.50,1.0);mk=light(560,800,560,1.5)*(.07+.93*blinds(-15,215,.60,PH));F.append(wear(noir(p,mk*1.25,1.25,1.25),1))
b=noir(fit(S+'04_People/xndl08.webp',.42,.47,1.05),None,1.1,1.05,.07,9);F.append(wear(b,2))
im=wear(np.full((H,W,3),7,np.uint8),0)
for i,(t,cc) in enumerate((('PRIMITIVE',BONE),('MUSIC FOR',BONE),('DEMANDING',BONE),('PEOPLE.',RED))):ink(im,typ('np%d'%i,['PRIMITIVE','MUSIC FOR','DEMANDING','PEOPLE.'],w=820,cy=.5,gap=30,only=[i])[0],cc)
F.append(im)
q=load(S+'10_Instagram-Artworks/15-hooded-pilgrim.webp');mk=np.clip(light(560,900,620,1.7)*1.3,0,1);F.append(wear(noir(fit(q,.51,.52,1.12),mk,1.5,1.3,.12,5),1))
e=noir(fit(S+'02_SUBVRSV-ARTS/clown-01-portrait-e.webp',.5,.47,1.18),np.clip((640-c.xx)/300+.02,.0,1)*light(480,860,640,1.6),1.2,1.25);F.append(wear(e,2))
for i,f in enumerate(F):cv2.imwrite('st/n%d.jpg'%i,f,[1,92])
g=16;sh=np.full((H//2+2*g,6*(W//2)+7*g,3),24,np.uint8)
for i,f in enumerate(F):sh[g:g+H//2,g+i*(W//2+g):g+i*(W//2+g)+W//2]=cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA)
cv2.imwrite('out/XNDL Master Look Entwurf.jpg',sh,[1,90])
