#!/bin/zsh
# copia de ~9,3 MB (2 pasadas) para Drive web. Uso: subir_no.sh 01 02 …
T=~/Desktop/retrato-del-amor/.taller-ko; O=~/PrepCourse-Henry/.subida/retrato-ko-1227; cd ~/Desktop/retrato-del-amor/coreano/anuncios
for n in $@; do for f in RETRATO-KO-$n*.mp4; do
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); b=$(python3 -c "print(int(9.3*8192/$d-100))")
 ffmpeg -nostdin -v error -y -i "$f" -c:v libx264 -preset medium -b:v ${b}k -pass 1 -passlogfile $T/rko$n -an -f null /dev/null
 ffmpeg -nostdin -v error -y -i "$f" -c:v libx264 -preset medium -b:v ${b}k -pass 2 -passlogfile $T/rko$n -c:a aac -b:a 96k -movflags +faststart "$O/$f"
 echo "COPIA $f $(( $(stat -f %z "$O/$f")/1024 )) KB"; done; rm -f $T/rko$n*; done
