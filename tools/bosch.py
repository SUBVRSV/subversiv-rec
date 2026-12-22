"frieze for xndl.de from three SURROUNDED BY DEMONS artworks, side by side, no overlay"
import numpy as np,cv2
D='/home/claude/sv/';L=[]
for n,y,fl in ((5,590,0),(2,560,0),(6,600,1)):
    a=cv2.cvtColor(cv2.imread(D+'src/Bilder/02_SUBVRSV-ARTS/surrounded-by-demons-SUBVRSV-RTS-2023-0%d.webp'%n),cv2.COLOR_BGR2GRAY)[y:y+500]
    if fl:a=a[:,::-1]
    a=cv2.createCLAHE(2.0,(6,6)).apply(a);a=cv2.resize(a,(1000,417),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    a=np.clip((a-.10)/.72,0,1);a=a*a*(3-2*a)*.6+a*.4
    x=np.arange(1000);e=np.clip(np.minimum(x,999-x)/70,0,1);L.append(a*(e*e*(3-2*e))[None])
o=np.hstack(L);h=o.shape[0];f=np.clip(np.arange(h)/(h*.42),0,1)[:,None];o*=f*f*(3-2*f)
v=o*205;cv2.imwrite(D+'xndl/img/fries.webp',np.clip(np.stack([v*.96,v*.98,v],-1),0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,74])
