#!/bin/zsh
# uso: generar_api.sh <carpeta voz> b2 b3 ...   (bloques enteros, gemini-3.8-flash-tts, Orus, sin estilo)
set -a; source ~/.config/herrero/gemini.env; set +a
cd "$1"; shift
for b in "$@"; do
  [ -s "$b.wav" ] && continue
  for k in 1 2 3; do
    TTS_MODEL=gemini-3.8-flash-tts TTS_VOICE=Orus TTS_TIMEOUT=600 python3 /Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/tts_gemini.py "$b.txt" "$b.wav" && break
    rc=$?; echo "fallo $b rc=$rc"; [ $rc = 2 ] && { echo CUOTA_DIA; exit 2; }; sleep 40
  done
done
echo TERMINADO
