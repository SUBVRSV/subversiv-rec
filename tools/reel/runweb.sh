cd /home/claude/clip; rm -f v0.mp4 v1.mp4 vA.mp4 vB.mp4 v2.mp4 run.log
(python3 cutweb.py render A 0 700 v0.mp4; python3 cutweb.py render A 1326 1506 vA.mp4; python3 cutweb.py render B 1326 1506 vB.mp4) &
(python3 cutweb.py render A 700 1326 v1.mp4; python3 cutweb.py render A 1506 1766 v2.mp4) &
wait
D=58.866667
G=$(ffmpeg -hide_banner -ss 15.97 -t $D -i beast/b.mp3 -af loudnorm=I=-13.5:TP=-1.0:print_format=json -f null - 2>&1 | python3 -c "import sys,json;s=sys.stdin.read();d=json.loads(s[s.rindex('{'):]);print('measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s'%(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh']))")
ffmpeg -v error -y -ss 15.97 -t $D -i beast/b.mp3 -af "loudnorm=I=-13.5:TP=-1.0:$G:linear=true,afade=t=in:d=0.12,afade=t=out:st=57.9:d=0.95" -ar 48000 beast/mix.wav
for V in A B; do printf "file v0.mp4\nfile v1.mp4\nfile v%s.mp4\nfile v2.mp4\n" $V > lw$V.txt
N=$([ $V = A ] && echo "Relaunch Reel A STOICH-Stil" || echo "Relaunch Reel B Film noir")
ffmpeg -v error -y -f concat -safe 0 -i lw$V.txt -i beast/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "out/$N.mp4"
ffmpeg -v error -y -i "out/$N.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -b:v 780k -maxrate 1100k -bufsize 2M -c:a aac -b:a 128k -movflags +faststart "out/$N Vorschau.mp4"
done; echo FERTIG >> run.log
