#!/bin/zsh
cd /private/tmp/claude-501/s/203370613590/scratchpad/caza
i=0
while IFS= read -r h; do
  i=$((i+1)); q=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$h")
  [ -s "g$i.json" ] && continue
  python3 ~/PrepCourse-Henry/OUTPUTS/scripts-vsl/biblioteca_cdp.py "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&is_targeted_country=false&media_type=video&search_type=keyword_exact_phrase&q=%22$q%22" "g$i.json" 18 > "g$i.log" 2>&1
  echo "$i|$h|$(tail -1 g$i.log)"
done < huellas2.txt
echo FIN
