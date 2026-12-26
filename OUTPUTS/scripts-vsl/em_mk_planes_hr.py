# -*- coding: utf-8 -*-
"""Planes de tarjetas de los 10 ads de Emergency Medicine en CROATA (26/12/2026, copia de em_mk_planes_ro.py).
'desde'/'hasta' son palabras del guion croata (V%02d_hr.txt); #2 = segunda aparicion."""
import json, os
C = lambda d='Devetnaest', l='jednokratno - PDF odmah': {"tipo":"cierre","viejo":"97 €","nuevo":"19,90 €","linea":l,"y":560,"desde":d,"hasta":0}
P = {
"1": {"acentos":["aorte","Stani.","ubit","Prvo","centi,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Specijalist","reloj":"00:06","y":250,"desde":"Bol","hasta":"telefonu."},
  {"tipo":"triage","rotulo":"SOBA 3","items":["Muškarac, 68 godina","Bol u prsima koja para","Širi se u leđa"],"y":300,"desde":"Nitko","hasta":"lijevo."},
  {"tipo":"orden","titulo":"OVIM REDOSLIJEDOM","filas":[["Prvo puls","puls"],["Zatim tlak","tlak"],["CT angiografija, odmah","CT angiografija"]],"y":420,"desde":"Prvo","hasta":"odmah."},
  {"tipo":"placa","numero":"180","bajada":"protokola, svaki na jednoj stranici","y":640,"desde":"osamdeset#2","hasta":"zoveš."},
  C()]},
"2": {"acentos":["dolazi.","ti.","anafilaksija.","adrenalin.","odmah.","šok.","centi,"],"overlays":[
  {"tipo":"triage","rotulo":"SOBA 4 - TRIJAŽA","items":["Urtikarija po cijelom tijelu","Usne otiču","Disanje zviždi"],"y":330,"desde":"Urtikarija","hasta":"anafilaksija."},
  {"tipo":"orden","titulo":"REDOSLIJED","filas":[["Adrenalin i.m. u bedro","Adrenalin i.m."],["Ponovi za 5-15 min","Ponovi"],["6 sati promatranja","6 sati"]],"y":430,"desde":"adrenalin.","hasta":"najmanje."},
  {"tipo":"placa","numero":"180","bajada":"protokola za odrasle","y":640,"desde":"osamdeset,","hasta":"radiš."},
  C()]},
"3": {"acentos":["konvulzije.","redoslijed.","stranicu.","crvenom","premalo","centi,"],"overlays":[
  {"tipo":"orden","titulo":"NALOG","filas":[["Početna doza","doza"],["Razrijediti u ? ml","?"],["Kroz ? minuta","?"]],"y":420,"desde":"Knjiga","hasta":"ujutro."},
  {"tipo":"mito","mito":"Treba ti više informacija","realidad":"Treba ti redoslijed","y":420,"desde":"treba","hasta":"redoslijed."},
  {"tipo":"orden","titulo":"JEDNA STRANICA PO PROTOKOLU","filas":[["Kako ga prepoznaješ","prepoznaješ"],["Što tražiš prvo","prvo"],["Što daješ i kada","daješ"],["Što ne smiješ, crvenom","crvenom"]],"y":380,"desde":"prepoznaješ.","hasta":"pomoć."},
  C(l="180 protokola - PDF odmah")]},
"4": {"acentos":["minuta.","sekundi.","redoslijed","crvenom","centi,"],"overlays":[
  {"tipo":"nota","valor":"20","etiqueta":"minuta s knjigom","y":380,"desde":"Sadržaj,","hasta":"minuta."},
  {"tipo":"nota","valor":"30","etiqueta":"sekundi sa stranicom","y":380,"desde":"otvara","hasta":"sekundi."},
  {"tipo":"pagina","titulo":"Bol u prsima","reconoces":["4 ujutro, bol koja para","Širi se u leđa"],
   "gravedad":["Tlak na obje ruke","EKG prije svega"],"orden":["Prvo puls","Zatim tlak","CT angiografija, odmah"],
   "nunca":["Bez trombolize kod disekcije"],"antes":["Drugi troponin","Obavljen poziv"],"y":150,"desde":"Ovako","hasta":"sobe."},
  C(l="180 protokola - jednokratno")]},
"5": {"acentos":["prvi.","kalij,","Kalcij.","crvenom","centi,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Specijalist","reloj":"00:08","y":230,"desde":"Tri","hasta":"ujutro."},
  {"tipo":"orden","titulo":"1 - KETOACIDOZA","filas":[["Kalij prije inzulina","prije"],["Kalij ubija","ubija"]],"y":420,"desde":"Ketoacidoza.","hasta":"glukoza."},
  {"tipo":"orden","titulo":"2 - KOPB","filas":[["Cilj: 88-92","88-92"],["Ne 100","Ne"]],"y":420,"desde":"KOPB-om","hasta":"intubiraš."},
  {"tipo":"orden","titulo":"3 - KALIJ 7","filas":[["Prvo kalcij","kalcij"],["Zatim u stanice","stanice"],["Iz tijela, na kraju","kraju"]],"y":420,"desde":"Tri.#2","hasta":"kraju."},
  C()]},
"6": {"acentos":["rizik.","gore,","ubija.","pogrešne.","centi,"],"overlays":[
  {"tipo":"mito","mito":"KOPB na 100 % je pobjeda","realidad":"To je rizik. Cilj: 88-92","y":400,"desde":"Mit:","hasta":"dva."},
  {"tipo":"mito","mito":"Više ne zviždi, bolje mu je","realidad":"Tihi prsni koš je gore","y":400,"desde":"astmatičar","hasta":"bolje.#2"},
  {"tipo":"mito","mito":"Hiponatrijemiju treba brzo ispraviti","realidad":"Granica: 8-10 u 24 sata","y":400,"desde":"hiponatrijemiju","hasta":"sata."},
  {"tipo":"placa","numero":"180","bajada":"protokola, jedan po stranici","y":640,"desde":"stranicu","hasta":"nevolje."},
  C()]},
"7": {"acentos":["Hiperkalijemija.","laboratorija.","Kalcij.","Crvenom,","centi,"],"overlays":[
  {"tipo":"pagina","titulo":"Hiperkalijemija","reconoces":["Slabost, pacijent na dijalizi","Bubrežni bolesnik, „samo umoran”"],
   "gravedad":["Šiljasti T-valovi, širok QRS","EKG prije laboratorija"],"orden":["Zaštitiš srce: kalcij","Ubaciš kalij u stanice","Izbaciš ga iz tijela"],
   "nunca":["Ne čekaj laboratorij za liječenje"],"antes":["Kontrolni EKG","Ponovljeni kalij","Obavljen poziv"],"y":150,"desde":"Evo","hasta":"poziv."},
  {"tipo":"placa","numero":"180","bajada":"uvijek ista struktura","y":640,"desde":"osamdeset.","hasta":"gledati."},
  C()]},
"8": {"acentos":["Četiri.","Pet.","dva.","Jedan.","Deset.","centi,"],"overlays":[
  {"tipo":"nota","valor":"4","etiqueta":"udžbenik","y":420,"desde":"Udžbenik","hasta":"Četiri."},
  {"tipo":"nota","valor":"5","etiqueta":"aplikacija na mobitelu","y":420,"desde":"Aplikacija","hasta":"Pet."},
  {"tipo":"nota","valor":"2","etiqueta":"specijalist u 4 ujutro","y":420,"desde":"Poruka","hasta":"dva."},
  {"tipo":"nota","valor":"1","etiqueta":"Google","y":420,"desde":"Google.","hasta":"Jedan."},
  {"tipo":"nota","valor":"10","etiqueta":"bez nagađanja","y":420,"desde":"Hitna","hasta":"Deset."},
  C(l="180 protokola - PDF odmah")]},
"9": {"acentos":["ništa.","infekcija","prvo.","plaču","centi,"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"35 godina na hitnoj","reloj":"00:10","y":230,"desde":"Trideset","hasta":"dežurstvu."},
  {"tipo":"orden","titulo":"ŠTO SAM ŽELIO ZNATI","filas":[["Normalan EKG ne isključuje ništa","ništa"],["Nova zbunjenost = infekcija","infekcija"],["Znati što ide prvo","prvo"]],"y":400,"desde":"Jedan.","hasta":"prvo."},
  {"tipo":"placa","numero":"180","bajada":"protokola, svaki na jednoj stranici","y":640,"desde":"osamdeset","hasta":"redu."},
  C()]},
"10": {"acentos":["čekati","centi","kave","Jednokratno"],"overlays":[
  {"tipo":"triage","rotulo":"4 UJUTRO","items":["Pacijent ne može čekati","Sestra čeka nalog","Računaš napamet"],"y":330,"desde":"stajati","hasta":"nalog."},
  {"tipo":"orden","titulo":"IZRAČUNAJ","filas":[["180 protokola","180"],["11 centi po protokolu","11 centi"],["Manje od jedne kave","kave"]],"y":420,"desde":"osamdeset","hasta":"prizemlju."},
  {"tipo":"orden","titulo":"ONO ŠTO DOLAZI U 4:00","filas":[["Sepsa - Hiperkalijemija","Sepsa"],["Ketoacidoza - Moždani udar","Ketoacidoza"],["Tenzijski pneumotoraks","pneumotoraks"],["Ektopična trudnoća","Ektopična"]],"y":420,"desde":"Sepsa.","hasta":"rješavaš."},
  C(d="Jednokratno")]},
}
for v in P.values(): v['acentos'] = [a.strip('.,:;!?') for a in v['acentos']]
AQ = os.path.dirname(os.path.abspath(__file__))
json.dump(P, open(AQ+'/em_planes_hr.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
