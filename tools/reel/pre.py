# six frames of empty red paper before the first hit, so the kick keeps its attack
import cut,numpy as np
s=cut.scene
cut.scene=lambda t,f:(cut.bgp('red',f),1);cut.CUT=[-9]
import subprocess
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','p0.mp4'],stdin=subprocess.PIPE)
for f in range(6):p.stdin.write(cut.frame(f).tobytes())
p.stdin.close();p.wait()
