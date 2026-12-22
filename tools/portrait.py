"cut-out portrait for xndl.de; masks from rembg (isnet-general-use, u2net_human_seg) in xndl-maske.png"
import numpy as np,cv2,os
D='/home/claude/sv/'
if os.path.exists('/tmp/M.npy'):
    M=np.load('/tmp/M.npy');y,x=np.mgrid[:1000,:1000]
    head=np.maximum(M[0],M[1]);b=M[1].copy()
    edge=np.interp(np.arange(1000),[0,688,700,712,732,775,860,1000],[600,552,520,470,405,372,335,306])[:,None]   # left edge of the shirt
    b*=np.clip((x-edge+14)/14,0,1)
    sh=np.zeros((1000,1000),np.uint8);cv2.fillPoly(sh,[np.int32([[948,600],[1000,632],[1000,1000],[322,1000],[352,870],[392,790],[430,742],[545,700],[560,730],[610,752],[720,742],[840,690],[915,640]])],255)
    sh=cv2.GaussianBlur(sh,(0,0),2.5).astype(np.float32)/255
    m=np.where(y<688,head,np.maximum(b,np.where(x>540,M[0],0)));m=np.maximum(m,sh*(y>600))
    # the tattooed arm, traced by hand (both models took it for background)
    from scipy.interpolate import PchipInterpolator as PI
    cy=PI([70,100,140,200,260,320,375,410],[948,909,863,806,768,743,731,727]);cx=np.arange(70,411)
    ar=np.zeros((1000,1000),np.uint8);cv2.fillPoly(ar,[np.int32(list(zip(cx,cy(cx)))+[(410,760),(360,850),(345,1000),(70,1000)])],255)
    m=np.maximum(m,cv2.GaussianBlur(ar,(0,0),2.2).astype(np.float32)/255*(y>715))
    m=np.clip((m-.12)/.8,0,1);cv2.imwrite(D+'xndl-maske.png',(m*255).astype(np.uint8))
m=cv2.imread(D+'xndl-maske.png',0).astype(np.float32)/255
import PIL.Image as P
g=np.asarray(P.open(D+'src/Bilder/06_XNDL/XNDL-2020.webp').convert('L')).copy()
c=cv2.createCLAHE(1.6,(6,6)).apply(g).astype(np.float32)/255;g=g.astype(np.float32)/255
g=.78*g+.22*c;g=np.clip((g-.12)/.86,0,1);g=g**1.45;g=g*.93
l=cv2.GaussianBlur(g,(0,0),18);g=np.clip(g+(g-l)*.18,0,1)
y,x=np.mgrid[:1000,:1000]
# lift the shadows on the lower arm, it reads as cut off otherwise
q=np.clip((335-x)/25,0,1)*np.clip((y-790)/90,0,1);g=g*(1-q)+np.clip(g**.62*1.02,0,1)*q
from scipy.interpolate import PchipInterpolator as PI
xs=np.arange(1000);top=PI([70,100,140,200,260,320,375,410],[948,909,863,806,768,743,731,727])(np.clip(xs,70,410))[None]
rim=np.clip(1-(y-top)/34,0,1)*np.clip((372-x)/30,0,1)*(y>725);soft=cv2.GaussianBlur(g,(0,0),9);g=g*(1-rim)+np.maximum(g,np.clip(.34+.55*soft,0,.8))*rim
w=np.interp(np.arange(1000),[0,560,640,780,1000],[8,8,28,80,95])[:,None];f=np.clip((1000-x)/w,0,1);m=m*f*f*(3-2*f)
P.fromarray(np.dstack([(g*255).astype(np.uint8)]*3+[(m*255).astype(np.uint8)])).crop((80,0,1000,928)).save(D+'tools/portrait-ohne-korn.webp',quality=86)
