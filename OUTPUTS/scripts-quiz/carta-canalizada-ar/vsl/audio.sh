F=~/bin/ffmpeg   # voz + música original (baja sola cuando habla), -14 LUFS
$F -v error -y -i voz.wav -stream_loop 1 -i musica.wav -filter_complex "[0:a]aresample=48000,highpass=f=70,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,asplit[v][k];[1:a]aresample=48000,volume=1.3,atrim=0:321.93[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[d];[v][d]amix=inputs=2:normalize=0,afade=t=out:st=320.4:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" -t 321.93 -ac 2 mezcla.wav
$F -i mezcla.wav -af ebur128 -f null - 2>&1 | grep -E "I:|Peak" | tail -2
$F -i musica.wav -af volumedetect -f null - 2>&1 | grep mean
