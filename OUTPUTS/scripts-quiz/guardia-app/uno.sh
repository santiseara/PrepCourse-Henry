#!/bin/zsh
# uno.sh <lang> <tienda> : controla, une, arma, prueba y deja html + PDF en .subida/guardia
cd ${0:a:h}; export TMPD=/private/tmp/claude-501/s/071665632479/scratchpad/t; O=/Users/santiagoseara/PrepCourse-Henry/.subida/guardia
python3 i18n.py check $1 | tail -${3:-1}; python3 i18n.py merge $1 && python3 build.py $2 && cp out/$2.html $O/
python3 test.py $2 | cut -c1-1500 & python3 pdf.py $2 $TMPD/pdf 2 3 4 5 6 > /dev/null & wait
for k in 2 3 4 5 6; do cp $TMPD/pdf/$2-$k.pdf $O/; done; ls -l $O | grep $2 | awk '{print $5,$9}'
