# -*- coding: utf-8 -*-
# genera vp_ko.json (app de Vidas Pasadas en coreano)
import json,os,re
D=os.path.dirname(os.path.abspath(__file__))+'/'; S=json.load(open(D+'fuente_vp_es.json'))
L={"back":"뒤로","hello":"안녕하세요, 서정훈입니다","your_purchase":"구매하신 상품","purchase_text":"지금 보고 계신 것이 <b>구매하신 상품</b>입니다. 전생 지도와 카르마 청산 의식, 그리고 선물이 모두 이 안에 들어 있습니다. 우편이나 택배로 도착하는 것은 없습니다.","chip1":"100% 디지털","chip2":"휴대폰으로 읽기","chip3":"평생 소장","btn_main":"내 지도 열기","btn_save":"휴대폰에 저장하기","hero_kicker":"당신의 카르마 기록","hero_title":"지도가 준비되었습니다","hero_btn":"읽기 시작하기","plan_kicker":"내 지도 · 한 걸음씩","day_short":"파트","plan_continue":"파트 {n} 이어서 읽기","plan_start":"서정훈의 편지부터 읽기","all_about":"","extras_kicker":"함께 보면 좋은 것","extras_title":"다른 빚도 청산하고 싶을 때","extras_sub":"한 걸음 더 나아가고 싶은 분을 위해.","gifts_title":"당신을 위한 선물","gifts_sub":"필요할 때 언제든지","nav_home":"홈","nav_plan":"내 지도","nav_gifts":"선물","nav_shop":"상점","nav_help":"도움말","of_done":"/ {n} 읽음","day":"파트","read_first":"먼저 읽어 주세요","read_of":"{a} / {b} 읽음","chapter":"장","save_pdf":"PDF로 저장하기","shop_title":"서정훈의 상점","shop_sub":"모두 한 번만 결제하시면 이메일로 보내 드립니다.","done":"읽음","mark_done":"읽음으로 표시","next":"다음","sheet_q":"내 지도에 더하시겠어요?","one_payment":"한 번만 결제하시면 됩니다. 이메일로 보내 드립니다.","buy":"지금 구매하기","secure":"안전 결제 · 30일 환불 보장","already":"이미 구매하셨나요? 결제할 때 쓰신 이메일의 받은편지함을 확인해 주세요.","no_thanks":"괜찮습니다","listen":"오늘 밤 잠자리에 누워, 이어폰을 끼고 불을 끈 채로 들어 보세요.","audio_title":"음성 듣기"}
I=[
["구매하신 상품","무엇을 구매했고 어디에 있는지","""<div class="ra"><p class="lead">구매하신 것은 모두 이 앱 안에 있습니다. 링크를 저장해 두면 언제든 다시 들어올 수 있습니다. 평생 당신의 것입니다.</p><h3>이 안에 들어 있는 것</h3><ul class="ck"><li><b>전생 지도</b>: 세 개의 숫자를 찾는 법, 아홉 개의 기록(누구였는지, 어떤 이름으로 불렸는지, 어떤 빚이 남았는지, 그것이 지금 어디에서 나타나는지), 그리고 청산 이후의 길.</li><li><b>카르마 청산 의식</b>: 세 단계를 하나씩 설명해 드립니다.</li><li>‘선물’ 탭에 있는 <b>세 가지 선물</b>.</li></ul><div class="box"><b>꼭 알아 두세요</b>이 상품은 100% 디지털입니다. 우편이나 택배로 도착하는 것은 없습니다. 지금 여기 보이는 것이 구매하신 상품입니다.</div></div>"""],
["어디서부터 시작할까요","서정훈이 권하는 순서","""<div class="ra"><p class="lead">오늘 다 읽으실 필요는 없습니다. 이 순서대로, 편한 속도로 읽어 가세요.</p><ul><li><b>오늘:</b> 서정훈의 편지를 읽고 세 개의 숫자를 찾습니다(지도의 1단계).</li><li><b>그다음:</b> 아홉 개의 기록에서 내 카르마 수를 찾아 그 기록만 천천히 읽습니다.</li><li><b>오늘 밤:</b> ‘선물’ 탭에 있는 ‘오늘 밤의 평온’을 듣습니다.</li><li><b>앞으로 며칠:</b> 나타나는 징표를 적어 둡니다. 징표 일기는 지도 맨 뒤에 있습니다.</li></ul><div class="box"><b>한 가지 조언</b>읽다가 마음이 움직인 대목을 소중히 여기세요. 어떤 이름이나 장면이 낯설지 않다면, 거기에는 이유가 있습니다.</div></div>"""],
["휴대폰에 앱 저장하기","한 번만 눌러 바로 열 수 있게","""<div class="ra"><p class="lead">일반 앱처럼 저장해 두면 이메일을 찾지 않아도 언제든 바로 열 수 있습니다.</p><h3>아이폰(Safari)</h3><ul><li>공유 버튼(네모에서 위쪽 화살표가 나온 모양)을 누릅니다.</li><li>‘홈 화면에 추가’를 선택합니다.</li><li>‘추가’를 누릅니다.</li></ul><h3>안드로이드(Chrome)</h3><ul><li>오른쪽 위의 점 세 개를 누릅니다.</li><li>‘홈 화면에 추가’ 또는 ‘앱 설치’를 선택합니다.</li><li>확인을 누릅니다.</li></ul><p>다 되었습니다. 휴대폰에 생긴 아이콘을 누르면 내 지도가 바로 열립니다.</p></div>"""]]
H=[
["자주 묻는 질문","","""<div class="ra"><h3>집으로 무언가 배송되나요?</h3><p>아니요. 100% 디지털 상품이라 모든 것이 이 앱 안에 있습니다.</p><h3>내 카르마 수는 어떻게 찾나요?</h3><p>지도의 1단계에 설명되어 있습니다. 필요한 것은 생년월일과 이름입니다. 전생 테스트에 입력하신 것과 같습니다.</p><h3>내 기록이 나와 맞지 않는 것 같아요. 어떻게 하나요?</h3><p>차분하게 다시 계산해 보세요. 덧셈이 하나만 틀려도 숫자가 달라집니다. 결과가 같다면 ‘지금 어디에서 나타나는가’를 다시 읽어 보세요. 대개는 거기에서 보이기 시작합니다.</p><h3>언제쯤 달라진 것을 느끼나요?</h3><p>속도는 사람마다 다릅니다. 지도 뒤쪽의 ‘청산, 그 후’를 읽고, 사소해 보이는 것이라도 달라진 점을 모두 적어 두세요.</p><h3>상점에서 산 것은 어디에 있나요?</h3><p>결제할 때 쓰신 이메일로 보내 드립니다. 보이지 않으면 스팸함과 프로모션함도 확인해 주세요.</p><h3>환불받을 수 있나요?</h3><p>네. 30일 환불 보장이 있습니다. 구매 확인 메일에 답장해 주시면 이유를 묻지 않고 돌려드립니다.</p></div>"""],
["더 읽기 전에","","""<div class="ra"><p>이 내용은 영적인 안내와 즐거움을 위한 것입니다. 의료·심리·법률·재정 전문가의 조언을 대신하지 않으며, 결과를 약속하지 않습니다.</p><div class="box"><b>힘든 상황에 있다면</b>위험한 상황이라면 112나 119에 전화하세요. 마음이 너무 힘들 때는 자살예방 상담전화 109에 연락하거나 전문가에게 도움을 청하세요.</div></div>"""]]
mk=lambda X:[{'t':a,'s':b,'h':c} for a,b,c in X]
O={'L':L,'mods':{'start':{'t':'여기서 시작하세요','s':'2분','items':mk(I)},'help':{'t':'도움말','s':'자주 묻는 질문','items':mk(H)}}}
assert list(L)==list(S['L']),set(L)^set(S['L'])
for k in L: assert re.findall(r'\{\w\}|<[^>]+>',L[k])==re.findall(r'\{\w\}|<[^>]+>',S['L'][k]),k
assert list(O['mods'])==list(S['mods'])
for k in O['mods']:
    a,b=O['mods'][k]['items'],S['mods'][k]['items']; assert len(a)==len(b)
    for x,y in zip(a,b):
        ta,tb=[re.findall(r'<[^>]+>',z['h']) for z in (x,y)]
        assert list(x)==list(y) and ta==tb and bool(x['s'])==bool(y['s']),(k,x['t'],len(ta),len(tb))
t=json.dumps(O,ensure_ascii=False); assert '{{' not in t and not re.search('[\u3040-\u30ff\u4e00-\u9fff]',t)
json.dump(O,open(D+'vp_ko.json','w'),ensure_ascii=False,indent=1); print('ok')
