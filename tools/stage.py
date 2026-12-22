# seamless grain tile for the xndl.de stage: python3 tools/stage.py .047 xndl/img/grain2.webp
import sys,numpy as np,cv2
from PIL import Image
r=np.random.default_rng(11);N=512
def t(s):
    n=np.tile(r.standard_normal((N,N)).astype(np.float32),(3,3));n=cv2.GaussianBlur(n,(0,0),s)[N:2*N,N:2*N];return n/n.std()
n=t(.75)*.8+t(1.8)*.35
a=np.clip(n*.5+.35,0,None)*float(sys.argv[1])*255
z=np.zeros((N,N,4),np.uint8);z[...,:3]=255;z[...,3]=np.clip(a,0,255)
Image.fromarray(z).save(sys.argv[2],quality=70,alpha_quality=70,method=6)
