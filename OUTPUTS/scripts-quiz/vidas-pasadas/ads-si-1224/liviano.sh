D=~/PrepCourse-Henry/.subida/vp-si-1224/drive
cd ~/Desktop/"Vidas Pasadas"/esloveno/anuncios
for f in ${1:-VP-SI-}*.mp4; do d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); br=$(python3 -c "print(int(9.1*8*1024*1024/$d/1000-128))"); [ $br -gt 2500 ] && br=2500
~/bin/ffmpeg -v error -y -i "$f" -c:v libx264 -preset fast -b:v ${br}k -maxrate $((br*3/2))k -bufsize $((br*2))k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$D/$f"; echo "$(stat -f %z "$D/$f") $f"; done; echo FIN
