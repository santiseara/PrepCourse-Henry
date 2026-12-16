# Tapa del regalo 1 (audio) en alemán + mp3 + mp4 con la tapa fija (todo.wav sale de .taller/producto/audio)
import os,subprocess,build_de as b
N='Geschenk 1 - Die Erleichterung der Ersten Nacht'; P=os.path.expanduser('~/Desktop/Vidas Pasadas/aleman'); FF=os.path.expanduser('~/bin/ffmpeg'); S=f'{P}/producto'
b.portada(N,b.tapa('47','Geschenk 1 · Geführte Audioreise','Die Erleichterung<br><i>der Ersten Nacht</i>','Zehn Minuten, um die Schuld loszulassen und zu schlafen'))
W=f'{P}/.taller/producto/audio/todo.wav'
subprocess.run([FF,'-v','error','-y','-i',W,'-af','loudnorm=I=-18:TP=-2','-ar','44100','-ac','1','-b:a','128k',f'{S}/{N}.mp3'],check=True)
subprocess.run([FF,'-v','error','-y','-loop','1','-framerate','1','-i',f'{S}/tapa - {N}.jpg','-i',f'{S}/{N}.mp3','-vf','scale=840:1190,setsar=1','-c:v','libx264','-tune','stillimage','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',f'{S}/{N}.mp4'],check=True)
