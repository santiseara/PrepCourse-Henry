# Le pasa un audio a Gemini y le pide un juicio de acento nativo. Uso: python3 juez.py audio.wav idioma
import base64, json, os, sys, urllib.request, subprocess, tempfile
KEY=os.environ["GEMINI_API_KEY"]; a, lang = sys.argv[1], sys.argv[2]
t=tempfile.mktemp(suffix='.mp3'); subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-ac','1','-b:a','64k',t],check=True)
q=(f"You are a strict native {lang} speaker and dialect coach. Listen to this voice recording in {lang}. "
   "1) Does it sound like a native speaker? Rate nativeness 1-10. 2) Any foreign accent, wrong word stress, robotic or odd pronunciation? "
   "Quote the exact words that sound wrong. 3) Estimated age and gender. 4) Is the language/grammar natural? Be concise and critical.")
body={"contents":[{"parts":[{"text":q},{"inlineData":{"mimeType":"audio/mpeg","data":base64.b64encode(open(t,'rb').read()).decode()}}]}]}
for model in (os.environ.get("JUEZ","gemini-2.5-flash"),"gemini-3.7-flash","gemini-pro-latest","gemini-3.5-flash"):
    try:
        r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={KEY}",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        d=json.load(urllib.request.urlopen(r,timeout=300)); print(model,'→',d["candidates"][0]["content"]["parts"][0]["text"]); break
    except Exception as e: print(model,'falló',e)
