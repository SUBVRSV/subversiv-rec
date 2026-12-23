cd /home/claude/clip; rm -f d1.mp4 d2.mp4
python3 cutfast.py 0 900 d1.mp4 & python3 cutfast.py 900 1767 d2.mp4 & wait
printf 'file d1.mp4\nfile d2.mp4\n' > ld.txt
O="out/STOICH New Tracks Rap Reel"
ffmpeg -v error -y -f concat -safe 0 -i ld.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$O.mp4"
ffmpeg -v error -y -i "$O.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -crf 31 -maxrate 740k -bufsize 1480k -c:a aac -b:a 96k -movflags +faststart "$O Vorschau.mp4"
ffmpeg -hide_banner -nostats -i "$O.mp4" -af ebur128=peak=true:framelog=quiet -vn -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -v error -y -i "$O.mp4" -vf "fps=2.56,scale=118:-2,tile=22x7" -frames:v 1 /tmp/sheet3.jpg
python3 - <<'P'
import subprocess,numpy as np
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',"/home/claude/clip/out/STOICH New Tracks Rap Reel.mp4",'-vf','scale=27:48,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,1296).astype(float);d=np.abs(np.diff(v,axis=0)).mean(1)
print(len(v),'Takt',[int(np.argmax(d[int((b*.78145+1.1)*30)-4:int((b*.78145+1.1)*30)+5]))-3 for b in (0,1,2,5,8,12,15.5,21,24,43,48,54,60,62,16)])
P
ls -la "$O"*; sha256sum "$PWD/$O Vorschau.mp4"; echo FERTIG
