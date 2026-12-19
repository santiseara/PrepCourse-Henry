import json
C = lambda d='Diciannove', l='pagamento unico - PDF subito': {"tipo":"cierre","viejo":"97 €","nuevo":"19,90 €","linea":l,"y":560,"desde":d,"hasta":0}
P = {
"1": {"acentos":["dissezione","Fermo","uccidi","Prima","centottanta","Diciannove"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Strutturato di guardia","reloj":"00:06","y":250,"desde":"dolore","hasta":"telefono."},
  {"tipo":"triage","rotulo":"SALA 3","items":["Uomo, 68 anni","Dolore al petto lacerante","Irradiato alla schiena"],"y":300,"desde":"Nessuno","hasta":"sinistra."},
  {"tipo":"orden","titulo":"IN QUEST'ORDINE","filas":[["Prima la frequenza","frequenza"],["Poi la pressione","pressione"],["Angio-TC adesso","Angio-TC"]],"y":420,"desde":"Prima","hasta":"adesso."},
  {"tipo":"placa","numero":"180","bajada":"protocolli, una pagina l'uno","y":640,"desde":"protocolli","hasta":"chiamare."},
  C()]},
"2": {"acentos":["Nessuno","solo","un'anafilassi","l'adrenalina","adesso","shock","Diciannove"],"overlays":[
  {"tipo":"triage","rotulo":"SALA 4 - TRIAGE","items":["Orticaria diffusa","Labbra che si gonfiano","Inizia a sibilare"],"y":330,"desde":"Orticaria","hasta":"un'anafilassi."},
  {"tipo":"orden","titulo":"L'ORDINE","filas":[["Adrenalina IM nella coscia","Adrenalina IM"],["Ripeti dopo 5-15 min","Ripeti"],["Osserva per 6 ore","6 ore"]],"y":430,"desde":"l'adrenalina.","hasta":"minimo."},
  {"tipo":"placa","numero":"180","bajada":"protocolli per adulti","y":640,"desde":"centottanta,","hasta":"davvero."},
  C()]},
"3": {"acentos":["convulsivare","l'ordine","pagina","rosso","poco","Diciannove"],"overlays":[
  {"tipo":"orden","titulo":"PRESCRIZIONE","filas":[["Dose di carico","carico"],["Diluire in ? ml","?"],["In ? minuti","?"]],"y":420,"desde":"libro","hasta":"funziona."},
  {"tipo":"mito","mito":"Ti servono più informazioni","realidad":"Ti serve l'ordine","y":420,"desde":"servono","hasta":"l'ordine."},
  {"tipo":"orden","titulo":"UNA PAGINA PER PROTOCOLLO","filas":[["Come riconoscerla","riconoscerla"],["Cosa chiedi per primo","primo"],["Cosa dai e quando","dai"],["Cosa non fare, in rosso","non fare"]],"y":380,"desde":"riconoscerla.","hasta":"aiuto."},
  C(l="180 protocolli - PDF subito")]},
"4": {"acentos":["minuti","secondi","l'ordine","rosso","Diciannove"],"overlays":[
  {"tipo":"nota","valor":"20","etiqueta":"minuti con il libro","y":380,"desde":"Indice","hasta":"minuti."},
  {"tipo":"nota","valor":"30","etiqueta":"secondi con la pagina","y":380,"desde":"apre","hasta":"secondi."},
  {"tipo":"pagina","titulo":"Dolore toracico","reconoces":["4 del mattino, dolore lacerante","Irradiato alla schiena"],
   "gravedad":["Pressione a entrambe le braccia","ECG prima di tutto"],"orden":["Prima la frequenza","Poi la pressione","Angio-TC adesso"],
   "nunca":["Niente trombolisi nella dissezione"],"antes":["Seconda troponina","Telefonata fatta"],"y":150,"desde":"com'è","hasta":"sala."},
  C(l="180 protocolli - pagamento unico")]},
"5": {"acentos":["prima","potassio","novantadue","Calcio","rosso","Diciannove"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"Strutturato di guardia","reloj":"00:08","y":230,"desde":"Tre","hasta":"mattino."},
  {"tipo":"orden","titulo":"1 - CHETOACIDOSI","filas":[["Potassio prima dell'insulina","prima"],["Uccide il potassio","potassio"]],"y":420,"desde":"chetoacidosi.","hasta":"zucchero."},
  {"tipo":"orden","titulo":"2 - BPCO","filas":[["Obiettivo: 88-92","88-92"],["Non 100","Non"]],"y":420,"desde":"BPCO","hasta":"intubarlo."},
  {"tipo":"orden","titulo":"3 - POTASSIO A 7","filas":[["Prima il calcio","calcio"],["Poi dentro la cellula","cellula"],["Fuori dal corpo alla fine","alla fine"]],"y":420,"desde":"potassio#3","hasta":"ultimo."},
  C()]},
"6": {"acentos":["rischio","peggio","uccide","sbagliate","Diciannove"],"overlays":[
  {"tipo":"mito","mito":"BPCO al 100 % è una vittoria","realidad":"È un rischio. Obiettivo 88-92","y":400,"desde":"Mito:","hasta":"novantadue."},
  {"tipo":"mito","mito":"Non sibila più, quindi sta meglio","realidad":"Un torace silenzioso è peggio","y":400,"desde":"l'asmatico","hasta":"meglio.#2"},
  {"tipo":"mito","mito":"L'iponatriemia si corregge in fretta","realidad":"Tetto: 8-10 in 24 ore","y":400,"desde":"un'iponatriemia","hasta":"ore."},
  {"tipo":"placa","numero":"180","bajada":"protocolli, uno per pagina","y":640,"desde":"pagina","hasta":"guai."},
  C()]},
"7": {"acentos":["Iperkaliemia","laboratorio","Calcio","rosso","Diciannove"],"overlays":[
  {"tipo":"pagina","titulo":"Iperkaliemia","reconoces":["Debolezza, paziente in dialisi","Nefropatico «solo stanco»"],
   "gravedad":["Onde T appuntite, QRS larghi","ECG prima del laboratorio"],"orden":["Proteggi il cuore: calcio","Spingi il potassio nella cellula","Toglilo dal corpo"],
   "nunca":["Non aspettare il laboratorio per trattare"],"antes":["ECG di controllo","Potassio ripetuto","Telefonata fatta"],"y":150,"desde":"Ecco","hasta":"fatta."},
  {"tipo":"placa","numero":"180","bajada":"sempre lo stesso schema","y":640,"desde":"centottanta.","hasta":"guardare."},
  C()]},
"8": {"acentos":["Quattro","Cinque","due","Uno","Dieci","Diciannove"],"overlays":[
  {"tipo":"nota","valor":"4","etiqueta":"il manuale","y":420,"desde":"manuale","hasta":"Quattro."},
  {"tipo":"nota","valor":"5","etiqueta":"l'app sul telefono","y":420,"desde":"L'app","hasta":"Cinque."},
  {"tipo":"nota","valor":"2","etiqueta":"strutturato, 4 del mattino","y":420,"desde":"messaggio","hasta":"due."},
  {"tipo":"nota","valor":"1","etiqueta":"cercare su Google","y":420,"desde":"Cercare","hasta":"Uno."},
  {"tipo":"nota","valor":"10","etiqueta":"zero dubbi","y":420,"desde":"Medicina","hasta":"Dieci."},
  C(l="180 protocolli - PDF subito")]},
"9": {"acentos":["niente","un'infezione","prima","piangere","Diciannove"],"overlays":[
  {"tipo":"nota_voz","ini":"DR","rotulo":"35 anni di pronto soccorso","reloj":"00:10","y":230,"desde":"Trentacinque","hasta":"turno."},
  {"tipo":"orden","titulo":"COSA AVREI VOLUTO SAPERE","filas":[["ECG normale non esclude","non esclude"],["Confusione recente = infezione","infezione"],["Sapere cosa viene prima","prima"]],"y":400,"desde":"Uno.","hasta":"prima."},
  {"tipo":"placa","numero":"180","bajada":"protocolli, una pagina l'uno","y":640,"desde":"protocolli,","hasta":"ordine."},
  C()]},
"10": {"acentos":["aspettare","centesimi","caffè","Pagamento"],"overlays":[
  {"tipo":"triage","rotulo":"4 DEL MATTINO","items":["Il paziente non può aspettare","L'infermiera aspetta","Tu fai i conti a mente"],"y":330,"desde":"stare","hasta":"prescrizione."},
  {"tipo":"orden","titulo":"FAI IL CONTO","filas":[["180 protocolli","180"],["11 centesimi l'uno","11 centesimi"],["Meno di un caffè","caffè"]],"y":420,"desde":"Diciannove","hasta":"sotto."},
  {"tipo":"orden","titulo":"QUELLE DELLE 4:00","filas":[["Sepsi - Iperkaliemia","Sepsi"],["Chetoacidosi - Ictus","Chetoacidosi"],["Pneumotorace - Ectopica","Pneumotorace"]],"y":420,"desde":"Sepsi.","hasta":"davvero."},
  C(d="Pagamento")]},
}
json.dump(P, open('/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/em_planes_it.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
