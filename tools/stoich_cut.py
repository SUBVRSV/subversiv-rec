import cv2,numpy as np
S='/home/claude/sv/src/Bilder/'
i=cv2.imread(S+'10_Instagram-Artworks/10-stoich-record-heads.webp');h,w=i.shape[:2];g=cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),1.2)
print(i.shape,np.percentile(g[:40],[1,50,99]),np.percentile(g[-40:],[1,50,99]))
cand=(g<30).astype(np.uint8)
cand=cv2.erode(cand,np.ones((5,5),np.uint8))            # closes thin leaks into robes
n,l=cv2.connectedComponents(cand);b=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);b.discard(0)
out=np.isin(l,list(b)).astype(np.uint8);out=cv2.dilate(out,np.ones((5,5),np.uint8))
a=cv2.GaussianBlur((1-out).astype(np.float32),(0,0),1.3)
r=(i*a[...,None]).astype(np.uint8)
cv2.imwrite('/tmp/mask.png',(a*255).astype(np.uint8))
m=cv2.morphologyEx((a>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8));x,y,W,H=cv2.boundingRect(m);print(x,y,W,H)
r=r[y:y+H,x:x+W];cv2.imwrite(S+'05_STOICH/stoich-record-heads-cut.webp',r,[cv2.IMWRITE_WEBP_QUALITY,95]);cv2.imwrite('/tmp/cut.png',r)
cv2.imwrite('/tmp/bright.png',np.clip(r.astype(int)*4,0,255).astype(np.uint8))
