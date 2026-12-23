cd /home/claude/clip; rm -f r0.mp4 r1.mp4 run2.log
python3 cutreal.py render 0 900 r0.mp4 & python3 cutreal.py render 900 1766 r1.mp4 & wait
printf "file r0.mp4\nfile r1.mp4\n" > lr.txt; N="Relaunch Reel REAL PEOPLE"
ffmpeg -v error -y -f concat -safe 0 -i lr.txt -i beast/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "out/$N.mp4"
ffmpeg -v error -y -i "out/$N.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -b:v 760k -maxrate 1050k -bufsize 2M -c:a aac -b:a 128k -movflags +faststart "out/$N Vorschau.mp4"
echo FERTIG > run2.log
