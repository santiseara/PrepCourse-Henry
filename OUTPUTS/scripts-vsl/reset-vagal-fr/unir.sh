g=$1; n=$2; T=$(mktemp -d)
printf "file '$PWD/partes/$g-0.mp4'\nfile '$PWD/partes/c-0.mp4'\nfile '$PWD/partes/c-1.mp4'\nfile '$PWD/partes/c-2.mp4'\n" > $T/l.txt
printf "file '$PWD/voz/final_$g.wav'\nfile '$PWD/voz/final_c.wav'\n" > $T/a.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -f concat -safe 0 -i $T/a.txt -map 0:v -map 1:a -vf "setpts=N/30/TB" -r 30 -c:v libx264 -preset fast -crf 21 -threads 3 -pix_fmt yuv420p -g 60 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 160k -movflags +faststart ../vsl/vsl-reset-vagal-fr-$n.mp4 && echo $n ok
