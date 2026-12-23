import cv2,numpy as np
from PIL import Image
def cut(a,rect,sure,name,bg=()):
    a=cv2.resize(a,(600,600),interpolation=cv2.INTER_CUBIC);m=np.full((600,600),cv2.GC_PR_BGD,np.uint8);x,y,w,h=rect;m[:]=cv2.GC_BGD;m[y:y+h,x:x+w]=cv2.GC_PR_FGD
    for e in sure:cv2.ellipse(m,e[0],e[1],0,0,360,cv2.GC_FGD,-1)
    for g_ in bg:cv2.fillPoly(m,[np.array(g_,np.int32)],cv2.GC_BGD)
    cv2.grabCut(cv2.bilateralFilter(a,9,40,7),m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK);f=((m==1)|(m==3)).astype(np.uint8)*255
    f=cv2.morphologyEx(cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((9,9))),cv2.MORPH_CLOSE,np.ones((25,25)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=((l==1+np.argmax(s[1:,4]))*255).astype(np.uint8)
    for g_ in bg:cv2.fillPoly(f,[np.array(g_,np.int32)],0)
    f=cv2.GaussianBlur(f,(0,0),3)
    cl=cv2.createCLAHE(2.0,(4,4));g=cl.apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY));cv2.imwrite(name,np.dstack([g,g,g,f]))
d=cv2.imread('/tmp/pp/drunkenchild1212_0.jpg');cut(d,(0,150,600,450),[((345,320),(100,130)),((300,540),(230,60))],'dc2.png')
x=np.array(Image.open('/home/claude/sv/src/Bilder/06_XNDL/xndl.webp').convert('RGB'))[...,::-1].copy();print(x.shape);cut(x,(110,5,490,595),[((348,190),(95,150)),((380,500),(180,80))],'xn2.png',[[(446,150),(600,150),(600,436),(470,372),(446,330)],[(0,0),(232,0),(236,300),(268,372),(200,415),(120,500),(0,560)]])
