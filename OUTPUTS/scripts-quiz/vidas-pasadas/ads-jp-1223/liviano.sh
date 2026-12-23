cd ~/Desktop/"Vidas Pasadas"/japones/anuncios; D=~/PrepCourse-Henry/.subida/vp-jp/drive
for f in VP-JP-0*.mp4; do d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); b=$(python3 -c "print(int(9.3*8*1024*1024/$d/1000-110))"); [ $b -gt 2600 ] && b=2600
ffmpeg -nostdin -v error -y -i "$f" -c:v libx264 -preset fast -b:v ${b}k -maxrate $((b*3/2))k -bufsize $((b*2))k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart -threads 4 "$D/$f"; echo "$f $(stat -f %z "$D/$f")"; done; echo FIN
