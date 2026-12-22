# -*- coding: utf-8 -*-
"""Planes de tarjetas de los 10 ads de Emergency Medicine en DANES (21/12/2026, copia de em_mk_planes_it.py).
Mismas tarjetas que la IT, textos en danes; 'desde'/'hasta' son palabras del guion danes (V%02d_da.txt)."""
import json
C = lambda d='niogfyrre', l='engangsbetaling - PDF med det samme': {"tipo":"cierre","viejo":"729 kr","nuevo":"149 kr","linea":l,"y":560,"desde":d,"hasta":0}
P = {
"1": {"acentos":["aortadissektion","Stop.","ihjel.","Først","firs","niogfyrre"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Bagvagt","reloj":"00:06","y":250,"desde":"Brystsmerter,","hasta":"røret."},
  {"tipo":"triage","rotulo":"STUE 3","items":["Mand, 68 år","Rivende brystsmerter","Stråler ud i ryggen"],"y":300,"desde":"Ingen","hasta":"venstre."},
  {"tipo":"orden","titulo":"I DENNE RÆKKEFØLGE","filas":[["Først pulsen","pulsen"],["Så blodtrykket","blodtrykket"],["CT-angiografi nu","CT-angiografi"]],"y":420,"desde":"Først","hasta":"nu."},
  {"tipo":"placa","numero":"180","bajada":"protokoller, én side hver","y":640,"desde":"protokoller","hasta":"ringer."},
  C()]},
"2": {"acentos":["ingen.","kun","anafylaksi.","adrenalin.","nu.","shocket.","niogfyrre"],"overlays":[
  {"tipo":"triage","rotulo":"STUE 4 - TRIAGE","items":["Nældefeber over det hele","Læberne hæver","Vejrtrækningen piber"],"y":330,"desde":"Nældefeber","hasta":"anafylaksi."},
  {"tipo":"orden","titulo":"RÆKKEFØLGEN","filas":[["Adrenalin IM i låret","Adrenalin IM"],["Gentag efter 5-15 min","Gentag"],["Observation i 6 timer","6 timer"]],"y":430,"desde":"adrenalin.","hasta":"mindst."},
  {"tipo":"placa","numero":"180","bajada":"protokoller til voksne","y":640,"desde":"firs,","hasta":"det."},
  C()]},
"3": {"acentos":["krampe.","rækkefølgen.","side.","rødt.","lidt","niogfyrre"],"overlays":[
  {"tipo":"orden","titulo":"ORDINATION","filas":[["Startdosis","Startdosis"],["Fortyndes i ? ml","?"],["Over ? minutter","?"]],"y":420,"desde":"Bogen","hasta":"natten."},
  {"tipo":"mito","mito":"Du har brug for mere information","realidad":"Du har brug for rækkefølgen","y":420,"desde":"brug","hasta":"rækkefølgen."},
  {"tipo":"orden","titulo":"ÉN SIDE PER PROTOKOL","filas":[["Sådan genkender du den","genkender"],["Hvad du bestiller først","først"],["Hvad du giver og hvornår","giver"],["Hvad du ikke må, med rødt","rødt"]],"y":380,"desde":"genkender","hasta":"hjælp."},
  C(l="180 protokoller - PDF med det samme")]},
"4": {"acentos":["minutter.","sekunder.","rækkefølgen","rødt.","niogfyrre"],"overlays":[
  {"tipo":"nota","valor":"20","etiqueta":"minutter med bogen","y":380,"desde":"Indholdsfortegnelse,","hasta":"minutter."},
  {"tipo":"nota","valor":"30","etiqueta":"sekunder med siden","y":380,"desde":"åbner","hasta":"sekunder."},
  {"tipo":"pagina","titulo":"Brystsmerter","reconoces":["Kl. 4 om natten, rivende smerte","Stråler ud i ryggen"],
   "gravedad":["Blodtryk på begge arme","EKG før alt andet"],"orden":["Først pulsen","Så blodtrykket","CT-angiografi nu"],
   "nunca":["Ingen trombolyse ved dissektion"],"antes":["Ny troponin","Du har ringet"],"y":150,"desde":"Sådan","hasta":"stuen."},
  C(l="180 protokoller - engangsbetaling")]},
"5": {"acentos":["først.","kaliummet,","tooghalvfems.","Calcium.","rødt.","niogfyrre"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Bagvagt","reloj":"00:08","y":230,"desde":"Tre","hasta":"natten."},
  {"tipo":"orden","titulo":"1 - KETOACIDOSE","filas":[["Kalium før insulin","før"],["Kalium slår ihjel","ihjel"]],"y":420,"desde":"Ketoacidose.","hasta":"blodsukkeret."},
  {"tipo":"orden","titulo":"2 - KOL","filas":[["Mål: 88-92","88-92"],["Ikke 100","Ikke"]],"y":420,"desde":"KOL-patient,","hasta":"ham#2"},
  {"tipo":"orden","titulo":"3 - KALIUM PÅ 7","filas":[["Først calcium","calcium"],["Så ind i cellerne","cellerne"],["Ud af kroppen til sidst","sidst"]],"y":420,"desde":"tre#2","hasta":"sidst."},
  C()]},
"6": {"acentos":["risiko.","værre,","ihjel.","forkerte.","niogfyrre"],"overlays":[
  {"tipo":"mito","mito":"KOL på 100 % er en sejr","realidad":"Det er en risiko. Mål: 88-92","y":400,"desde":"Myte:","hasta":"tooghalvfems."},
  {"tipo":"mito","mito":"Han piber ikke længere, så han har det bedre","realidad":"En stille thorax er værre","y":400,"desde":"astmatikeren","hasta":"bedre.#2"},
  {"tipo":"mito","mito":"Hyponatriæmi skal korrigeres hurtigt","realidad":"Loft: 8-10 på 24 timer","y":400,"desde":"hyponatriæmi","hasta":"timer."},
  {"tipo":"placa","numero":"180","bajada":"protokoller, én per side","y":640,"desde":"side","hasta":"suppedasen."},
  C()]},
"7": {"acentos":["Hyperkaliæmi.","laboratoriet.","Calcium.","rødt,","niogfyrre"],"overlays":[
  {"tipo":"pagina","titulo":"Hyperkaliæmi","reconoces":["Svaghed, dialysepatient","Nyrepatient, »bare træt«"],
   "gravedad":["Spidse T-takker, brede QRS","EKG før laboratoriet"],"orden":["Beskyt hjertet: calcium","Skub kalium ind i cellerne","Få det ud af kroppen"],
   "nunca":["Vent ikke på laboratoriet med at behandle"],"antes":["Kontrol-EKG","Nyt kalium","Du har ringet"],"y":150,"desde":"Her","hasta":"ringet."},
  {"tipo":"placa","numero":"180","bajada":"altid samme opbygning","y":640,"desde":"firs.","hasta":"kigge."},
  C()]},
"8": {"acentos":["Fire.","Fem.","to.","Én.","Ti.","niogfyrre"],"overlays":[
  {"tipo":"nota","valor":"4","etiqueta":"lærebogen","y":420,"desde":"Lærebogen","hasta":"Fire."},
  {"tipo":"nota","valor":"5","etiqueta":"appen på telefonen","y":420,"desde":"Appen","hasta":"Fem."},
  {"tipo":"nota","valor":"2","etiqueta":"bagvagten kl. 4 om natten","y":420,"desde":"besked","hasta":"to."},
  {"tipo":"nota","valor":"1","etiqueta":"Google","y":420,"desde":"Google.","hasta":"Én."},
  {"tipo":"nota","valor":"10","etiqueta":"intet gætværk","y":420,"desde":"Akutmedicin:","hasta":"Ti."},
  C(l="180 protokoller - PDF med det samme")]},
"9": {"acentos":["ingenting.","infektion,","først.","græde","niogfyrre"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"35 år i akutmodtagelsen","reloj":"00:10","y":230,"desde":"Femogtredive","hasta":"vagt."},
  {"tipo":"orden","titulo":"DET, JEG GERNE VILLE HAVE VIDST","filas":[["Normalt EKG udelukker intet","udelukker"],["Ny forvirring = infektion","infektion"],["Vid, hvad der kommer først","først"]],"y":400,"desde":"Én.","hasta":"først."},
  {"tipo":"placa","numero":"180","bajada":"protokoller, én side hver","y":640,"desde":"protokoller,","hasta":"rækkefølge."},
  C()]},
"10": {"acentos":["vente,","øre","kaffen","Engangsbetaling."],"overlays":[
  {"tipo":"triage","rotulo":"KL. 4 OM NATTEN","items":["Patienten kan ikke vente","Sygeplejersken venter","Du regner i hovedet"],"y":330,"desde":"stå","hasta":"ordinationen."},
  {"tipo":"orden","titulo":"REGN SELV EFTER","filas":[["180 protokoller","180"],["83 øre stykket","83 øre"],["Mindre end en kaffe","kaffe"]],"y":420,"desde":"Hundrede","hasta":"nedenunder."},
  {"tipo":"orden","titulo":"DEM KL. 4:00","filas":[["Sepsis - Hyperkaliæmi","Sepsis"],["Ketoacidose - Apopleksi","Ketoacidose"],["Trykpneumothorax","Trykpneumothorax"],["Ekstrauterin graviditet","Ekstrauterin"]],"y":420,"desde":"Sepsis.","hasta":"det."},
  C(d="Engangsbetaling.")]},
}
# los acentos se comparan sin puntuacion (edit: p['w'].strip('.,:;!?'))
for v in P.values(): v['acentos'] = [a.strip('.,:;!?') for a in v['acentos']]
json.dump(P, open('/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/em_planes_da.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
