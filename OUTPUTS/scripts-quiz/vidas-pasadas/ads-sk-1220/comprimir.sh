#!/bin/bash
# comprime los ads 1-6 a ~9,3 MB para Drive
A=~/PrepCourse-Henry/.subida/vp-sk-1220/anuncios; cd ~/Desktop/"Vidas Pasadas"/eslovaco/anuncios
for n in "$@"; do f=$(ls VP-SK-0$n*.mp4); [ -f "$A/$f" ] && continue
 if [ $(stat -f %z "$f") -lt 9600000 ]; then cp "$f" "$A/$f"; else
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); b=$(python3 -c "print(int(9.3e6*8/$d-135000))"); L=/private/tmp/claude-501/s/850497655323/scratchpad/p$n
 ffmpeg -v error -y -i "$f" -c:v libx264 -preset slow -b:v $b -pass 1 -passlogfile $L -an -f mp4 /dev/null && ffmpeg -v error -y -i "$f" -c:v libx264 -preset slow -b:v $b -pass 2 -passlogfile $L -c:a aac -b:a 128k -movflags +faststart "$A/$f"; fi
 ls -la "$A/$f"; done
