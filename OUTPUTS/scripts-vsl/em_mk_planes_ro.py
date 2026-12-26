# -*- coding: utf-8 -*-
"""Planes de tarjetas de los 10 ads de Emergency Medicine en RUMANO (26/12/2026, copia de em_mk_planes_da.py).
'desde'/'hasta' son palabras del guion rumano (V%02d_ro.txt); #2 = segunda aparicion."""
import json, os
C = lambda d='Nouăzeci', l='plată unică - PDF imediat': {"tipo":"cierre","viejo":"485 lei","nuevo":"99 lei","linea":l,"y":560,"desde":d,"hasta":0}
P = {
"1": {"acentos":["aortă","Stop.","omori.","Întâi","lei,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Medic primar","reloj":"00:06","y":250,"desde":"durere","hasta":"telefon."},
  {"tipo":"triage","rotulo":"SALONUL 3","items":["Bărbat, 68 de ani","Durere în piept care sfâșie","Iradiază în spate"],"y":300,"desde":"Nimeni","hasta":"stânga."},
  {"tipo":"orden","titulo":"ÎN ACEASTĂ ORDINE","filas":[["Întâi pulsul","pulsul"],["Apoi tensiunea","tensiunea"],["Angio-CT, acum","Angio-CT"]],"y":420,"desde":"Întâi","hasta":"acum."},
  {"tipo":"placa","numero":"180","bajada":"de protocoale, câte o pagină","y":640,"desde":"optzeci#2","hasta":"suni."},
  C()]},
"2": {"acentos":["nimeni.","tu.","anafilaxie.","adrenalina.","acum.","șocul.","lei,"],"overlays":[
  {"tipo":"triage","rotulo":"SALONUL 4 - TRIAJ","items":["Urticarie pe tot corpul","Buzele se umflă","Respirația șuieră"],"y":330,"desde":"Urticarie","hasta":"anafilaxie."},
  {"tipo":"orden","titulo":"ORDINEA","filas":[["Adrenalină i.m. în coapsă","Adrenalină i.m."],["Repeți la 5-15 min","Repeți"],["6 ore de observație","6 ore"]],"y":430,"desde":"adrenalina.","hasta":"minimum."},
  {"tipo":"placa","numero":"180","bajada":"de protocoale pentru adulți","y":640,"desde":"optzeci,","hasta":"lucrezi."},
  C()]},
"3": {"acentos":["convulsivează","ordine.","pagină.","roșu.","puțin","lei,"],"overlays":[
  {"tipo":"orden","titulo":"INDICAȚIE","filas":[["Doza de început","Doza"],["Se diluează în ? ml","?"],["În ? minute","?"]],"y":420,"desde":"Cartea","hasta":"noaptea."},
  {"tipo":"mito","mito":"Ai nevoie de mai multă informație","realidad":"Ai nevoie de ordine","y":420,"desde":"nevoie","hasta":"ordine."},
  {"tipo":"orden","titulo":"O PAGINĂ PER PROTOCOL","filas":[["Cum o recunoști","recunoști"],["Ce ceri mai întâi","întâi"],["Ce dai și când","dai"],["Ce nu ai voie, cu roșu","roșu"]],"y":380,"desde":"recunoști.","hasta":"ajutor."},
  C(l="180 de protocoale - PDF imediat")]},
"4": {"acentos":["minute.","secunde.","ordinea","roșu.","lei,"],"overlays":[
  {"tipo":"nota","valor":"20","etiqueta":"de minute cu cartea","y":380,"desde":"Cuprins,","hasta":"minute."},
  {"tipo":"nota","valor":"30","etiqueta":"de secunde cu pagina","y":380,"desde":"deschide","hasta":"secunde."},
  {"tipo":"pagina","titulo":"Durere în piept","reconoces":["Ora 4 dimineața, durere care sfâșie","Iradiază în spate"],
   "gravedad":["Tensiunea la ambele brațe","EKG înainte de orice"],"orden":["Întâi pulsul","Apoi tensiunea","Angio-CT, acum"],
   "nunca":["Fără tromboliză în disecție"],"antes":["A doua troponină","Telefonul dat"],"y":150,"desde":"Așa","hasta":"salon."},
  C(l="180 de protocoale - plată unică")]},
"5": {"acentos":["prima.","potasiul","Calciu.","roșu.","lei,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Medic primar","reloj":"00:08","y":230,"desde":"Trei","hasta":"dimineața."},
  {"tipo":"orden","titulo":"1 - CETOACIDOZA","filas":[["Potasiul înainte de insulină","înainte"],["Potasiul omoară","omoară"]],"y":420,"desde":"Cetoacidoza.","hasta":"glicemia."},
  {"tipo":"orden","titulo":"2 - BPOC","filas":[["Ținta: 88-92","88-92"],["Nu 100","Nu"]],"y":420,"desde":"BPOC","hasta":"intubezi."},
  {"tipo":"orden","titulo":"3 - POTASIU 7","filas":[["Întâi calciu","calciu"],["Apoi în celule","celule"],["Afară din corp, la urmă","urmă"]],"y":420,"desde":"Trei.#2","hasta":"urmă."},
  C(d="nouăzeci#2")]},
"6": {"acentos":["risc.","rău,","omoară.","greșite.","lei,"],"overlays":[
  {"tipo":"mito","mito":"BPOC la 100 % este o victorie","realidad":"Este un risc. Ținta: 88-92","y":400,"desde":"Mit:","hasta":"doi."},
  {"tipo":"mito","mito":"Nu mai șuieră, deci îi e mai bine","realidad":"Un torace mut este mai rău","y":400,"desde":"astmaticul","hasta":"bine.#2"},
  {"tipo":"mito","mito":"Hiponatremia trebuie corectată repede","realidad":"Limita: 8-10 în 24 de ore","y":400,"desde":"hiponatremia","hasta":"ore."},
  {"tipo":"placa","numero":"180","bajada":"de protocoale, câte unul pe pagină","y":640,"desde":"pagină","hasta":"încurcătură."},
  C(d="nouăzeci#2")]},
"7": {"acentos":["Hiperpotasemie.","laboratorului.","Calciu.","roșu,","lei,"],"overlays":[
  {"tipo":"pagina","titulo":"Hiperpotasemie","reconoces":["Slăbiciune, pacient dializat","Bolnav de rinichi, „doar obosit”"],
   "gravedad":["Unde T ascuțite, QRS larg","EKG-ul înaintea laboratorului"],"orden":["Protejezi inima: calciu","Împingi potasiul în celule","Îl scoți din corp"],
   "nunca":["Nu aștepta laboratorul ca să tratezi"],"antes":["EKG de control","Potasiu repetat","Telefonul dat"],"y":150,"desde":"Uite","hasta":"dat."},
  {"tipo":"placa","numero":"180","bajada":"mereu aceeași structură","y":640,"desde":"optzeci.","hasta":"uiți."},
  C()]},
"8": {"acentos":["Patru.","Cinci.","doi.","Unu.","Zece.","lei,"],"overlays":[
  {"tipo":"nota","valor":"4","etiqueta":"manualul","y":420,"desde":"Manualul","hasta":"Patru."},
  {"tipo":"nota","valor":"5","etiqueta":"aplicația de pe telefon","y":420,"desde":"Aplicația","hasta":"Cinci."},
  {"tipo":"nota","valor":"2","etiqueta":"medicul primar la ora 4","y":420,"desde":"mesaj","hasta":"doi."},
  {"tipo":"nota","valor":"1","etiqueta":"Google","y":420,"desde":"Google.","hasta":"Unu."},
  {"tipo":"nota","valor":"10","etiqueta":"zero dubii","y":420,"desde":"Medicină","hasta":"Zece."},
  C(l="180 de protocoale - PDF imediat")]},
"9": {"acentos":["nimic.","infecție","prima.","plângând","lei,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"35 de ani în urgență","reloj":"00:10","y":230,"desde":"Treizeci","hasta":"gardă."},
  {"tipo":"orden","titulo":"CE AȘ FI VRUT SĂ ȘTIU","filas":[["EKG-ul normal nu exclude nimic","nimic"],["Confuzie nouă = infecție","infecție"],["Să știi ce vine primul","primul"]],"y":400,"desde":"Unu.","hasta":"primul."},
  {"tipo":"placa","numero":"180","bajada":"de protocoale, câte o pagină","y":640,"desde":"optzeci","hasta":"ordine."},
  C()]},
"10": {"acentos":["aștepta","bani","cafeaua","unică."],"overlays":[
  {"tipo":"triage","rotulo":"ORA 4 DIMINEAȚA","items":["Pacientul nu poate aștepta","Asistenta așteaptă","Calculezi în minte"],"y":330,"desde":"stai","hasta":"indicația."},
  {"tipo":"orden","titulo":"FĂ SOCOTEALA","filas":[["180 de protocoale","180"],["55 de bani bucata","55 de bani"],["Mai puțin decât o cafea","cafea"]],"y":420,"desde":"optzeci","hasta":"jos."},
  {"tipo":"orden","titulo":"CELE DE LA ORA 4:00","filas":[["Sepsis - Hiperpotasemie","Sepsis"],["Cetoacidoză - AVC","Cetoacidoză"],["Pneumotorax sufocant","Pneumotorax"],["Sarcină ectopică","ectopică"]],"y":420,"desde":"Sepsis.","hasta":"faci."},
  C(d="Plată")]},
}
for v in P.values(): v['acentos'] = [a.strip('.,:;!?') for a in v['acentos']]
AQ = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(AQ+'/em_planes_ro.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
