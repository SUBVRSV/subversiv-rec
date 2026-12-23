# relaunch reel, second edit: real people, real machines. shares no shot with the STOICH reel (no plate, scratch close-up, portraits, goat, birds)
import sys
A=sys.argv[:]
import cutweb as w,json,os,subprocess,numpy as np,cv2,math
from cutweb import *
m=w.m;L_=json.load(open('ppl.json'))
X={33:.60,32:.60,94:.55,28:.54,124:.52,118:.66,95:.36,61:.52,9:.36,3:.42,155:.58,1:.6,2:.86,5:.55,15:.6,25:.36,26:.42,29:.46,31:.76,34:.6,45:.62,46:.6,60:.55,79:.55,92:.47,93:.5,100:.36,101:.4,105:.40,109:.68,110:.45,115:.62,116:.42,121:.36,131:.42,153:.55,154:.5,156:.42,163:.52,180:.76,184:.36,187:.55,188:.55,195:.30,198:.36,199:.52,200:.45,202:.35,205:.56}
def ph(n,b,b0,L,hi,f,dz=.10):
    p=L_[n];h=cv2.imread(p).shape;y=.5;wd=.84 if h[0]>h[1] else .5;x=X.get(n,.5)
    if n in(170,178,183,189):wd=.62    # stay inside the white print border
    if n==121:x,y,wd=.27,.80,.27
    if hi=='C':return m.dirty(still(p,x,y,wd,b,b0,L,dz),f)
    return live(p,x,y,wd,b,b0,L,hi)
def cl(n,b,b0,hi,o=0):
    if n[0]=='t':   # strobe footage: every frame gets its own exposure
        a=cv2.GaussianBlur(cv2.cvtColor(colour(n,(b-b0)*B+o),cv2.COLOR_BGR2GRAY),(0,0),4);lo,h9=np.percentile(a[::6,::6],[25,97]);a=cv2.LUT(a,(np.clip((np.arange(256)-lo)/max(22,h9-lo),0,1)**.75*255).astype(np.uint8));return tone(cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),INK,hi,1.45,-6)
    if n[0]=='k':   # whole desk: the lit pads must not swallow the hands and the deck
        k='$'+n
        if k not in m._v:
            q=cv2.VideoCapture(m.F+'x_'+n+'.mp4');Q=[]
            while True:
                ok,a=q.read()
                if not ok:break
                Q.append(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY))
            z=np.stack(Q[::8]);lo,h9=np.percentile(z,[12,84]);T=(np.clip((np.arange(256)-lo)/max(18,h9-lo),0,1)**.66*235).astype(np.uint8);m._v[k]=[cv2.LUT(a,T) for a in Q]
        Q=m._v[k];a=cv2.resize(Q[min(len(Q)-1,int(max(0,(b-b0)*B+o)*30))],(W,H),interpolation=cv2.INTER_CUBIC);return tone(cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),INK,hi,1.45,-4)
    if hi=='C' and n[0] in 'go':
        a=colour(n[:2],(b-b0)*B+o);a=cv2.convertScaleAbs(a,alpha=1.5 if n[:2] in('g6','g7','g8','g9') else .92 if n[0]=='g' else 1.25)
        if n[-1]=='^':   # the camera's own date stamp, moved clear of the claim and kept readable
            q=int(H*.235);a=np.vstack([a[q:],np.zeros_like(a[:q])]);im=m.dirty(a,f_[0])
            if 'dt' not in m._s:
                p=c.Image.new('L',(W,H));d=c.ImageDraw.Draw(p);ft=c.font('cousine',128);d.text((640,968),'19:00',font=ft,fill=255);d.text((410,1086),'18/ 6/99',font=ft,fill=255);p=np.array(p);m._s['dt']=(cv2.dilate(p,np.ones((41,41),np.uint8)),cv2.max(p,np.roll(p,3,1)))
            ink(im,m._s['dt'][0],INK);return ink(im,m._s['dt'][1],WHITE)
        return m.dirty(a,f_[0])
    return m.dirty(cv2.convertScaleAbs(colour(n,(b-b0)*B+o),alpha=1.35),f_[0]) if hi=='C' else m.studio(n,(b-b0)*B+o,hi)
f_=[0];Bo,R_='B','R';HI={'B':BONE,'R':DR,'C':'C'}
# (beat, photo number or clip name, print colour, clip offset)
SH=[(0,'g1','C',.0),(1,'g5','C',.1),(2,'t1','B',.1),(3,104,'B'),
 (4,'k1','B',.1),(5,'g8','C',.75),(6,'a1','B',.1),(7,'k2','R',.0),
 (11,'s1','B',0),(12,33,'B'),(13,'g2','C',.1),(14,'g6^','C',.1),
 (15,'g4','C',1.0),(16,202,'B'),(17,31,'R'),(18,'s3','B',.9),(19,182,'B'),(20,'o3','C',.7),(21,46,'R'),(21.5,79,'B'),(22,195,'C'),(22.5,29,'B'),
 (26,'g9','C',.8),
 (33,'c4','C',.5),(34,'g7','C',.0),(35.5,155,'C'),(36.5,'mp','B',0),(37,'a2','B',1.0),(38,93,'B'),(39,'s2','R',.1),(40,'o4','C',.1),(41,'a5','B',.8),(42,95,'C'),(43,'s5','B',.1),(44,118,'C'),
 (45,'s6','B',.1),(45.5,1,'B'),(46,199,'R'),(46.5,'g3','C',.7),(47,163,'B'),(47.25,198,'R'),(47.5,34,'C'),(47.75,156,'B'),
 (59,'o1','C',.05),(60,25,'C'),(62,45,'B'),(63,100,'B'),(64,183,'B'),(65,116,'C'),(66,41,'B'),(67,109,'R'),(68,205,'B'),
 (72,'g0','C',.1),(73,26,'R'),(74,180,'B'),(75,'o5','C',.7),(76,17,'R'),
 (77,15,'B'),(77.5,92,'C'),(78,105,'R'),(78.5,18,'B'),(79,143,'B'),(79.5,3,'B'),(80,9,'R'),(80.5,191,'B'),(81,'o2','C',.4),(81.5,189,'B')]
COV2=[(27,'shape'),(27.5,'boss'),(28,'wisdom'),(28.5,'goose3')];VI=I+'12_Instagram-Vinyl/'
ends=sorted([s[0] for s in SH]+[8,23,27,48,69,82])
def shot(b,f):
    s=[q for q in SH if q[0]<=b+1e-6][-1];b0=s[0];e=next(x for x in ends if x>b0+1e-6);hi=HI[s[2]]
    return (ph(s[1],b,b0,e-b0,hi,f) if isinstance(s[1],int) else cl(s[1],b,b0,hi,s[3])),s
def word(im,k,t,j,cc=WHITE,wd=900,cy=.80,y=1330):
    return ink(dark(im,y,.08),typ('z'+k,[t],w=wd,cy=cy)[j%3],cc)
def tag(im,t,s,red=True,ang=-3,y=1570):return sticker(im,t,64,y,ang,s,*((RED,WHITE) if red else (WHITE,INK)))
def base(b,f):
    j=f//3;f_[0]=f;trim()
    if b<0:b=0
    if b<4:
        im,s=shot(b,f);i=int(b);return word(im,'a%d'%i,['NEW','WEBSITE.','SAME','ATTITUDE.'][i],j,[WHITE,WHITE,WHITE,RED][i],[700,980,860,980][i],.79),0
    if b<8:
        im,s=shot(b,f);i=int(b-4);im=word(im,'b%d'%i,['WE TORE','THE OLD','ONE','DOWN.'][i],j,RED if i==3 and s[2]!='R' else WHITE,[900,900,520,900][i])
        if b>7.5:
            e=int((b-7.5)/.5*6)/5;r=np.random.default_rng(9);y=0;out=im.copy()
            while y<H:
                h=int(r.integers(30,170));out[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,1)*620*e),1);y+=h
            im=out
        return im,0
    if b<11:
        im=page('dach',(b-8)*B);return sticker(im,'SUBVRSV.DE',54,1470,4,104,INK) if .4<=b-8<1 else im,1
    if b<13:
        im,s=shot(b,f);im=word(im,'sv','SUBVERSIV*REC.',j,WHITE if b<12 else RED,1000,.76,1400);return sticker(im,'THE ARCHIVE',60,1640,-3,92,WHITE,INK) if b>=12 else im,0
    if b<15:   # the claim
        im,s=shot(b,f);im=dark(im,1330 if b<14 else 1500,.07)
        for q,(t,x0) in enumerate((('SUBCULTURE',13),('SINCE 1998.',14))):
            if b>=x0:ink(im,typ('h%d'%q,[t],w=960,cy=[.745,.865][q])[(j+q)%3],RED if q else WHITE)
        return im,0
    if b<23:
        im,s=shot(b,f);return tag(im,'REAL PEOPLE',150,s[2]!='R'),0
    if b<26:return page('rel',(b-23)*B),1
    if b<27:return tag(shot(b,f)[0],'REAL RECORDS',140,True,3),0
    if b<29:
        b0,n=at(COV2,b);q,x=CP[n];return tag(m.dirty(still(cp(q),x,.5,.54,b,b0,.5),f),'REAL RECORDS',140,True,3),0
    if b<30:return tag(m.dirty(still(VI+'08-tapes.webp',.42,.52,.52,b,29,1),f),'REAL RECORDS',140,True,3),0
    if b<33:return page('artists',(b-30)*B),1
    if b<45:
        im,s=shot(b,f);return tag(im,'REAL MACHINES',138,s[2]=='B',3),0
    if b<48:return shot(b,f)[0],0
    # ---- STOICH
    if b<51:
        im=cl('k4',b,48,DR,0);im=np.clip(im*.55,0,255).astype(np.uint8);m.logo(im,900,790)
        if b>=49:sticker(im,'DRUNKEN CHILD',90,1290,-3,120)
        if b>=50:sticker(im,'+ XNDL',620,1430,3,120,WHITE,INK)
        return im,0
    if b<53:return tag(m.dirty(still(VI+'07-07.webp',.44,.48,.54,b,51,2,.14),f),'GREEN VINYL',140,True,3),0
    if b<54:return m.dirty(still(VI+'03-03.webp',.50,.50,.54,b,53,1),f),0
    if b<59:return page('stoich',(b-54)*B),1
    if b<60:return shot(b,f)[0],0
    # ---- XNDL
    if b<69:
        im,s=shot(b,f)
        if b<62:return xlogo(dark(im,1330,.25),900,1420,RED if b<61 else WHITE,j),0
        if b>=66:
            im=dark(im,1300,.07)
            for q,t in enumerate(BIO):
                if b>=66+q:ink(im,typ('m%d'%q,[t],w=900,cy=[.70,.785,.872][q])[(j+q)%3],RED if q==2 else WHITE)
        return im,0
    if b<72:return page('xndl',(b-69)*B),1
    if b<73:return shot(b,f)[0],0
    if b<77:
        im,s=shot(b,f);i=int(b-73);return word(im,'n%d'%i,['NOISE FOR','THE EYES,','PICTURES FOR','THE EARS.'][i],j,WHITE,[900,900,980,900][i]),0
    if b<82:return shot(b,f)[0],0
    im=cl('k4',b,82,BONE,1.4);im=np.clip(im*.24,0,255).astype(np.uint8);ink(im,typ('e1',['SUBVRSV.DE'],w=960,cy=.44)[j%3],RED)
    if b>=83:ink(im,typ('e2c',['XNDL.DE'],w=700,cy=.575)[j%3],WHITE)
    if b>=84:
        
        if 'e3' not in m._s:m._s['e3']=[[rough(c.block([t],w=wd,cy=cy),i,.06) for i in range(3)] for t,wd,cy in(('SUBCULTURE',560,.690),('SINCE 1998',560,.763))]
        ink(im,m._s['e3'][0][j%3],WHITE);ink(im,m._s['e3'][1][j%3],RED)
        if 'cr2' not in m._s:
            p=c.Image.new('L',(W,H));d=c.ImageDraw.Draw(p);ft=c.font('cousine',34)
            for y,q in((1610,'MUSIC: XNDL - BEAST FROM THE EAST'),):d.text(((W-d.textlength(q,font=ft))/2,y),q,font=ft,fill=255)
            m._s['cr2']=np.array(p)
        ink(im,m._s['cr2'],WHITE)
    return im,0
CU=sorted(set([s[0] for s in SH]+[8,23,27,27.5,28,28.5,29,30,33,48,49,50,51,53,54,61,69,82,83,84]))
w.base=base;w.cuts=lambda:CU;w.DROP=(8,48,60)
if __name__=='__main__':
    if A[1]=='s':
        os.makedirs('sr',exist_ok=True)
        for x in A[2:]:cv2.imwrite('sr/%05.2f.jpg'%float(x),w.frame(int(round((float(x)*B+.2)*30))),[1,88])
    else:
        a,z,o=int(A[2]),int(A[3]),A[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):p.stdin.write(cv2.cvtColor(w.frame(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(o+'.tmp.mp4',o)
