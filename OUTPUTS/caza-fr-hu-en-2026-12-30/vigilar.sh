for i in $(seq 1 25); do
  rm -f raw/ctl1.json; r=$(python3 barrer.py ctl.tsv 9584 1 | head -1); echo "$(date +%H:%M) $r"
  case "$r" in *"total 0|"*|*"total ?"*|*ERR*|"") sleep 720;; *) echo DESTRABADA; python3 -u barrer.py p2.tsv 9585 5 > p2.log 2>&1; cat p2.log; exit 0;; esac
done; echo SIGUE FRENADA
