#!/bin/zsh
# remonta con pool_ko.json y arma la copia de Drive
cd ~/Desktop/retrato-del-amor/.taller-ko
for n in $@; do k=$(printf %02d $n); nice ./uno.sh $n
 grep -q "^LISTO" log_$n.txt && { rm -f build/a$k/s[0-9]*.mp4 build/a$k/fondo.mp4 build/a$k/consub.mp4 build/a$k/mezcla.wav viejos/*KO-$k*; nice ./subir_ko.sh $k; }; done; echo FIN-CARRIL
