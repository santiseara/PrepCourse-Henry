import re,os,json
O=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/'); T=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8').read()
J=rd(O+'2026-12-23-ads-vidas-pasadas-JP.md')
P=re.split(r'(?m)^(==== VP-JP-\d+.*====)$',J); out=['ADS VIDAS PASADAS COREA · 27/12/2026\nRéplica de los 10 de la tanda japonesa (6 videos + 4 fotos), con los mismos avatares. Botón de Meta «더 알아보기» (sin verificar en la cuenta). Test: «전생 테스트». Texto coreano = el que se grabó.\nEl español es el texto base; el coreano adapta detalles (parentescos, lugares).\n']
for i in range(1,len(P),2):
    h,b=P[i].replace('VP-JP','VP-KR'),P[i+1]; n=int(re.search(r'KR-(\d+)',h).group(1))
    m=re.search(r'(?m)^ESPAÑOL.*$',b); 
    if n<=6:
        assert m,(n,b[:200]); es=b[m.start():]
        if n==3: ko='\n\n'.join(('[Mujer] ' if q.lower()=='s' else '[Entrevistador] ')+t for q,t in json.load(open(T+'/ads/voz/v3_turnos.json')))
        else: ko=rd(f'{T}/ads/voz/v{n}.txt').strip()
        k=es.find('VP-JP-07'); es=es if k<0 else es[:es.rfind('\n\n',0,k)]
        out.append(f'\n{h}\n\n한국어\n\n{ko}\n\n{es.strip()}\n')
out.append('''
==== FOTOS ====

VP-KR-07 (diario): 전생의 나는, 누구였을까? / 전생에 내가 누구였는지 알아보세요. / 무료로 테스트하기
  ¿Quién fui en mi vida pasada? / Averiguá quién fuiste / Hacé el test gratis
VP-KR-08 (meses): 몇 월에 태어나셨나요? / 전생의 내가 누구였는지 알 수 있습니다. / 무료로 테스트하기
  ¿En qué mes naciste? / Vas a saber quién fuiste en tu vida pasada / Hacé el test gratis
VP-KR-09 (afiche): 전생의 당신은, 누구였을까요? / 또 다른 삶의 나를 만나 보세요. / 무료로 테스트하기
  ¿Quién fuiste en tu vida pasada? / Encontrate con vos en otra vida / Hacé el test gratis
VP-KR-10 (rueda): 태어난 달로 보는 전생의 나는 누구?
  Según el mes en que naciste: ¿quién fuiste?
''')
open(O+'2026-12-27-ads-vidas-pasadas-KR.md','w').write('\n'.join(out))
V=rd(O+'2026-12-23-guion-vsl-vidas-pasadas-JP.md'); m=re.search(r'(?m)^==== ESPAÑOL.*$',V); assert m
open(O+'2026-12-27-guion-vsl-vidas-pasadas-KR.md','w').write('GUION VSL · VIDAS PASADAS COREA · 27/12/2026\nPrecio: 23,900원 (US$ 17,90 en Impul) · tachado 451,000원 · garantía 30 días · 서정훈 (numerólogo) y 셀림 스승님\nLa oferta («이 영상 아래에 버튼이 있습니다» o equivalente) arranca a los 874,7 s (14:34). Números en palabras para la voz.\n\n==== COREANO (el texto que se grabó) ====\n\n'+rd(T+'/vsl/voz/vsl.txt').strip()+'\n\n'+V[m.start():])
D='''# Descripción de los anuncios — Vidas Pasadas KR (당신의 전생) — 27/12/2026
(Traducción fiel del molde fijo de WIKI/vidas-pasadas.md. Botón de Meta: «더 알아보기».)

Título:

```
나의 전생 지도 받기
```
(¡Conseguí tu mapa!)

## Coreano (para pegar)

```
🔮 당신의 생년월일에는 3개의 숫자가 숨어 있습니다. 두 개는 한눈에 보입니다. 세 번째 숫자인 ‘카르마 수’는 전생의 당신이 누구였는지, 어떤 매듭짓지 못한 일을 안고 태어났는지를 보여 줍니다.

수비학자 서정훈이 만든 2분이 채 안 걸리는 테스트가 생년월일과 이름으로 계산해 드립니다.

✅ 전생의 당신은 누구였고, 어떤 이름이었는지
✅ 돈이나 사랑에서 지금도 자꾸 되풀이되는, 청산되지 않은 빚
✅ 당신의 카르마 수와 그 빚을 청산하는 방법

🎁 ‘전생 지도’ + 선물 3가지 포함, 30일 환불 보장.

👉 ‘더 알아보기’ 버튼을 누르고 무료로 테스트해 보세요.
```

## Español (voseo, para entender)
'''
S=rd(O+'2026-12-23-descripcion-ads-vidas-pasadas-JP.md'); es=S[S.index('🔮 Tu fecha'):].replace('瀬川宗一','서정훈')
open(O+'2026-12-27-descripcion-ads-vidas-pasadas-KR.md','w').write(D+'\n'+es)
for f in ('ads','guion-vsl','descripcion-ads'):
    t=rd(O+f'2026-12-27-{f}-vidas-pasadas-KR.md'); print(f,len(t),'japonés:',re.findall('[ぁ-んァ-ヶ]+',t)[:5])
