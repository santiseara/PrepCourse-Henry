#!/bin/zsh
# montar + sinc de un anuncio cuando ya está su transcripción; log propio
n=$1; b=$(printf build/a%02d $n)
until [ -s $b/palabras.json ] || [ -e $b/error ]; do sleep 1; done; sleep 1
{ python3 montar_sl.py $n && python3 sinc.py $n && echo "LISTO $n" || echo "FALLO $n"; } > log_$n.txt 2>&1; tail -3 log_$n.txt
