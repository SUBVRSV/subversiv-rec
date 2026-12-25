cd /home/claude/clip
A="highpass=f=34:p=2,equalizer=f=95:t=q:w=0.9:g=-1.5,equalizer=f=270:t=q:w=0.8:g=-3.5,equalizer=f=2800:t=q:w=0.8:g=3,equalizer=f=5500:t=q:w=0.9:g=2.5,highshelf=f=8500:g=4.5"
B="highpass=f=34:p=2,lowshelf=f=70:g=-4,equalizer=f=270:t=q:w=0.8:g=-2.5,equalizer=f=3600:t=q:w=0.8:g=2,highshelf=f=8000:g=3.5"
ffmpeg -v error -y -i otm/raw3.wav -filter_complex "[0]asplit[a][b];[a]$A,volume=${1}dB,volume=0:enable='lt(t,72.62)'[x];[b]$B,volume=${2}dB,volume=0:enable='gte(t,72.62)'[y];[x][y]amix=2:normalize=0,aresample=192000,alimiter=limit=0.75:attack=1.5:release=45:level=false,aresample=48000" -c:a pcm_s16le otm/m8.wav
