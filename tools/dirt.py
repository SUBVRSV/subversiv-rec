# seamless grain for the red band of subvrsv.de, dark and light specks: python3 tools/dirt.py <dark> <light> <out>  (site: .07 .03 dirt.webp)
import sys,numpy as np,cv2
from PIL import Image
d,l,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
r=np.random.default_rng(23);N=384
def t(s):
    n=np.tile(r.standard_normal((N,N)).astype(np.float32),(3,3));n=cv2.GaussianBlur(n,(0,0),s)[N:2*N,N:2*N];return n/n.std()
n=t(.75)*.8+t(1.8)*.35
z=np.zeros((N,N,4),np.uint8);z[...,:3]=np.where(n>0,255,0)[...,None]
z[...,3]=np.clip(np.where(n>0,n*l,-n*d)*255,0,255)
z[...,3]=np.round(z[...,3]/4)*4;z[z[...,3]==0]=0   # few levels keep the file small
Image.fromarray(z).save(o,lossless=True,method=6)
