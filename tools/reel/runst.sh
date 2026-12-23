cd /home/claude/clip; rm -f a1.mp4 a2.mp4
python3 cutst.py 0 676 a1.mp4 & python3 cutst.py 676 1353 a2.mp4 & wait
printf 'file a1.mp4\nfile a2.mp4\n' > ls.txt
O="out/STOICH New Tracks Reel"
ffmpeg -v error -y -f concat -safe 0 -i ls.txt -ss 244.11 -t 45.1 -i /mnt/user-data/uploads/STOICH-operation_weirdo_externded_final_inst.wav -map 0:v -map 1:a -af "volume=-3dB,afade=t=in:d=0.1,afade=t=out:st=44.3:d=0.8" -c:v libx264 -preset medium -crf 21 -maxrate 7500k -bufsize 15M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$O.mp4"
ffmpeg -v error -y -i "$O.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -crf 30 -maxrate 900k -bufsize 1800k -c:a aac -b:a 96k -movflags +faststart "$O Vorschau.mp4"
echo FERTIG
