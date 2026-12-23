import cv2,numpy as np,subprocess,glob,os
for f in glob.glob('/tmp/gt*.png'):os.remove(f)
subprocess.run('ffmpeg -v error -y -ss 178.2 -t 0.7 -i /home/claude/subversiv-rec/video/ig/DgkBaP7x-Ob.mp4 /tmp/gt%02d.png',shell=True)
a=np.median(np.stack([cv2.imread(f) for f in sorted(glob.glob('/tmp/gt*.png'))]),0).astype(np.uint8)[42:678,412:918]
s=2.06;b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4).astype(np.float32);g=cv2.GaussianBlur(b,(0,0),.8).max(2);D=np.clip((128-g)*5+128,0,255).astype(np.uint8)
ring=np.clip((b[...,2]-np.maximum(b[...,0],b[...,1])-45)*5,0,255).astype(np.uint8);ring[int(1150):]=0;D=np.maximum(D,ring)
n,l,st,_=cv2.connectedComponentsWithStats((D>127).astype(np.uint8))
for i in range(1,n):
    if st[i,4]<150:D[l==i]=0
h,w=D.shape;L=np.zeros_like(D);n,l,st,ce=cv2.connectedComponentsWithStats((D<=127).astype(np.uint8))
for i in range(1,n):   # white parts inside the figure: face and lettering, not the gaps under the ears
    x,y,ww,hh,ar=st[i]
    if ar<60000 and (abs(ce[i][0]-511)<115 or y>930) and x>0 and x+ww<w:L[l==i]=255
L=cv2.dilate(L,np.ones((3,3),np.uint8));cv2.imwrite('goat.png',np.dstack([D,ring,L]));print(w,h,(D[:,:6]>99).sum(),(D[:,-6:]>99).sum())
