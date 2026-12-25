cd /home/claude/clip; rm -f runotm3.log w0.mp4 w1.mp4
python3 otm3.py render 0 2103 w0.mp4 & python3 otm3.py render 2103 4206 w1.mp4 & wait
:
[ -f w0.mp4 ] && [ -f w1.mp4 ] || { echo FEHLER > runotm3.log; exit 1; }
N="OTM conFUSION Long Version"; I=/home/claude/sv/ig/video/confusion-tribute
ffmpeg -v error -y -i w0.mp4 -i w1.mp4 -i otm/m8.wav -filter_complex "[0:v]setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,split=3[v][s][t];[s]scale=540:-2[s1];[t]scale=720:-2[t1]" \
 -map "[v]" -map 2:a -r 30 -c:v libx264 -preset veryfast -crf 22 -maxrate 5200k -bufsize 11M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest ".$N.mp4" \
 -map "[s1]" -map 2:a -r 30 -c:v libx264 -preset fast -b:v 250k -maxrate 380k -bufsize 900k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart -shortest ".v.mp4" \
 -map "[t1]" -map 2:a -r 30 -c:v libx264 -preset veryfast -b:v 1100k -maxrate 1800k -bufsize 3600k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest ".t.mp4" || { echo FEHLER > runotm3.log; exit 1; }
mv ".$N.mp4" "out/$N.mp4"; mv .v.mp4 "out/$N Vorschau.mp4"; mv .t.mp4 $I.mp4
ffmpeg -v error -y -ss 1 -i "out/$N.mp4" -frames:v 1 -vf scale=720:-2 -q:v 3 $I.jpg
echo FERTIG > runotm3.log
