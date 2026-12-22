# film grain on the xndl.de portrait: python3 tools/grain.py <strength> <lines 0..1> <out>
# used on the site: python3 tools/grain.py .055 0 xndl/img/xndl-portrait4.webp
import sys,numpy as np,cv2
from PIL import Image
s,l,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
a=np.array(Image.open('/home/claude/sv/tools/portrait-ohne-korn.webp').convert('RGBA')).astype(np.float32)
g=a[...,0]/255;r=np.random.default_rng(7);h,w=g.shape
n=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),.75);n/=n.std()
c=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),1.8);c/=c.std()
k=.25+.75*np.clip(4*g*(1-g),0,1)          # strongest in the mid tones, blacks stay black
g=g+(n*.8+c*.35)*s*k*np.clip(g*6,0,1)
if l: g=g*(1-l*.16*(np.arange(h)%4<2)[:,None])
a[...,:3]=(np.clip(g,0,1)*255)[...,None]
Image.fromarray(a.astype(np.uint8)).save(o,quality=80,method=6)
