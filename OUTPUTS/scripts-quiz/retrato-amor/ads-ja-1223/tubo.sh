#!/bin/zsh
# de a uno: apretar -> borrar el original de HeyGen (se puede volver a bajar) -> esperar palabras -> montar + sinc -> limpiar build
cd ~/Desktop/retrato-del-amor/.taller-ja
for n in $@; do k=$(printf %02d $n)
 until [ -s heygen/a$k.mp4 -o -s heygen/a${k}_c.mp4 ]; do python3 bajar.py $n >> bajar.log 2>&1; sleep 5; done
 [ -s heygen/a${k}_cortes.json ] || nice python3 apretar.py $n
 [ -s heygen/a${k}_cortes.json ] && rm -f heygen/a$k.mp4
 nice ./uno.sh $n; grep -q "^LISTO" log_$n.txt && rm -f build/a$k/s[0-9]*.mp4 build/a$k/fondo.mp4 build/a$k/consub.mp4 build/a$k/mezcla.wav; df -h /System/Volumes/Data | tail -1 | awk '{print "libre",$4}'
done; echo TUBO-FIN
