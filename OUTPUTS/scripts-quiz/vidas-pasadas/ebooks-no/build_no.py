# Ebooks noruegos (nb-NO) de Vidas Pasadas: mismo diseño que build_sk.py (CSS, tapa y PDF salen de ahí). Uso: python3 build_no.py
import os, sys, datetime
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + '/../ebooks-sk']
import build_sk as B
from contenido_mapa_no import REGISTROS
B.SALIDA = f'{B.OFERTA}/noruego/producto'; B.TMP = '/private/tmp/claude-501/s/415039537211/scratchpad/ebooks_no'
os.makedirs(B.SALIDA, exist_ok=True); os.makedirs(B.TMP, exist_ok=True)
e, img, red, pagina, portada = B.e, B.img, B.red, B.pagina, B.portada
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{B.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Elias Vardal · Numerolog</div></div></section>')
B.tapa = tapa
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{B.CSS}</style></head><body>{"".join(paginas)}</body></html>'
B.documento = documento
def a_pdf(h, p, d): return B.a_pdf(h, p, d, B.SALIDA)

MAPA = 'Kartet over dine tidligere liv'
LEGAL = 'Dette innholdet er av åndelig og underholdende art og er ment for personlig ettertanke. Det erstatter ikke medisinsk, psykologisk, juridisk eller økonomisk rådgivning.'

def mapa():
    P = [tapa('03', 'Din karmiske opptegnelse', 'Kartet over<br><i>dine tidligere<br>liv</i>', 'Hvilket liv gjelden din kommer fra, og hvordan du gjør den opp')]
    P.append(pagina("""
<div class="kick">Før du begynner</div><h2>Et brev til deg</h2>
<p>Når du holder dette Kartet i hendene, gjør du noe mange utsetter hele livet: <b>Du ser på nært hold på det som gjentar seg</b>.</p>
<p>I årevis har du gitt alt, jobbet, spart og tatt deg av andre. Og likevel er det alltid noe som tar det som skulle ha kommet til deg. Det skyldes ikke at du ikke har prøvd hardt nok. I karmisk numerologi kaller vi det en gammel gjeld: noe som ble stående åpent i et annet liv, og som gir gjenklang i det du lever nå.</p>
<p>På disse sidene finner du ut hva tallene dine skjuler: <b>hvem du er i det livet</b>, <b>hvilket navn du bærer</b>, <b>hvor mange liv som fortsatt gir gjenklang i deg</b> og hvilket som etterlot den tyngste gjelden, <b>hvem i livet ditt i dag som allerede har gått ved din side</b>, og også <b>tegnet</b> ditt.</p>
<p>Les langsomt, helst i en stille stund, med noe varmt å drikke. Noe vil snakke til deg med en gang, annet får mening først etter en tid.</p>
<p>Du trenger ikke kunne noe eller gjenta noe. Din oppgave er å lese og skrive ned tegnene dine.</p>
<div class="firma">Elias Vardal</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Kartet er en del av Ritualet for karmisk oppgjør. Sammen med det får du tre gaver: <i>Den første nattens lettelse</i> (lydopptak), <i>Kartet over karmiske bånd</i> og <i>Kalenderen over dine sterkeste dager</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Steg 1</div><h2>Finn de tre tallene dine</h2>
<p>De kommer fra fødselsdatoen din og navnet ditt, altså de samme opplysningene du skrev inn i testen:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Tallet for veien din</h3>
<p>Legg sammen <b>alle sifrene</b> i fødselsdatoen din. Blir det mer enn 9, legger du sammen videre til det bare er ett siffer igjen.</p>
<h3>2 · Tallet for dagen din</h3>
<p>Ta bare <b>dagen</b> du ble født, og gjør det samme (23 blir 2 + 3 = 5).</p>
<h3>3 · Det karmiske tallet ditt</h3>
<p>Legg sammen tallet for veien, tallet for dagen og <b>antall bokstaver i navnet ditt</b> (slik du skrev det i testen, også med mellomrom), og reduser alt til ett siffer. <b>Det er tallet som fortsatt var låst i testen.</b></p></div>
<div class="caja violeta"><b>Eksempel:</b> Marit, født 14. april 1968.<br>
Vei: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Dag: 14 → 1+4 = <b>5</b><br>
Karmisk: 6 + 5 + 5 bokstaver (M-a-r-i-t) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Skriv ned dine:</b></p>
<div class="fila"><div class="casillero"><small>Vei</small><div class="v"></div></div><div class="casillero"><small>Dag</small><div class="v"></div></div><div class="casillero"><small>Karmisk</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Steg 2</div><h2>Slik fungerer oppgjøret ditt</h2>
<img class="fotito" src="{img('52')}">
<p>Ritualet for karmisk oppgjør har tre steg, alltid i samme rekkefølge:</p>
<p><b>1. Finne gjelden.</b> Testen viser ett liv, det som tynger deg mest i dag. Men en slik gjeld kommer sjelden alene, og derfor inneholder Kartet alle.</p>
<p><b>2. Gjøre opp hver gjeld, én etter én.</b> Det er en handling som slekten til Mester Salim har tatt vare på i generasjoner. Det er ingen svart magi i det, og ingenting som går imot troen din.</p>
<p><b>3. Få alt svart på hvitt.</b> Det er nettopp det dette Kartet er: hvem du er i det livet, hvilken gjeld som ble stående åpen, og hvilken handling som hjelper deg å gjøre den opp.</p>
<div class="caja"><b>Din del:</b> Les opptegnelsen din i ro og mak, hør på lydopptaket <i>Den første nattens lettelse</i> i kveld, og skriv ned tegnene dine de neste dagene (du finner plass til det bakerst i Kartet).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Ni opptegnelser</div><h2>Før du leser tallet ditt</h2>
<p>Hvert karmiske tall bærer på én opptegnelse: et liv som satte et så dypt spor at det har gått gjennom tiden. I hver av dem finner du:</p>
<ul class="cobro">
<li><b>Hvem du er i det livet:</b> tiden, stedet og rollen din.</li>
<li><b>Navnet du bærer:</b> tre muligheter. Behold det som rører ved noe i deg når du leser det.</li>
<li><b>Gjelden som ble stående åpen</b>, og <b>hvor mange liv som fortsatt gir gjenklang i deg</b>.</li>
<li><b>Hvor den merkes i dag:</b> i penger, i kjærlighet, i helsen eller i roen. Legg merke til området du valgte i testen.</li>
<li><b>Hvem som gikk ved din side:</b> noen i livet ditt i dag.</li>
<li><b>Tegnet ditt:</b> øyeblikket da det lønner seg å stoppe opp.</li>
</ul>
<div class="caja violeta">Les først din egen opptegnelse. Etterpå kan du, om du vil, også lese dem som gjelder menneskene du er glad i: I <i>Kartet over karmiske bånd</i> viser jeg deg hvordan du regner ut tallene deres.</div>
<p class="small">Tidene og stedene er måten tallene dine beskriver det livet på. Du trenger ikke «huske» noe. Legg merke til hva du kjenner i dag.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmisk tall {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Hvem du er i det livet</h3><p>{e(r['quien'])}</p>
<h3>Navnet du bærer</h3>
<div class="nombres"><div><small>Hvis du er kvinne</small>{e(r['nombres'][0])}</div><div><small>Hvis du er mann</small>{e(r['nombres'][1])}</div></div>
<h3>Gjelden som ble stående åpen</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Opptegnelse {n}'))
        P.append(pagina(f"""
<div class="kick">Karmisk tall {n} · fortsettelse</div>
<h3 style="margin-top:0">Hvor den merkes i dag</h3><ul class="cobro">{cobro}</ul>
<h3>Hvem som gikk ved din side</h3><p>{e(r['quien_hoy'])}</p>
<h3>Tegnet ditt</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Handlingen som gjør opp denne gjelden:</b> {GESTOS[n]}</div>
""", f'Opptegnelse {n}'))
    P.append(pagina("""
<div class="kick">Etter oppgjøret</div><h2>Veien din, dag for dag</h2>
<div class="caja"><h3 style="margin-top:0">De første nettene</h3><p>Du hører på lydopptaket og lar kroppen hvile. Du legger deg ned og puster roligere. Mer skal det ikke til.</p>
<h3>Den første uken</h3><p>Du leser opptegnelsen din, helst flere ganger. Du begynner å legge merke til hva som gjentar seg: de samme situasjonene, de samme tankene.</p>
<h3>Ukene som følger</h3><p>Du gjør handlingen fra opptegnelsen din og fører tegndagbok. Én setning om dagen er nok.</p>
<h3>Etter tretti dager</h3><p>Du går tilbake til den første siden i dagboken og sammenligner. Hva ser du annerledes på i dag? Hva tynger deg ikke lenger?</p></div>
<p class="small">Alle går i sitt eget tempo. Det er en vei til deg selv, ikke et løfte om penger eller hendelser. Hvis kreftene tar slutt innimellom, kan du legge bort Kartet og komme tilbake til det når du vil.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Tegndagboken din</div><h2>Skriv ned det som skjer</h2>
<p class="small">Dato og hva som skjedde. Også når det ser ut som en tilfeldighet.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Til slutt</div><h2>Det Mester Salim sa til meg</h2>
<p>Den natten min egen gjeld ble gjort opp, sa Mester Salim noe til meg som jeg aldri glemmer:</p>
<p class="senal">«Det innkreveren tar, tar ikke fra deg verdien din. Verdien din har alltid vært her. Den var bare dekket til.»</p>
<p style="margin-top:3mm">Et ark papir forandrer ikke et liv. Livet forandrer seg når du ser på historien din på en annen måte og slutter å bære på det du kan legge fra deg.</p>
<p>Ta vare på dette Kartet. Kom tilbake til det hver gang du tviler.</p>
<div class="firma">Varm hilsen, Elias</div>
<div class="caja" style="margin-top:6mm"><b>En garanti som et håndtrykk.</b> Hvis du når som helst i løpet av 30 dager føler at dette ikke er noe for deg, svarer du på e-posten med kjøpsbekreftelsen, og du får tilbake hver krone. Ingen spørsmål. De tre gavene får du beholde uansett.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Gi denne uken fra deg en oppgave du alltid gjør selv, og la den andre gjøre den på sin måte.",
2: "Si rolig og med én eneste setning til ett menneske det du vanligvis tier om.",
3: "Lag noe med dine egne hender og sett navnet ditt på det. Vis det til ett menneske.",
4: "La være å bære andres bekymringer én dag. Svar på hver forespørsel: «Jeg skal tenke på det, så sier jeg ifra.»",
5: "Ring noen som en gang ventet på deg. Uten grunn. Bare spør hvordan det går.",
6: "Be noen om en liten ting til deg selv, og ta imot den uten å unnskylde deg.",
7: "Del noe du kan, som kan være til nytte for noen, selv om ingen spør deg.",
8: "Slipp en liten gjeld: en tjeneste, en gammel urett eller retten til å ha rett i en gammel krangel. Skriv ned hvordan det kjennes.",
9: "Ta farvel med noe som tok slutt uten et ord: Skriv et brev du ikke trenger å sende.",
}

TIPOS = {
 'Speilet': ("Dere har samme tall: Den ene ser seg selv i den andre. Derfor forstår dere hverandre uten ord … og derfor slår det gnister mellom dere av og til, uten at noen vet hvorfor.", "Speilets gjeld er stolthet: Ingen vil gi seg først.", "Gi deg én gang, i noe lite, og ikke be om noe igjen."),
 'Utfyllingen': ("Tallene deres blir ti til sammen: Dere utfyller hverandre. Det den ene mangler, har den andre med seg.", "Utfyllingens gjeld er avhengighet: Den ene bærer det den andre ikke gjør.", "Hver av dere tar tilbake sin egen del, selv om det koster litt i begynnelsen."),
 'Veifellene': ("Tallene deres ligger ved siden av hverandre: I et annet liv går dere sammen, i samme yrke eller i samme familie.", "Veifellenes gjeld er rivalisering: hvem som kom lengst, hvem som gjorde mest.", "Si høyt til det mennesket én ting det gjør bra."),
 'Omsorgsbåndet': ("I et tidligere liv tar den ene av dere seg av den andre og gir alt. Derfor er det ømhet mellom dere i dag, men av og til også bitterhet.", "Omsorgens gjeld er bebreidelsene: «Etter alt jeg har gjort for deg.»", "Takk for det du har fått av det mennesket, og slipp det han eller hun har fått av deg. Det som er gitt, er gitt."),
 'Mester og elev': ("Den ene av dere har noe å lære den andre. Det trenger ikke være den eldste: Av og til er det den yngste som er mesteren.", "Mesterens og elevens gjeld er avstand: Den ene føler at den andre ikke hører etter.", "Spør det mennesket hva han eller hun har lært av deg, og fortell hva du lærer av ham eller henne."),
}
def tipo(a, b):
    if a == b: return 'Speilet'
    if a + b == 10: return 'Utfyllingen'
    if abs(a - b) == 1: return 'Veifellene'
    if (a + b) % 3 == 0: return 'Omsorgsbåndet'
    return 'Mester og elev'
ABREV = {'Speilet': 'S', 'Utfyllingen': 'U', 'Veifellene': 'V', 'Omsorgsbåndet': 'O', 'Mester og elev': 'M'}
VINCULOS = 'Kartet over karmiske bånd'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Gave 2', 'Kartet over<br><i>karmiske<br>bånd</i>', 'Hvem i familien din som bærer en gammel gjeld sammen med deg')]
    P.append(pagina("""
<div class="kick">Hva denne gaven er til</div><h2>Når gjelden også berører andre</h2>
<p>Noen ganger blir ikke en gammel gjeld værende hos bare ett menneske: <b>Den berører også dem som står nær</b>. Det finnes mennesker i familien som bærer den sammen med deg, og det er derfra den avstanden, den spenningen eller den sorgen kommer, den som ingen klarer å forklare.</p>
<p>Tenk på Vigdis, som jeg snakker om i videoen. Hun er bare et eksempel, men kanskje kjenner du noen som henne: Sønnen hennes hadde ikke latt høre fra seg på nesten to år. Med slike tall er den tyngste ofte en gjeld til de nærmeste. Så da begynner man nettopp med den.</p>
<p>Med dette Kartet ser du, menneske for menneske, <b>hvilket karmisk bånd som knytter dere sammen</b>, hvilken gjeld som oftest står åpen mellom dere, og <b>hvilken handling som kan lindre den</b>.</p>
<div class="caja violeta"><b>Dette trenger du:</b> det karmiske tallet ditt (du finner det i Kartet over dine tidligere liv) og fødselsdatoen og navnet til det andre mennesket.</div>
""", F))
    P.append(pagina("""
<div class="kick">Steg 1</div><h2>Regn ut tallet til den andre</h2>
<p>Akkurat på samme måte som ditt eget:</p>
<p><b>Vei:</b> alle sifrene i fødselsdatoen, redusert til ett.<br><b>Dag:</b> fødselsdagen, redusert til ett siffer.<br><b>Karmisk:</b> vei + dag + antall bokstaver i navnet, redusert til ett siffer.</p>
<div class="caja"><b>Eksempel:</b> Martin, født 2. september 1991.<br>Vei: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Dag: <b>2</b> · Karmisk: 4 + 2 + 6 bokstaver = 12 → <b>3</b></div>
<p>Skriv opp menneskene som betyr mest for deg:</p>
<table><tr><th>Navn</th><th>Karmisk tall</th><th>Bånd</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Steg 2</div><h2>Finn båndet deres i tabellen</h2>
<p>Finn ditt eget tall i venstre kolonne og den andres tall i øverste rad. Bokstaven viser deg hvilket bånd som knytter dere sammen.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>S</b> Speilet · <b>U</b> Utfyllingen · <b>V</b> Veifellene · <b>O</b> Omsorgsbåndet · <b>M</b> Mester og elev</p>
<div class="caja">Det finnes ingen «dårlige» bånd. Hvert av dem bringer med seg noe vakkert, og hvert av dem kan ha sin gjeld. Å vite hvilken gjeld det er, er halve veien. Den andre halvparten er handlingen du finner ved hvert bånd.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Bånd · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Det som knytter dere sammen</h3><p>{e(que)}</p>
<h3>Gjelden som ofte blir stående åpen</h3><p>{e(cuenta)}</p>
<h3>Handlingen som lindrer den</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Dette kan du legge merke til:</b> om dere snakker litt lenger sammen, om temaene som alltid endte i krangel, nå lar seg snakke om i ro, og hvordan du har det etter en slik samtale.</div>
<h3>Notatene mine</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">For alle bånd</div><h2>Brevet du ikke sender</h2>
<p>Hvis noe har låst seg mellom dere og du ikke vet hvor du skal begynne, kan du begynne her.</p>
<p><b>1.</b> Skriv et brev til det mennesket en rolig kveld, for hånd og uten å pynte på noe: det som gjør vondt, det du savner, det som aldri lot seg si.</p>
<p><b>2.</b> Avslutt med: <em>«Det som ble stående åpent mellom oss, i dette livet eller i et annet, kan gjøres opp i dag.»</em></p>
<p><b>3.</b> Ikke send det. Brett det tre ganger og legg det i en konvolutt i sju dager.</p>
<p><b>4.</b> Les det igjen den sjuende dagen. Hvis det står noe der som du virkelig vil si, sier du det med dine egne ord. Hvis ikke, river du det i stykker.</p>
<div class="caja violeta">Vi rår ikke over hva den andre gjør. Vi rår over hvordan vi går inn i samtalen. Ofte er det nok til at vi tar opp telefonen.</div>
<p class="small" style="margin-top:4mm">Hvis et forhold skader deg, trenger du ikke reparere det. Tryggheten din kommer først. {LEGAL}</p>
""", F))
    portada(f'Gave 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Gave 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Januar', 'Februar', 'Mars', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Desember']
ANIO = 2027
QUE_HACER = {1: "begynne på noe nytt, legge frem en idé, ta det første steget", 2: "forhandle, be om noe, gjøre opp med noen",
             3: "vise hva du gjør, og ta ordet", 4: "få orden på økonomien hjemme og papirene",
             5: "dra av sted, skifte retning, ta en sjanse", 6: "familie og hjem: ta deg av andre og la andre ta seg av deg",
             7: "lære, bestemme deg med kaldt hode, be om råd", 8: "be om din del og avslutte pengesaker",
             9: "avslutte perioder, ta farvel med det som var, tilgi"}
CALENDARIO = 'Kalenderen over dine sterkeste dager'

def calendario_():
    F = f'Kalender {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Gave 3 · {ANIO}', 'Kalenderen<br><i>over dine<br>sterkeste<br>dager</i>', 'Hele året, regnet ut etter tallet ditt')]
    P.append(pagina(f"""
<div class="kick">Slik bruker du den</div><h2>Ikke alle dager er like</h2>
<p>Hver måned finnes det dager som ifølge numerologien er gunstigere for deg enn andre. Det er dagene da <b>dagens tall er likt det karmiske tallet ditt</b>.</p>
<p>I denne kalenderen finner du dette for hele {ANIO}:</p>
<div class="caja"><p><b>✦ Dine sterkeste dager.</b> Til det viktige: be om noe, begynne, bestemme deg.</p>
<p style="margin:0"><b>○ Dine avslutningsdager.</b> Til å slippe taket: gjøre ferdig det som står igjen, tilgi, ta farvel med det som var.</p></div>
<h3>Slik regner du ut dagens tall</h3>
<p>Legg sammen alle sifrene i datoen og reduser dem til ett. For eksempel 15. mars {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Bla opp på siden for det karmiske tallet ditt (du finner det i Kartet over dine tidligere liv), og merk av dagene dine i den vanlige kalenderen. Du trenger ikke snu opp ned på noe: Legg bare det som betyr mest for deg, til de dagene.</div>
""", F))
    for n in range(1, 10):
        f, c = B.dias_fuerza(n), B.dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmisk tall {n} · {ANIO}</div><h2>Dine sterkeste dager</h2>
<p class="small" style="max-width:92mm">En god tid for å: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Måned</th><th>✦ Sterke dager</th><th style="width:30%">○ Avslutning</th></tr>{filas}</table>
""", f'{F} · Tall {n}'))
    P.append(pagina(f"""
<div class="kick">Et råd fra Elias</div><h2>Slik får du mest ut av dagen din</h2>
<p><b>Kvelden før:</b> Skriv på et ark én ting du vil få fart på.</p>
<p><b>På selve dagen:</b> Ring, skriv, be om det. Gjør det du har utsatt lenge.</p>
<p><b>Om kvelden:</b> Skriv i tegndagboken hva som skjedde, selv om det bare var en bagatell.</p>
<div class="caja">Ikke begynn på noe nytt på avslutningsdagene. Bruk dem til å gjøre ferdig: levere tilbake det du har lånt, ordne det som står igjen, be om unnskyldning eller tilgi.</div>
<p>Og hva om noe som haster, faller på en vanlig dag? Da gjør du det. Kalenderen skal hjelpe deg, ikke bremse deg.</p>
<p class="small" style="margin-top:4mm">Ikke utsett avgjørelser om helse eller penger på grunn av kalenderen. {LEGAL}</p>
""", F))
    portada(f'Gave 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Gave 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Gave 1 - Den første nattens lettelse', tapa('47', 'Gave 1 · Guidet lydreise', 'Den første<br><i>nattens lettelse</i>', 'Ti minutter for å legge fra deg gjelden og sovne'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
