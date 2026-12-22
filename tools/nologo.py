# removes the brand mark on the shirt: bright pixels inside a box are replaced by shirt texture next to it
import numpy as np,cv2,sys
from PIL import Image
S='/home/claude/sv/';K='/home/claude/kit/'
J=[(K+'c1.jpg',(1385,1900,1488,2000)),(S+'xndl/press/XNDL-photo.jpg',(935,840,1000,915)),(S+'xndl/img/xndl-portrait6.webp',(780,745,920,840)),(S+'tools/portrait-ohne-korn.webp',(780,745,920,840)),(S+'xndl/share2.jpg',(795,515,895,585)),(S+'xndl/img/xndl.webp',(765,655,900,760)),(S+'src/Bilder/06_XNDL/XNDL-2020.webp',(850,728,1000,840))]
def clean(f,b,out):
    im=Image.open(f);al=im.getchannel('A') if im.mode=='RGBA' else None;a=np.array(im.convert('RGB'));x0,y0,x1,y1=b
    r=a[y0:y1,x0:x1];g=r.max(2).astype(float);t=np.median(g)+22;m=(cv2.GaussianBlur(g.astype(np.float32),(0,0),1)>t).astype(np.uint8)
    m=cv2.dilate(m,np.ones((9,9),np.uint8));w=x1-x0
    src=a[y0:y1,x0-w:x0].astype(float) if f.find('photo')<0 else a[y0:y1,x0-w:x0].astype(float)
    s=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
    base=cv2.inpaint(r,m,5,cv2.INPAINT_TELEA).astype(float);tex=src-cv2.GaussianBlur(src.astype(np.float32),(0,0),4)
    n=np.where(m[...,None]>0,cv2.GaussianBlur(base.astype(np.float32),(0,0),3)+np.clip(tex,-14,14),r);a[y0:y1,x0:x1]=np.clip(r*(1-s)+n*s,0,255)
    o=Image.fromarray(a)
    if al: o.putalpha(al)
    o.save(out,quality=94);return m.mean(),a
if __name__=='__main__':
    H=[]
    for f,b in J:
        q,a=clean(f,b,f);x0,y0,x1,y1=b;c=a[max(0,y0-150):y1+80,max(0,x0-250):x1];H.append(cv2.resize(c,(400,int(400*c.shape[0]/c.shape[1]))));print(f.split('/')[-1],round(q,2))
    h=max(x.shape[0] for x in H);c=np.concatenate([np.pad(x,((0,h-x.shape[0]),(0,8),(0,0)),constant_values=120) for x in H],1);c=np.clip(c.astype(float)*1.6,0,255).astype(np.uint8);Image.fromarray(c).save('/tmp/nl.png')
