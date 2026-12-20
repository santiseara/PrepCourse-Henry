# sin_salida.py <quiz.txt|index.html> : precio único. Saca la oferta de salida con descuento (Santiago, 19/12/2026).
import re,sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
def corta(ini,fin,nuevo):
    global s
    assert s.count(ini)==1,ini; i=s.index(ini); j=s.index(fin,i); s=s[:i]+nuevo+s[j:]
s=re.sub(r"\n  CHECKOUT_SALIDA:[^\n]*","",s); s=re.sub(r"\n  PRECIO_SALIDA:[^\n]*","",s)
sub("down:CONFIG.PRECIO_SALIDA,","")
corta("function dsPop(via){","/* _fbp/_fbc","function dsPop(){}\n")
sub("destino(v===P.down?CONFIG.CHECKOUT_SALIDA:CONFIG.CHECKOUT)","destino(CONFIG.CHECKOUT)")
corta("async function saida(){","async function guardado(){","/* sin descuento: precio único */\nasync function saida(){ S.dsVista=1; return guardado(); }\n")
s=s.replace("R$(S.preco||P.front)","R$(P.front)").replace("checkout(S.preco||P.front)","checkout(P.front)")
assert "P.down" not in s and "PRECIO_SALIDA" not in s and "CHECKOUT_SALIDA" not in s
open(p,'w').write(s); print('OK',p,len(s))
