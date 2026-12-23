cd /home/claude/clip; rm -f q0.mp4 q1.mp4 runotm.log
python3 otm.py render 0 890 q0.mp4 & python3 otm.py render 890 1767 q1.mp4 & wait
printf "file q0.mp4\nfile q1.mp4\n" > lq.txt; N="OTM Reel Offbeat Turntable Mechanics"
ffmpeg -v error -y -f concat -safe 0 -i lq.txt -i otm/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "out/$N.mp4"
ffmpeg -v error -y -i "out/$N.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -b:v 740k -maxrate 1000k -bufsize 2M -c:a aac -b:a 128k -movflags +faststart out/otmv.mp4
echo FERTIG > runotm.log
