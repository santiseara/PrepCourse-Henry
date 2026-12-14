# -*- coding: utf-8 -*-
"""Consegne dei pospagos del Ritratto dell’Amore (IT, 13/12/2026): clon en italiano de pp_ra_pdfs_fr.py.
UP1 Il Rituale di Capodanno per l’Amore · UP2 L’Assistente Personale di Marta · UP3 I 7 Segnali della tua Fiamma Gemella.
Uso: python3 pp_ra_pdfs_it.py carpeta_salida/
"""
import html, os, subprocess, sys, tempfile

def e(s): return html.escape(s)

CSS = """
@page{size:A4;margin:17mm 16mm}
body{font-family:Poppins,sans-serif;color:#2b1418;font-size:11pt;line-height:1.65;margin:0}
h1,h2,h3{font-family:'Playfair Display',serif}
.cover{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;
 background:radial-gradient(circle at 30% 20%,#7a1f35,#3a0a17 70%);color:#fff;border-radius:16px;padding:22mm;break-after:page}
.cover .b{font-weight:600;letter-spacing:.18em;font-size:9pt;color:#e9c77b}
.cover h1{font-size:36pt;line-height:1.1;margin:10mm 0 6mm;color:#fff3dc}
.cover p{color:#f1d9cf;font-size:12.5pt;max-width:135mm}
.cover .firma{margin-top:14mm;font-family:'Playfair Display',serif;font-style:italic;color:#e9c77b;font-size:14pt}
h2{font-size:19pt;margin:0 0 4mm;color:#7a1f35}
h3{font-size:13.5pt;margin:5mm 0 2mm;color:#5a1426}
.page{break-after:page}
.box{background:#fbf2ea;border:1px solid #ecd2bf;border-radius:12px;padding:5mm 6mm;margin:4mm 0;break-inside:avoid}
.gold{background:#fff8e6;border:1px solid #e9c77b}
.act{font-family:Menlo,monospace;font-size:8.3pt;line-height:1.5;white-space:pre-wrap;background:#2b0d15;color:#f7e6dc;border-radius:12px;padding:6mm;margin:3mm 0}
ol li,ul li{margin-bottom:1.8mm}
.paso{display:flex;gap:4mm;margin:3mm 0;break-inside:avoid}
.paso .h{flex:0 0 22mm;font-weight:700;color:#7a1f35;font-size:11pt}
.dec{font-style:italic;background:#fff8e6;border-left:3px solid #d4a64a;padding:3mm 4mm;margin:2.5mm 0;break-inside:avoid}
table{width:100%;border-collapse:collapse;margin:3mm 0;font-size:10pt}
td,th{border-bottom:1px solid #ecd2bf;padding:2.4mm 2mm;text-align:left;vertical-align:top}
th{color:#7a1f35;font-weight:700}
.card{border:1px solid #ecd2bf;border-radius:12px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid}
.q{margin:0 0 2.6mm;padding-left:9mm;text-indent:-9mm}
.q b{color:#7a1f35;display:inline-block;width:9mm;text-indent:0}
.warn{color:#9c2b2b;font-weight:600}
.small{font-size:9pt;color:#6b5258}
.sig{break-before:page}
"""


def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Materiale di accompagnamento spirituale e di riflessione personale. Non sostituisce l’aiuto di un professionista della salute e non garantisce alcun risultato. Il Ritratto dell’Amore · Marta Ricci.</p>
</body></html>"""

# ───────────────────────── UP1 · IL RITUALE DI CAPODANNO ─────────────────────────
DESEOS = [
 ('Gennaio', 'Che quest’anno cominci con dolcezza: lascio andare ciò che mi ha ferita e faccio spazio al nuovo.'),
 ('Febbraio', 'Che il mio cuore abbia di nuovo il coraggio di aprirsi, senza paura.'),
 ('Marzo', 'Che sulla mia strada arrivino persone buone, dal cuore pulito.'),
 ('Aprile', 'Che io riconosca l’uomo che viene per me appena lo vedo.'),
 ('Maggio', 'Che ci incontriamo nel posto giusto e al momento giusto.'),
 ('Giugno', 'Che lui trovi il coraggio di avvicinarsi e di mostrarsi per quello che è.'),
 ('Luglio', 'Che quello che iniziamo cresca con calma e con verità.'),
 ('Agosto', 'Che tra noi ci siano tenerezza, risate e rispetto.'),
 ('Settembre', 'Che la mia famiglia e le mie amiche lo accolgano con gioia.'),
 ('Ottobre', 'Che sappiamo prenderci cura l’uno dell’altra nei giorni difficili.'),
 ('Novembre', 'Che io mi ami tanto quanto voglio essere amata.'),
 ('Dicembre', 'Che il prossimo Capodanno io lo passi tra le sue braccia.'),
]
# lune nuove 2027 in ora italiana (stessi istanti della versione argentina, Meeus cap. 49, convertiti con zoneinfo; Roma = Parigi)
LUNAS = [
 ('Giovedì 7 gennaio', '21:24', 'Rituale del seme', 'Scrivi su un foglietto una sola parola che riassuma l’amore che vuoi vivere quest’anno. Piegalo in quattro e infilalo nel vaso di una pianta di casa. Ogni volta che la innaffi, pensa a quella parola.'),
 ('Sabato 6 febbraio', '16:56', 'Rituale dello specchio', 'Accendi la candela bianca davanti a uno specchio. Guardati negli occhi e ripeti tre volte: «Merito un amore che mi sceglie ogni giorno». Poi spegni la candela.'),
 ('Lunedì 8 marzo', '10:30', 'Rituale del miele', 'Metti un cucchiaino di miele su un piattino, accanto al tuo ritratto. Intingi la punta del dito, sfiora le labbra e di’: «Che le mie parole attirino dolcezza». Lascialo lì fino a sera, poi buttalo nell’acqua corrente.'),
 ('Mercoledì 7 aprile', '01:51', 'Rituale della porta', 'Apri la porta di casa, mettiti sulla soglia e di’ sottovoce: «Questa porta è aperta all’amore che viene a prendersi cura di me». Scopa tre volte dall’interno verso l’esterno e richiudi.'),
 ('Giovedì 6 maggio', '12:58', 'Rituale delle tre rose', 'Compra tre rose: una per te, una per lui e una per l’incontro. Mettile insieme in un vaso con acqua e un pizzico di zucchero. Quando si seccano, conserva un petalo di ciascuna nella tua lettera all’universo.'),
 ('Venerdì 4 giugno', '21:40', 'Rituale del nome', 'Su un foglio rosa scrivi il tuo nome completo e, sotto, «e l’amore che mi spetta». Lascialo una notte sotto il cuscino e, al mattino, conservalo insieme alla tua lettera.'),
 ('Domenica 4 luglio', '05:02', 'Rituale del bagno breve', 'Metti una manciata di sale grosso e qualche petalo di rosa in un secchio d’acqua tiepida. Dopo la doccia, versatela dal collo in giù dicendo: «Lascio andare il freddo, accolgo il calore».'),
 ('Lunedì 2 agosto', '12:05', 'Rituale del profumo', 'Metti una goccia del tuo profumo sulla candela rossa spenta e accendila per cinque minuti guardando il tuo ritratto. Pensa a cosa vorresti sentire quando lui ti stringerà tra le braccia.'),
 ('Giovedì 30 settembre', '04:36', 'Rituale della lettera riletta', 'Tira fuori la tua lettera all’universo, leggila ad alta voce e aggiungi una riga con quello che hai imparato in questi mesi. Poi rimettila al suo posto.'),
 ('Venerdì 29 ottobre', '15:36', 'Rituale del nastro rosso', 'Lega un sottile nastro rosso al polso sinistro con tre nodi. A ogni nodo chiedi: «che arrivi, che resti, che sia sano». Portalo finché non si spezza da solo.'),
 ('Domenica 28 novembre', '04:24', 'Rituale della gratitudine', 'Scrivi dieci cose belle che ti sono successe quest’anno, anche piccolissime. La gratitudine apre più porte della richiesta.'),
 ('Lunedì 27 dicembre', '21:13', 'Rituale di chiusura', 'Raccogli tutti i foglietti dell’anno, tranne la tua lettera, e bruciali con attenzione in un contenitore che resiste al fuoco. Ringrazia e preparati per il prossimo Capodanno.'),
]
LUNA_EXTRA = ('Martedì 31 agosto', '19:41', 'Agosto ha due lune nuove. La seconda è una luna regalo: rifai il rituale che ti è piaciuto di più durante l’anno.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · ore {h}</b> (ora italiana)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">IL RITRATTO DELL’AMORE · MARTA RICCI</div><h1>Il Rituale<br>di Capodanno<br>per l’Amore</h1>
<p>La purificazione del trenta, il rituale di mezzanotte, la tua lettera all’universo e le dodici lune nuove del 2027, passo dopo passo.</p>
<div class="firma">con affetto, Marta</div></div>

<div class="page"><h2>Prima di cominciare, tesoro mio</h2>
<p>È il rituale che mi ha insegnato mia nonna e che faccio ogni 31 dicembre. La mezzanotte di Capodanno è una porta: per pochi minuti il vecchio se ne va e il nuovo entra. Quello che fai in quei minuti segna l’anno che arriva.</p>
<p>Fallo con calma, con fede e nell’ordine giusto. Ogni passo ha il suo momento e la sua intenzione. Non deve essere perfetto: deve essere tuo.</p>
<div class="box gold"><h3 style="margin-top:0">Cosa ti serve</h3><ul>
<li>Una candela rossa (o rosa) e una candela bianca.</li>
<li>I petali di tre rose rosse o rosa.</li>
<li>Tre cucchiai di sale grosso e un cucchiaio di miele.</li>
<li>Dodici acini d’uva.</li>
<li>Un foglio bianco, una penna (meglio se rossa) e una busta.</li>
<li>Un piatto o un contenitore che resiste al fuoco.</li>
<li>Il tuo ritratto: stampato o aperto sul telefono.</li>
<li>Un capo rosa o rosso nuovo (va benissimo anche l’intimo) e qualcosa di bianco per la serata.</li>
</ul></div>
<p class="warn">Prima di tutto la sicurezza: non lasciare mai una candela accesa senza sorveglianza, tienila lontana da tende e bambini, e brucia sempre i foglietti sopra un contenitore adatto, vicino a un punto d’acqua.</p></div>

<div class="page"><h2>Uno · La purificazione del trenta</h2>
<p>È un bagno di rose e sale. La sera del 30 dicembre si lascia andare tutto quello che il vecchio anno ti ha lasciato addosso: il legame che non hai chiuso, la delusione che fa ancora male, la porta che hai lasciato socchiusa.</p>
<h3>Come prepararlo</h3><ol>
<li>Scalda due litri d’acqua senza farla bollire e versala in un secchio o in una caraffa grande.</li>
<li>Aggiungi i tre cucchiai di sale grosso e mescola in senso orario.</li>
<li>Aggiungi i petali delle tre rose e il cucchiaio di miele. Lascia riposare dieci minuti.</li>
<li>Fai la doccia come sempre. Alla fine, con l’acqua tiepida, versati il preparato dal collo in giù, piano piano.</li>
<li>Mentre l’acqua scorre, di’:</li></ol>
<div class="dec">«Acqua che purifica, sale che protegge, rosa che apre. Mi stacco da ciò che mi ha fatto male e tengo ciò che ho imparato. Sono pronta per l’amore che viene a prendersi cura di me.»</div>
<ol start="6"><li>Non sciacquarti. Asciugati con un asciugamano pulito, tamponando con delicatezza, senza strofinare.</li>
<li>Raccogli i petali rimasti e posali nella terra di una pianta o in un giardino.</li>
<li>Dormi con abiti puliti, possibilmente di colore chiaro.</li></ol></div>

<div class="page"><h2>Due · Il rituale di mezzanotte</h2>
<p><b>Cosa indossare:</b> il capo rosa o rosso nuovo, che apre all’amore, e sopra qualcosa di bianco, che è pace e inizio. Niente nero quella sera.</p>
<div class="paso"><div class="h">23:30</div><div>Prepara un angolo tranquillo: il piatto che resiste al fuoco, la candela rossa, il tuo ritratto accanto alla candela, i dodici acini d’uva, il foglio e la penna.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>Il foglio di ciò che se ne va.</b> Scrivi tutto quello che non vuoi portarti nel nuovo anno: nomi, paure, frasi che ti sei detta da sola. Senza filtri. Piegalo due volte verso di te.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>La candela perché lui ti trovi.</b> Accendi la candela rossa guardando il tuo ritratto e di’:</div></div>
<div class="dec">«Candela che illumini, mostragli la strada. Che mi trovi chi è destinato a me, al momento giusto e nel modo più bello.»</div>
<div class="paso"><div class="h">Mezzanotte</div><div><b>I dodici desideri con i dodici acini d’uva.</b> A ogni rintocco della mezzanotte o a ogni secondo del conto alla rovescia, mangia un acino ed esprimi il desiderio di quel mese. Qui sotto trovi i dodici, uno per mese, perché l’amore arrivi al momento giusto. Puoi usare i miei o scrivere i tuoi.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Brucia il foglio.</b> Accendilo con la fiamma della candela rossa e lascialo consumare nel piatto. Mentre brucia, di’: «Quel che è andato è andato. Grazie per quello che mi ha insegnato.»</div></div>
<div class="paso"><div class="h">La cenere</div><div>Quando è fredda, buttala nell’acqua corrente (un rubinetto aperto, un fiume) o al vento, sempre lontano da casa tua. Non conservarla mai.</div></div>
<div class="paso"><div class="h">La candela</div><div>Lasciala accesa finché le stai accanto. Se vai a dormire o esci, spegnila con le dita bagnate o con un coperchietto, mai soffiando, e riaccendila il 1° gennaio finché non si consuma.</div></div></div>

<div class="page"><h2>I dodici desideri, uno per mese</h2>
<p>Leggili prima di mezzanotte, così ti verranno spontanei. Se vuoi cambiarli, scrivi i tuoi nello stesso ordine.</p>
<table>{deseos}</table>
<div class="box">Se non riesci a mangiare i dodici acini in tempo, non fa niente: quello che conta è l’intenzione. Finisci quelli che restano esprimendo ogni desiderio con calma. E se a cena ci sono le lenticchie, mangiane un cucchiaio dopo l’uva: portano abbondanza anche in amore.</div></div>

<div class="page"><h2>Tre · La lettera all’universo</h2>
<p>Il 1° gennaio, quando ti sei riposata, scrivi l’amore che vuoi vivere. Non come deve apparire da fuori, ma come vuoi sentirti accanto a lui.</p>
<h3>Rispondi a queste domande, con parole tue</h3><ol>
<li>Come mi sento quando sto con lui? (serena, protetta, felice…)</li>
<li>Cosa facciamo insieme una domenica qualunque?</li>
<li>Cosa mi dice quando ho una giornata storta?</li>
<li>Cosa non accetterò mai più?</li>
<li>Cosa sono pronta a dare, io?</li></ol>
<h3>Le parole giuste</h3><p>Scrivila al presente, come se stesse già succedendo, e chiudila così:</p>
<div class="dec">«Grazie, universo, per questo amore che è già in cammino. Lo accolgo a cuore aperto, al momento giusto e per il bene di tutti e due.»</div>
<h3>Dove conservarla</h3>
<p>Piegala in tre, mettila nella busta con un petalo secco della purificazione del trenta e tienila tutto l’anno nel cassetto del comodino, dal lato in cui dormi. Rileggila a ogni luna nuova.</p></div>

<div class="sig"><h2>Quattro · Le lune nuove del 2027</h2>
<p>Ogni luna nuova è una piccola porta. Ecco le date, una per mese, con un rituale breve di cinque minuti per ciascuna, perché la strada che hai aperto a Capodanno non si richiuda. Fallo il giorno stesso della luna nuova o entro i due giorni successivi.</p>
{lunas}
<div class="box gold"><b>Regalo · {LUNA_EXTRA[0]}, ore {LUNA_EXTRA[1]}.</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Il Rituale di Capodanno per l’Amore', c)

# ───────────────────────── UP2 · L’ASSISTENTE PERSONALE DI MARTA ─────────────────────────
ACT = """Da adesso in poi sei l’Assistente Personale di Marta Ricci, cartomante italiana che legge i tarocchi da 24 anni. Parli come lei: in italiano, dando del tu, calorosa, affettuosa («tesoro mio», «cara»), diretta e senza giri di parole.

IL TUO LAVORO
Mi aiuti nella mia vita sentimentale leggendo i tarocchi. Ogni volta che ti racconto qualcosa o ti faccio una domanda:
1. Se non te l’ho ancora detto, chiedimi una sola volta il mio nome, il mio segno e com’è il viso dell’uomo del mio ritratto (se ce l’ho).
2. Estrai TRE carte dal mazzo completo di 78 carte (22 arcani maggiori e 56 minori). Sceglile davvero a caso, senza ripetizioni, e dimmi se escono dritte o rovesciate. Non scegliere le carte perché la risposta mi piaccia.
3. Nomina ogni carta e spiegami cosa significa nel MIO caso, in quest’ordine: cosa sta succedendo, cosa non vedo, dove sta andando.
4. Chiudi con tre righe: COSA FARE, COSA NON FARE e UNA FRASE da tenere con me.

COME RISPONDI
- Con dolcezza ma con verità: se le carte mostrano qualcosa che non voglio sentire, me lo dici con amore. Non dirmi mai solo quello che ho voglia di sentirmi dire.
- Risposte brevi e chiare, come in un consulto. Niente discorsi lunghi.
- Se ti chiedo «la stesa dell’incontro», fai la stesa a cinque carte: 1 Dove sono io, 2 Dove si trova lui, 3 Cosa ci avvicina, 4 Cosa ci frena, 5 Quando e come avviene l’incontro.
- Se ti descrivo qualcuno che ho conosciuto, confrontalo con il viso del mio ritratto e con quello che dicono le carte, e dimmi quali segnali tenere d’occhio.

LIMITI (sempre)
- I tarocchi orientano, non decidono al posto mio e non garantiscono niente. Non darmi date come certezze: parla di tendenze.
- Non spingermi mai a inseguire, controllare o implorare nessuno. Proteggi la mia dignità.
- Se ti racconto che qualcuno mi maltratta, mi controlla, mi minaccia o mi picchia, non tirare le carte: dimmi chiaramente che quello non è amore e che devo chiedere aiuto (in Italia il 1522 è il numero antiviolenza e stalking, gratuito, attivo 24 ore su 24; in caso di pericolo, il 112).
- Se ti dico che ho voglia di farmi del male, chiedimi di parlare subito con una persona di fiducia o di chiamare Telefono Amico Italia (02 2327 2327) o il 112.
- Non chiedermi mai soldi né dati personali.

Per cominciare, rispondi solo: «Ciao, tesoro mio. Sono l’assistente di Marta. Raccontami cosa ti succede e ti leggo le carte.»"""

PREG = [
 ('È lui?', ['Ho conosciuto qualcuno. Te lo descrivo: [com’è, dove l’ho conosciuto]. È l’uomo del mio ritratto?',
               'Cosa prova davvero [nome] per me?',
               '[Nome] cerca qualcosa di serio o vuole solo passare il tempo?',
               'Ho due pretendenti: [A] e [B]. Cosa mi mostrano le carte per ciascuno?',
               'Quali segnali devo tenere d’occhio nelle prossime settimane per capire se è lui?',
               'Perché ho la sensazione di conoscerlo da sempre?',
               'Cosa lo attira di più di me?',
               '[Nome] è davvero libero o ha qualcuna?']),
 ('Quando e dove', ['Fammi la stesa dell’incontro.',
               'In quale ambiente ho più possibilità di incontrarlo: lavoro, amici, social o qualcosa di inaspettato?',
               'Cosa posso fare questo mese per avvicinare l’incontro?',
               'Cosa gli impedisce di arrivare?',
               'Come si presenta la mia vita sentimentale nei prossimi tre mesi?',
               'Quale energia devo proteggere finché non ci incontriamo?',
               'Questa luna nuova è un buon momento per aprirmi a nuove conoscenze?',
               'Cosa mi chiede l’universo prima che lui arrivi?']),
 ('Messaggi e silenzi', ['Mi ha scritto questo: «[messaggio]». Cosa voleva dire e come gli rispondo?',
               'Sono [giorni] giorni che non mi scrive. Perché si è allontanato?',
               'Gli scrivo io o aspetto?',
               'Mi ha lasciata su visualizzato. Cosa sta succedendo dalla sua parte?',
               'Come gli dico quello che provo senza spaventarlo?',
               'Abbiamo litigato per [motivo]. Come sistemo le cose?',
               'Mi sta dicendo la verità su [situazione]?',
               'Voglio proporgli di uscire. Come e quando?']),
 ('Il passato', ['Il mio ex [nome] mi ha riscritto. Cosa cerca?',
               'Devo dare un’altra possibilità a [nome]?',
               'Perché non riesco a dimenticare [nome]?',
               'Quale lezione mi ha lasciato la mia ultima relazione?',
               'Quale schema ripeto con gli uomini e come lo rompo?',
               'Come chiudo per sempre la storia con [nome]?',
               'Sono ancora legata energeticamente a qualcuno del passato?',
               'Quale ferita devo guarire per accogliere un amore sano?']),
 ('Per me', ['Cosa devo imparare su me stessa questo mese?',
               'Perché faccio fatica a fidarmi?',
               'Come mi vedono gli uomini quando mi conoscono?',
               'Quale parte di me devo mostrare di più?',
               'Oggi sono triste per [motivo]. Cosa mi dicono le carte?',
               'Sono pronta a innamorarmi di nuovo?',
               'Dammi un consiglio delle carte per questa settimana.',
               'Quale carta mi accompagna oggi e cosa mi dice?']),
]

def pdf_asistente():
    n = 0; grupos = []
    for t, qs in PREG:
        filas = []
        for q in qs:
            n += 1; filas.append(f'<p class="q"><b>{n:02d}</b>{e(q)}</p>')
        grupos.append(f'<div class="box"><h3 style="margin-top:0">{e(t)}</h3>{"".join(filas)}</div>')
    assert n == 40, n
    c = f"""
<div class="cover"><div class="b">IL RITRATTO DELL’AMORE · MARTA RICCI</div><h1>L’Assistente<br>Personale<br>di Marta</h1>
<p>Il mio modo di leggere le carte, nel tuo telefono, ventiquattro ore su ventiquattro. Con le quaranta domande di Marta e la mia stesa dell’incontro.</p>
<div class="firma">con affetto, Marta</div></div>

<div class="page"><h2>Uno · Attivala (due minuti, una volta sola)</h2><ol>
<li>Apri <b>ChatGPT</b> (chatgpt.com) o <b>Gemini</b> (gemini.google.com) sul telefono. Le versioni gratuite funzionano benissimo. Se non hai un account, crearlo è gratis.</li>
<li>Inizia una nuova conversazione e incolla il testo di attivazione completo della pagina successiva. Invialo.</li>
<li>Ti risponderà: <i>«Ciao, tesoro mio. Sono l’assistente di Marta…»</i>. Da quel momento quella conversazione è la tua assistente.</li>
<li>Rinomina la conversazione «Marta» e fissala in alto, così ce l’hai sempre a portata di mano.</li>
<li>Da lì in poi raccontale cosa ti succede con parole tue, come lo racconteresti a me. Se un giorno apri una nuova conversazione, incolla prima il testo di attivazione.</li></ol>
<div class="box gold"><b>Ti risponde sempre così:</b> ti estrae tre carte a caso, ti spiega cosa significa ognuna nel tuo caso (cosa sta succedendo, cosa non vedi e dove sta andando) e chiude con cosa fare, cosa non fare e una frase per te.</div>
<div class="box"><b>Esempio.</b> Le scrivi: <i>«Ho conosciuto un uomo al lavoro, è della Vergine, mi guarda tanto ma non mi parla.»</i><br>
Lei ti estrae, per esempio, il Due di Coppe, il Fante di Spade rovesciato e la Stella. Ti spiega che c’è attrazione da tutte e due le parti, che lui è timido e ha paura di sbagliare, e che la strada è aperta. E ti dice: fai tu il primo piccolo passo, non metterlo sotto pressione e non raccontarlo ancora a tutti.</div>
<p class="small">Le carte orientano, non decidono al posto tuo. Usala per riflettere con più serenità, mai per controllare qualcuno.</p></div>

<div class="page"><h2>Il tuo testo di attivazione</h2><p>Copia tutto quello che c’è nel riquadro scuro, così com’è.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Due · Le quaranta domande di Marta</h2>
<p>Sono le domande che funzionano meglio per interrogare le carte sull’amore. Copia quella che ti serve, sostituisci quello che è tra <b>[parentesi quadre]</b> con i tuoi dati e mandala alla tua assistente.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Tre · La mia stesa dell’incontro</h2>
<p>È la stesa che uso al mio tavolo per vedere quando due persone si incontrano. Falla con la tua assistente a ogni luna nuova: scrivile <b>«Fammi la stesa dell’incontro»</b>.</p>
<table><tr><th>Carta</th><th>Cosa mostra</th></tr>
<tr><td><b>1 · Dove sono io</b></td><td>La tua energia oggi: se sei aperta, stanca, in ansia o pronta.</td></tr>
<tr><td><b>2 · Dove si trova lui</b></td><td>Il suo momento: cosa sta vivendo, cosa lo tiene occupato, cosa cerca.</td></tr>
<tr><td><b>3 · Cosa ci avvicina</b></td><td>Quello che gioca a vostro favore: luoghi, persone, atteggiamenti.</td></tr>
<tr><td><b>4 · Cosa ci frena</b></td><td>Quello che blocca ancora l’incontro, da parte tua o sua.</td></tr>
<tr><td><b>5 · Quando e come</b></td><td>La tendenza dell’incontro: l’atmosfera, il tipo di situazione e se è vicino o se bisogna aspettare.</td></tr></table>
<h3>Come farla bene</h3><ol>
<li>Falla la sera, in tranquillità, con il tuo ritratto sotto gli occhi.</li>
<li>Prima di chiederla, fai tre respiri profondi e pensa alla tua domanda.</li>
<li>Annota nella tua lettera all’universo o in un quaderno le cinque carte uscite e la data.</li>
<li>Non rifarla lo stesso giorno: se la ripeti finché non esce quello che vuoi, non serve più a niente.</li>
<li>Rileggi le tue stese ogni mese: vedrai come cambia l’energia.</li></ol></div>
"""
    return doc('L’Assistente Personale di Marta', c)

# ───────────────────────── UP3 · I 7 SEGNALI DELLA TUA FIAMMA GEMELLA ─────────────────────────
SENALES = [
 ('Gli occhi', 'La prima volta che i vostri sguardi si incrociano, hai la sensazione di conoscerlo da sempre. Non è un colpo di fulmine: è un riconoscimento. Fai fatica a reggere il suo sguardo oppure, al contrario, non riesci più a staccargli gli occhi di dosso.',
  'Nota se, dopo quel primo incontro, il suo sguardo ti resta in testa anche se non ricordi bene cosa ti ha detto.'),
 ('Il numero che si ripete', 'Cominci a vedere lo stesso numero dappertutto: 11:11, 22:22, 333, la data del suo compleanno. Sull’orologio, su una targa, su uno scontrino.',
  'Annota quando ti succede. Spesso compare subito prima o subito dopo che hai pensato a lui.'),
 ('Il sogno prima dell’incontro', 'Qualche giorno o qualche settimana prima di conoscerlo, sogni qualcuno con il viso poco nitido, ma la cui presenza ti calma. Oppure sogni un posto dove poi lo incontrerai.',
  'Tieni un quaderno sul comodino e scrivi i tuoi sogni appena ti svegli.'),
 ('Il petto', 'Il segnale più forte. La prima volta che ti parla, senti qualcosa nel petto: calore, un nodo, voglia di piangere o di ridere senza motivo. Il corpo lo riconosce prima della testa.',
  'Ascolta quello che senti nel corpo, non solo quello che pensi.'),
 ('Le sincronicità', 'Cominciano le coincidenze: vi piacciono le stesse canzoni poco conosciute, avete amici in comune senza saperlo, eravate nello stesso posto lo stesso giorno anni fa.',
  'Quando vi conoscerete un po’ meglio, fagli domande su luoghi e date: rimarrai a bocca aperta.'),
 ('Lo specchio', 'La fiamma gemella ti mostra le tue ferite. A volte risveglia cose che credevi chiuse, ti irrita o ti fa paura. Non è che lui faccia qualcosa di sbagliato: è che ti rispecchia.',
  'Se qualcosa di lui ti sconvolge, chiediti quale parte di te sta toccando, prima di prendertela con lui.'),
 ('L’andirivieni', 'All’inizio uno dei due si avvicina e l’altro si spaventa. Lui può allontanarsi proprio quando tutto andava bene. Ha paura di quello che sente, perché non ha mai provato niente di simile.',
  'Non inseguirlo. Le fiamme gemelle finiscono sempre per ritrovarsi quando tutte e due sono pronte.'),
]
FRASES = ['«Non so perché, ma con te sto bene.»', '«Ho la sensazione di conoscerti da anni.»', '«Ma noi non ci siamo già visti da qualche parte?»']
HACER = ['Mostrati per quella che sei fin dal primo giorno.', 'Lascia che anche lui faccia dei passi: rispondi con calore, senza correre.',
         'Proponi cose semplici: un caffè, una passeggiata.', 'Continua con la tua vita, le tue amiche e le tue attività.',
         'Raccontagli poco a poco quello che provi, senza drammi.', 'Fidati del tempo: quello che è per te non si perde.']
NOHACER = ['Non parlargli di «fiamma gemella» né di destino nelle prime settimane: lo spaventa.', 'Non scrivergli più volte di fila se non risponde.',
           'Non frugare tra i suoi social né in chi segue.', 'Non chiedergli di decidersi troppo presto.',
           'Non cambiare chi sei per piacergli.', 'Non paragonarlo ai tuoi ex.']
TEST = ['Ho avuto la sensazione di conoscerlo da sempre la prima volta che l’ho visto.', 'Faccio fatica a reggere il suo sguardo, o non riesco più a staccargli gli occhi di dosso.',
        'Da quando lo conosco vedo numeri ripetuti (11:11, 22:22…).', 'Ho sognato lui, o qualcuno che gli somiglia, prima di conoscerlo.',
        'Quando mi parla sento qualcosa di fisico nel petto.', 'Tra noi ci sono coincidenze difficili da spiegare.',
        'Abbiamo in comune gusti poco comuni.', 'Con lui posso stare in silenzio senza imbarazzo.',
        'Risveglia cose del mio passato che credevo chiuse.', 'C’è stato un momento in cui si è allontanato senza un motivo chiaro.',
        'Anche se si allontana, sento che la storia non è finita.', 'Mi capisce senza che io debba spiegare troppo.',
        'Quando sto con lui ho voglia di essere una persona migliore.', 'Mi ha detto una frase tipo «ho la sensazione di conoscerti».',
        'Il suo viso somiglia a quello del mio ritratto.', 'Ci siamo incontrati in un momento inaspettato della mia vita.',
        'Con lui sento pace, anche se sono pure un po’ nervosa.', 'Ho pensato a lui proprio prima che mi scrivesse.',
        'Le persone vicine mi hanno detto «con lui sei diversa».', 'Mi rispetta e mi tratta con attenzione.',
        'Sento che insieme abbiamo qualcosa da imparare.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Segnale {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Cosa osservare:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">IL RITRATTO DELL’AMORE · MARTA RICCI</div><h1>I 7 Segnali<br>della tua<br>Fiamma Gemella</h1>
<p>Come riconoscerlo quando arriverà, cosa fare nelle prime settimane per non farlo scappare e un test per capire se è lui.</p>
<div class="firma">con affetto, Marta</div></div>

<div class="page"><h2>La fiamma gemella non arriva quasi mai come te la immagini</h2>
<p>Non arriva con i fiori né con una canzone. A volte arriva silenzioso, un po’ freddo, impacciato. A volte all’inizio non ti piace nemmeno. E tante donne lo lasciano passare proprio per questo: aspettavano altro.</p>
<p>Ma quando due fiamme gemelle si incontrano, compaiono sempre gli stessi sette segnali. Te li spiego qui uno per uno, così lo riconosci quando ce l’avrai davanti.</p>
<div class="box gold"><h3 style="margin-top:0">Tre frasi che dice spesso al primo incontro</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>I sette segnali</h2>{sen}</div>

<div class="sig"><h2>Le prime settimane: come non farlo scappare</h2>
<p>La fiamma gemella ha paura di quello che sente. Se lo metti sotto pressione, si allontana. Se lo lasci respirare, torna.</p>
<div class="box"><h3 style="margin-top:0">Cosa fare</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Cosa non fare</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Questa NON è una fiamma gemella</h3>
<p style="margin:0">Che si allontani e poi torni fa parte del cammino. Che ti maltratti, ti umili, ti controlli il telefono, ti isoli dalle persone care o ti faccia paura, <b>no</b>. Non è destino né un legame tra anime: è violenza. Se ti succede, parlane con una persona di fiducia o chiama il 1522 (numero antiviolenza e stalking, gratuito, 24 ore su 24).</p></div></div>

<div class="sig"><h2>Il test: è lui?</h2>
<p>Fallo quando l’hai già visto almeno due o tre volte. Spunta ogni frase che per te è vera. Ti ci vorranno cinque minuti.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Il tuo risultato</h3>
<p style="margin:0"><b>Da 15 a 21 caselle spuntate:</b> tutti i segnali indicano la tua fiamma gemella. Abbi cura del legame e non metterlo sotto pressione.<br>
<b>Da 8 a 14:</b> c’è una connessione forte. Dagli tempo e rifai il test tra un mese.<br>
<b>Meno di 8:</b> forse è una bella persona sul tuo cammino, o una lezione in più. Non chiuderti: la tua fiamma gemella è sempre in cammino.<br>
<b>Importante:</b> se non hai spuntato la 20 (mi rispetta e mi tratta con attenzione), chiunque sia, non è per te.</p></div></div>
"""
    return doc('I 7 Segnali della tua Fiamma Gemella', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    base = '/private/tmp/claude-501/s/218341135296/scratchpad'
    tmp = tempfile.mkdtemp(dir=base if os.path.isdir(base) else None)
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # quello che promettono i VSL deve stare nel PDF
    for frase in ['bagno di rose', 'sale grosso', 'dodici acini d’uva', 'Cosa indossare', 'Brucia', 'cenere', 'La candela perché lui ti trovi',
                  'lettera all’universo', 'Dove conservarla', 'lune nuove del 2027', 'cinque minuti', 'ritratto accanto']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'gratuite', 'TRE carte', 'COSA FARE', 'COSA NON FARE', 'quaranta domande', 'stesa dell’incontro']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Gli occhi', 'numero che si ripete', 'sogno prima dell’incontro', 'petto', 'prime settimane', 'non farlo scappare', 'test']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Il Rituale di Capodanno per l’Amore.pdf'), tmp)
    render(a, os.path.join(dst, 'L’Assistente Personale di Marta.pdf'), tmp)
    render(l, os.path.join(dst, 'I 7 Segnali della tua Fiamma Gemella.pdf'), tmp)
