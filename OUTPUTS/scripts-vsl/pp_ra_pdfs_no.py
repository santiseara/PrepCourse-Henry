# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Kjærlighetens portrett (NO, 21/12/2026): versión noruega de pp_ra_pdfs_cs.py.
UP1 Nyttårsritualet for kjærlighet · UP2 Martas personlige assistent · UP3 De 7 tegnene på tvillingflammen din.
Uso: python3 pp_ra_pdfs_no.py carpeta_salida/
"""
import html, os, re, subprocess, sys, tempfile, importlib.util

def e(s): return html.escape(s)
_sp = importlib.util.spec_from_file_location('cs', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pp_ra_pdfs_cs.py'))
_cs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_cs)
CSS = _cs.CSS

def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Dette materialet er ment som åndelig støtte og personlig ettertanke. Det erstatter ikke hjelp fra lege eller psykolog, og det garanterer ikke noe resultat. Kjærlighetens portrett · Marta Elvestad.</p>
</body></html>"""

# ───────────────────────── UP1 · NYTTÅRSRITUALET FOR KJÆRLIGHET ─────────────────────────
DESEOS = [
 ('Januar', 'La dette året begynne mykt: jeg gir slipp på det som gjorde vondt, og gjør plass til det nye.'),
 ('Februar', 'La hjertet mitt finne motet til å åpne seg igjen, uten frykt.'),
 ('Mars', 'La gode mennesker med rene hjerter komme inn i livet mitt.'),
 ('April', 'La meg kjenne igjen mannen som er ment for meg, så snart jeg ser ham.'),
 ('Mai', 'La oss møtes på rett sted, til rett tid.'),
 ('Juni', 'La ham finne motet til å komme nærmere og vise seg som den han er.'),
 ('Juli', 'La det vi begynner sammen, vokse i ro og ærlighet.'),
 ('August', 'La det være ømhet, latter og respekt mellom oss.'),
 ('September', 'La familien min og venninnene mine ta imot ham med glede.'),
 ('Oktober', 'La oss klare å ta vare på hverandre, også på de tunge dagene.'),
 ('November', 'La meg være like glad i meg selv som jeg ønsker å bli elsket.'),
 ('Desember', 'La meg feire neste nyttårsaften i armene hans.'),
]
# nymåner 2027 i norsk tid (Oslo = samme tidssone som Praha: tidene overtatt uendret fra den tsjekkiske versjonen)
LUNAS = [
 ('Torsdag 7. januar', '21:24', 'Frøritualet', 'Skriv ett eneste ord på en lapp som beskriver kjærligheten du vil leve i år. Brett den i fire og stikk den ned i en potteplante du har hjemme. Hver gang du vanner den, tenk på ordet.'),
 ('Lørdag 6. februar', '16:56', 'Speilritualet', 'Tenn et hvitt lys foran et speil. Se deg selv inn i øynene og gjenta tre ganger: «Jeg fortjener en kjærlighet som velger meg hver dag.» Slukk så lyset.'),
 ('Mandag 8. mars', '10:30', 'Honningritualet', 'Legg en teskje honning på et tefat og sett det ved siden av portrettet ditt. Dypp fingertuppen i honningen, berør leppene og si: «La ordene mine tiltrekke seg sødme.» La tefatet stå til kvelden, og skyll så honningen bort under rennende vann.'),
 ('Onsdag 7. april', '01:51', 'Dørritualet', 'Åpne inngangsdøren, stå på terskelen og si lavt: «Denne døren står åpen for kjærligheten som er på vei til meg og som skal ta vare på meg.» Fei tre ganger innenfra og ut, og lukk døren.'),
 ('Torsdag 6. mai', '12:58', 'Ritualet med de tre rosene', 'Kjøp tre roser: én til deg, én til ham og én til møtet deres. Sett dem sammen i en vase med vann og en klype sukker. Når de har tørket, tar du vare på ett kronblad fra hver og legger dem i brevet ditt til universet.'),
 ('Fredag 4. juni', '21:40', 'Navneritualet', 'Skriv hele navnet ditt på et rosa ark, og under det: «og kjærligheten som er ment for meg». La det ligge under puten én natt, og legg det sammen med brevet ditt om morgenen.'),
 ('Søndag 4. juli', '05:02', 'Det raske badet', 'Ha en håndfull grovt salt og noen roseblader i en bøtte med lunkent vann. Etter dusjen heller du det over deg fra halsen og ned og sier: «Jeg slipper kulden, jeg tar imot varmen.»'),
 ('Mandag 2. august', '12:05', 'Duftritualet', 'Drypp en dråpe av parfymen din på et slukket rødt lys, unna veken, og vent til den har tørket. Tenn så lyset i fem minutter og se på portrettet ditt. Tenk på hva du vil kjenne når han holder rundt deg.'),
 ('Torsdag 30. september', '04:36', 'Tilbake til brevet', 'Ta frem brevet ditt til universet, les det høyt og legg til én setning om hva de siste månedene har lært deg. Legg det så tilbake på plassen sin.'),
 ('Fredag 29. oktober', '15:36', 'Ritualet med det røde båndet', 'Knyt et tynt rødt bånd rundt venstre håndledd med tre knuter. For hver knute sier du ett ønske: «at han kommer», «at han blir», «at det er en sunn kjærlighet». Bruk det til det ryker av seg selv.'),
 ('Søndag 28. november', '04:24', 'Takknemlighetsritualet', 'Skriv ned ti gode ting som har skjedd deg i år, også de minste. Takknemlighet åpner flere dører enn en bønn.'),
 ('Mandag 27. desember', '21:13', 'Avslutningsritualet', 'Samle alle lappene fra hele året, unntatt brevet ditt, og brenn dem forsiktig i en brannsikker skål. Takk, og gjør deg klar til neste nyttårsaften.'),
]
LUNA_EXTRA = ('Tirsdag 31. august', '19:41', 'August har to nymåner. Den andre er en gave fra månen: gjenta det ritualet du likte best i år.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · kl. {h}</b> (norsk tid)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">KJÆRLIGHETENS PORTRETT · MARTA ELVESTAD</div><h1>Nyttårs-<br>ritualet for<br>kjærlighet</h1>
<p>Renselsen den trettiende desember, midnattsritualet, brevet ditt til universet og de tolv nymånene i 2027, steg for steg.</p>
<div class="firma">Med kjærlighet, Marta</div></div>

<div class="page"><h2>Før du begynner, vennen min</h2>
<p>Dette ritualet lærte jeg av bestemoren min, og jeg gjør det hvert år den 31. desember. Midnatt på nyttårsaften er som en port: i noen få minutter går det gamle ut og det nye kommer inn. Det du gjør i de minuttene, setter preg på hele året som begynner.</p>
<p>Gjør det i ro, med tro og i riktig rekkefølge. Hvert steg har sitt øyeblikk og sin hensikt. Det trenger ikke være perfekt: det viktigste er at det er ditt.</p>
<div class="box gold"><h3 style="margin-top:0">Dette trenger du</h3><ul>
<li>Et rødt (eller rosa) lys og et hvitt lys.</li>
<li>Kronbladene fra tre røde eller rosa roser.</li>
<li>Tre spiseskjeer grovt salt og én spiseskje honning.</li>
<li>Tolv druer.</li>
<li>Hvitt papir, en penn (helst rød) og en konvolutt.</li>
<li>En tallerken eller skål som tåler varme.</li>
<li>Portrettet ditt: skrevet ut eller åpent på telefonen.</li>
<li>Noe nytt i rosa eller rødt (gjerne undertøy) og noe hvitt til den kvelden.</li>
</ul></div>
<p class="warn">Sikkerhet først: la aldri et tent lys stå uten tilsyn, hold det unna gardiner og utenfor rekkevidde for barn, og brenn alltid papir over en egnet skål, med vann i nærheten.</p></div>

<div class="page"><h2>Steg én · Renselsen den trettiende desember</h2>
<p>Det er et bad med roser og salt. På kvelden den 30. desember vasker du av deg alt det gamle året har lagt igjen: et forhold du ikke har avsluttet, en skuffelse som fortsatt gjør vondt, dører du har latt stå på gløtt.</p>
<h3>Slik lager du det</h3><ol>
<li>Varm opp to liter vann, men ikke la det koke, og hell det i en bøtte eller en stor mugge.</li>
<li>Ha i tre spiseskjeer grovt salt og rør med klokken.</li>
<li>Ha i kronbladene fra de tre rosene og en skje honning. La det stå i ti minutter.</li>
<li>Dusj som vanlig. Til slutt, når vannet er behagelig lunkent, heller du det sakte over deg fra halsen og ned.</li>
<li>Mens vannet renner, sier du:</li></ol>
<div class="dec">«Vann som renser, salt som beskytter, rose som åpner. Jeg slipper det som gjorde vondt, og beholder det det lærte meg. Jeg er klar for kjærligheten som er på vei til meg og som skal ta vare på meg.»</div>
<ol start="6"><li>Ikke skyll deg etterpå. Tørk deg med et rent håndkle, klapp forsiktig, ikke gni.</li>
<li>Samle rosebladene som er igjen, og legg dem i jorden i en potte eller i hagen.</li>
<li>Legg deg i rent nattøy, helst i en lys farge.</li></ol></div>

<div class="page"><h2>Steg to · Midnattsritualet</h2>
<p><b>Hva du skal ha på deg:</b> det nye plagget i rosa eller rødt, fordi den fargen åpner veien for kjærligheten, og noe hvitt utenpå, fordi hvitt står for ro og nye begynnelser. Ikke bruk noe svart den kvelden.</p>
<div class="paso"><div class="h">23:30</div><div>Gjør klar et rolig hjørne: den brannsikre skålen, det røde lyset, portrettet ditt ved siden av lyset, de tolv druene, papir og penn.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>Arket med det som skal gå.</b> Skriv ned alt du ikke vil ta med deg inn i det nye året: navn, frykt, harde ord du har sagt til deg selv. Uten sensur. Brett arket to ganger.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>Lyset som viser ham veien til deg.</b> Tenn det røde lyset, se på portrettet ditt og si:</div></div>
<div class="dec">«Lys som skinner, vis ham veien. La den som er ment for meg, finne meg til rett tid og på den vakreste måten.»</div>
<div class="paso"><div class="h">Midnatt</div><div><b>12 ønsker med 12 druer.</b> Denne skikken har jeg fra bestemoren min. For hvert klokkeslag ved midnatt, eller for hvert sekund i nedtellingen, spiser du én drue og sier ønsket for den måneden. På neste side har du tolv, ett for hver måned, så kjærligheten kommer til rett tid. Du kan bruke mine eller skrive dine egne.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Brenn arket.</b> Tenn det på flammen fra det røde lyset og la det brenne helt ut i skålen. Mens det brenner, sier du: «Det som var, var. Takk for det det lærte meg.»</div></div>
<div class="paso"><div class="h">Asken</div><div>Når den har kjølnet, skyller du den bort med rennende vann (fra springen, i en elv) eller sprer den for vinden, alltid et stykke unna huset. Ta aldri vare på den.</div></div>
<div class="paso"><div class="h">Lyset</div><div>La det brenne så lenge du er hos det. Når du legger deg eller går ut, slukker du det med fuktige fingre eller et lokk, aldri ved å blåse, og 1. januar tenner du det igjen og lar det brenne ned.</div></div></div>

<div class="page"><h2>Tolv ønsker, ett for hver måned</h2>
<p>Les dem før midnatt, så kommer de av seg selv etterpå. Vil du endre dem, skriver du dine egne i samme rekkefølge.</p>
<table>{deseos}</table>
<div class="box">Rekker du ikke å spise de tolv druene i tide, gjør det ingenting: det er hensikten som teller. Spis resten og si hvert ønske i ro og fred.</div></div>

<div class="page"><h2>Steg tre · Brevet til universet</h2>
<p>Den 1. januar, når du har hvilt deg, skriver du hvilken kjærlighet du vil leve. Ikke hvordan den skal se ut utenfra, men hvordan du vil føle deg sammen med ham.</p>
<h3>Svar med dine egne ord på disse spørsmålene</h3><ol>
<li>Hvordan føler jeg meg når jeg er sammen med ham? (rolig, trygg, lykkelig…)</li>
<li>Hva gjør vi sammen på en helt vanlig søndag?</li>
<li>Hva sier han til meg når jeg har en dårlig dag?</li>
<li>Hva kommer jeg aldri mer til å finne meg i?</li>
<li>Hva er jeg klar til å gi selv?</li></ol>
<h3>De riktige ordene</h3><p>Skriv i presens, som om det allerede skjer, og avslutt slik:</p>
<div class="dec">«Takk, universet, for denne kjærligheten som allerede er på vei. Jeg tar imot den med åpent hjerte, til rett tid og til det beste for oss begge.»</div>
<h3>Hvor du skal oppbevare det</h3>
<p>Brett brevet i tre, legg det i en konvolutt sammen med ett tørket roseblad fra renselsen den trettiende desember, og la det ligge hele året i skuffen på nattbordet på den siden av sengen der du sover. Les det på nytt ved hver nymåne.</p></div>

<div class="sig"><h2>Steg fire · Nymånene i 2027</h2>
<p>Hver nymåne er som en liten port. Her har du datoene for hele året, og et kort ritual for hver av dem, så veien du åpnet på nyttårsaften ikke lukker seg igjen. Hvert ritual tar bare fem minutter. Gjør det på nymånedagen eller i løpet av de to neste dagene.</p>
{lunas}
<div class="box gold"><b>En gave · {LUNA_EXTRA[0]}, kl. {LUNA_EXTRA[1]} (norsk tid).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Nyttårsritualet for kjærlighet', c)

# ───────────────────────── UP2 · MARTAS PERSONLIGE ASSISTENT ─────────────────────────
# hjelpelinjer NO: Mental Helse hjelpetelefon 116 123 (døgnåpen) · Kirkens SOS 22 40 00 40 · medisinsk nødhjelp 113 · politi 112
ACT = """Fra nå av er du Martas personlige assistent. Marta Elvestad er en norsk tarotleser som har lest kort i 24 år. Du snakker som henne: på norsk bokmål, du sier «du» til meg, varmt og kjærlig («vennen min», «kjære deg»), ærlig og rett frem. Jeg er en kvinne.

DIN JOBB
Med tarot hjelper du meg i kjærlighetslivet mitt. Hver gang jeg forteller deg noe eller spør om noe:
1. Hvis jeg ikke har sagt det ennå, spør meg bare én gang om navnet mitt, stjernetegnet mitt og hvordan mannen på portrettet mitt ser ut (hvis jeg har et).
2. Trekk TRE kort fra hele kortstokken på 78 kort (22 store arkana og 56 små arkana). Velg dem virkelig tilfeldig, uten å gjenta noen, og si om de kom opp rett vei eller opp ned. Ikke velg kort for at svaret skal gjøre meg glad.
3. Si navnet på hvert kort og forklar hva det betyr i MIN situasjon, i denne rekkefølgen: hva som skjer akkurat nå, hva jeg ikke ser, og hvor det hele er på vei.
4. Avslutt med tre linjer: HVA DU SKAL GJØRE, HVA DU IKKE SKAL GJØRE og EN SETNING å ta med deg.

SLIK SVARER DU
- Mildt, men sant: hvis kortene viser noe jeg ikke vil høre, sier du det med kjærlighet. Si aldri bare det jeg vil høre.
- Kort og tydelig, som i en time hos Marta. Ingen lange taler.
- Når jeg ber deg om «lesningen av møtet», gjør du en lesning med fem kort: 1 Hvor jeg står, 2 Hvor han står, 3 Hva som fører oss sammen, 4 Hva som holder oss tilbake, 5 Når og hvordan møtet skjer.
- Når jeg beskriver noen jeg har møtt, sammenligner du ham med ansiktet på portrettet mitt og med det kortene sier, og forteller meg hvilke tegn jeg skal se etter.

GRENSER (alltid)
- Tarot gir råd, men bestemmer ikke for meg og garanterer ingenting. Ikke gi meg bestemte datoer som en sikkerhet: snakk heller om hvor ting er på vei.
- Oppmuntre meg aldri til å løpe etter noen, kontrollere noen eller trygle. Beskytt verdigheten min.
- Hvis jeg forteller deg at noen behandler meg dårlig, kontrollerer meg, truer meg eller slår meg, skal du ikke legge kort: si tydelig at dette ikke er kjærlighet, og at jeg skal be om hjelp (jeg kan ringe Mental Helses hjelpetelefon 116 123 hele døgnet, eller betro meg til noen jeg stoler på; er jeg i fare, ringer jeg 112).
- Hvis jeg sier at jeg vil skade meg selv, ber du meg snakke med noen jeg stoler på med en gang, eller ringe Mental Helses hjelpetelefon (116 123) eller 113.
- Be meg aldri om penger eller personopplysninger.

Til å begynne med svarer du bare: «Hei, vennen min. Jeg er Martas assistent. Fortell meg hva som ligger deg på hjertet, så legger jeg kortene for deg.»"""

PREG = [
 ('Er det ham?', ['Jeg har møtt en mann. Jeg beskriver ham for deg: [hvordan han er, hvor jeg møtte ham]. Er det mannen på portrettet mitt?',
               'Hva føler [navn] egentlig for meg?',
               'Ser [navn] etter noe seriøst, eller vil han bare ha det gøy?',
               'Jeg har to beilere: [A] og [B]. Hva sier kortene om hver av dem?',
               'Hvilke tegn skal jeg se etter de neste ukene for å vite at det er ham?',
               'Hvorfor føler jeg at jeg har kjent ham hele livet?',
               'Hva er det ved meg som tiltrekker ham mest?',
               'Er [navn] virkelig ledig, eller har han noen?']),
 ('Når og hvor', ['Gjør lesningen av møtet for meg.',
               'Hvor har jeg størst sjanse til å møte ham: på jobben, blant venner, på nettet eller helt uventet?',
               'Hva kan jeg gjøre denne måneden for at møtet vårt skal komme nærmere?',
               'Hva hindrer ham i å komme inn i livet mitt?',
               'Hva venter kjærlighetslivet mitt de neste tre månedene?',
               'Hvilken energi skal jeg beskytte i meg selv til vi møtes?',
               'Er denne nymånen et godt tidspunkt å åpne meg for nye mennesker?',
               'Hva vil universet at jeg skal gjøre før han kommer?']),
 ('Meldinger og stillhet', ['Han skrev dette til meg: «[melding]». Hva mente han, og hva skal jeg svare?',
               'Han har ikke skrevet på [antall] dager. Hvorfor har han trukket seg unna?',
               'Skal jeg skrive først, eller vente?',
               'Han har lest meldingen min og ikke svart. Hva skjer hos ham nå?',
               'Hvordan sier jeg det jeg føler uten å skremme ham?',
               'Vi kranglet om [grunn]. Hvordan gjør jeg det godt igjen?',
               'Forteller han meg sannheten om [situasjon]?',
               'Jeg vil invitere ham ut. Hvordan og når?']),
 ('Fortiden', ['Eksen min, [navn], har tatt kontakt igjen. Hva vil han?',
               'Fortjener [navn] en sjanse til?',
               'Hvorfor klarer jeg ikke å glemme [navn]?',
               'Hva lærte det siste forholdet meg?',
               'Hvilket mønster gjentar jeg med menn, og hvordan bryter jeg det?',
               'Hvordan avslutter jeg kapittelet med [navn, det som bandt oss] for godt?',
               'Er jeg fortsatt energimessig bundet til noen fra fortiden?',
               'Hvilket sår må jeg lege for å kunne ta imot en sunn kjærlighet?']),
 ('For meg', ['Hva skal jeg lære om meg selv denne måneden?',
               'Hvorfor er det så vanskelig for meg å stole på noen?',
               'Hvordan ser menn meg når de blir bedre kjent med meg?',
               'Hvilken side av meg selv bør jeg vise mer?',
               'I dag er jeg lei meg fordi [det som skjedde]. Hva sier kortene til meg?',
               'Er jeg klar til å bli forelsket igjen?',
               'Gi meg et råd fra kortene for denne uken.',
               'Hvilket kort følger meg i dag, og hva sier det til meg?']),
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
<div class="cover"><div class="b">KJÆRLIGHETENS PORTRETT · MARTA ELVESTAD</div><h1>Martas<br>personlige<br>assistent</h1>
<p>Min måte å lese kort på, i telefonen din, når som helst på døgnet. Med mine førti spørsmål og min lesning av møtet.</p>
<div class="firma">Med kjærlighet, Marta</div></div>

<div class="page"><h2>Steg én · Aktiver henne (to minutter, bare én gang)</h2><ol>
<li>Åpne <b>ChatGPT</b> (chatgpt.com) eller <b>Gemini</b> (gemini.google.com) på telefonen. Gratisversjonene holder helt. Har du ikke en konto, lager du en gratis.</li>
<li>Start en ny samtale og lim inn hele aktiveringsteksten fra neste side. Send den.</li>
<li>Hun svarer: <i>«Hei, vennen min. Jeg er Martas assistent…»</i>. Fra da av er denne samtalen assistenten din.</li>
<li>Gi samtalen navnet «Marta» og fest den øverst, så har du henne alltid for hånden.</li>
<li>Deretter forteller du henne bare med dine egne ord hva som skjer, akkurat som om du fortalte det til meg. Hvis du en gang starter en ny samtale, limer du først inn aktiveringsteksten.</li></ol>
<div class="box gold"><b>Hun svarer deg alltid slik:</b> hun trekker tre tilfeldige kort for deg, forklarer hva hvert av dem betyr i din situasjon (hva som skjer akkurat nå, hva du ikke ser og hvor det er på vei), og til slutt sier hun hva du skal gjøre, hva du ikke skal gjøre, og gir deg én setning å ta med deg.</div>
<div class="box"><b>Eksempel.</b> Du skriver: <i>«Jeg har møtt en mann på jobben, han er Jomfru, han ser ofte på meg, men han snakker ikke med meg.»</i><br>
Hun trekker kanskje To begre, Sverdenes knekt opp ned og Stjernen. Hun forklarer at tiltrekningen er gjensidig, at han er sjenert og redd for å gjøre feil, og at veien er åpen. Og hun sier: ta det første lille steget selv, ikke press ham, og ikke fortell det til noen ennå.</div>
<p class="small">Kortene gir råd, men de bestemmer ikke for deg. Bruk henne til å tenke gjennom ting med større ro, aldri til å kontrollere et annet menneske.</p></div>

<div class="page"><h2>Aktiveringsteksten din</h2><p>Kopier alt som står i den mørke boksen, nøyaktig slik det er.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Steg to · Martas førti spørsmål</h2>
<p>Dette er spørsmålene som fungerer best når du spør kortene om kjærlighet. Kopier det du trenger, bytt ut det som står i <b>[hakeparentes]</b> med dine egne opplysninger, og send det til assistenten din.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Steg tre · Min lesning av møtet</h2>
<p>Denne lesningen bruker jeg ved bordet mitt når jeg vil se når to mennesker møtes. Gjør den med assistenten din ved hver nymåne: skriv <b>«Gjør lesningen av møtet for meg»</b>.</p>
<table><tr><th>Kort</th><th>Hva det viser</th></tr>
<tr><td><b>1 · Hvor jeg står</b></td><td>Energien din i dag: om du er åpen, sliten, urolig eller klar.</td></tr>
<tr><td><b>2 · Hvor han står</b></td><td>Situasjonen hans akkurat nå: hva han går gjennom, hva som opptar ham, hva han leter etter.</td></tr>
<tr><td><b>3 · Hva som fører oss sammen</b></td><td>Det som virker i deres favør: steder, mennesker, holdninger.</td></tr>
<tr><td><b>4 · Hva som holder oss tilbake</b></td><td>Det som fortsatt blokkerer møtet, på din eller hans side.</td></tr>
<tr><td><b>5 · Når og hvordan</b></td><td>Utsiktene for møtet: stemningen, typen situasjon og om det er nær, eller om det må få tid.</td></tr></table>
<h3>Slik gjør du det riktig</h3><ol>
<li>Gjør det om kvelden, i ro, med portrettet ditt foran deg.</li>
<li>Før du ber om den, puster du dypt inn tre ganger og tenker på spørsmålet ditt.</li>
<li>Skriv ned de fem kortene og datoen i brevet til universet eller i en notatbok.</li>
<li>Ikke gjenta den samme dag: gjentar du den til du får det svaret du vil ha, mister lesningen mening.</li>
<li>Les gjennom lesningene dine hver måned: du vil se hvordan energien endrer seg.</li></ol></div>
"""
    return doc('Martas personlige assistent', c)

# ───────────────────────── UP3 · DE 7 TEGNENE PÅ TVILLINGFLAMMEN DIN ─────────────────────────
SENALES = [
 ('Øynene', 'Når blikkene deres møtes for første gang, føler du at du har kjent ham hele livet. Det er ikke forelskelse ved første blikk: det er en umiddelbar gjenkjennelse. Du klarer nesten ikke å holde blikket hans, eller du klarer ikke å ta øynene fra ham.',
  'Legg merke til om blikket hans blir værende i tankene dine etter det første møtet, selv om du ikke helt husker hva han sa.'),
 ('Tallet som gjentar seg', 'Du begynner å se det samme tallet overalt: 11:11, 22:22, 333, datoen han har bursdag. På klokken, på bilskilt, på kvitteringer.',
  'Skriv ned når det skjer. Ofte dukker det opp rett før eller rett etter at du har tenkt på ham.'),
 ('Drømmen før møtet', 'Noen dager eller uker før du møter ham, drømmer du om noen du ikke helt ser ansiktet til, men som gjør deg rolig. Eller du drømmer om stedet der du senere møter ham.',
  'Ha en notatbok på nattbordet og skriv ned drømmene dine med en gang du våkner.'),
 ('Brystet', 'Det sterkeste tegnet. Når han snakker til deg for første gang, kjenner du noe i brystet: varme, et trykk, lyst til å gråte eller le uten grunn. Kroppen kjenner ham igjen før hodet gjør det.',
  'Lytt til det du kjenner i kroppen, ikke bare til det du tenker.'),
 ('Synkronisiteter', 'Tilfeldigheter begynner å skje: dere liker de samme lite kjente sangene, dere har felles venner uten å vite det, for mange år siden var dere på samme sted på samme dag.',
  'Når dere har blitt litt bedre kjent, spør ham om steder og datoer: du kommer til å bli overrasket.'),
 ('Speilet', 'En tvillingflamme viser deg sårene dine. Noen ganger vekker han ting i deg som du trodde var avsluttet, irriterer deg eller skremmer deg. Det er ikke fordi han gjør noe galt: du ser deg selv speilet i ham.',
  'Når noe ved ham opprører deg mye, spør deg selv hva det berører i deg før du blir sint på ham.'),
 ('Nærmere og lenger unna', 'I begynnelsen kommer den ene nærmere og den andre blir redd. Han kan trekke seg unna akkurat når alt går bra. Han er redd for det han føler, fordi han aldri har opplevd noe lignende.',
  'Ikke løp etter ham. Tvillingflammer finner alltid tilbake til hverandre når begge er klare.'),
]
FRASES = ['«Jeg vet ikke hvorfor, men jeg har det så godt med deg.»', '«Det føles som om jeg har kjent deg i mange år.»', '«Har vi ikke møttes før?»']
HACER = ['Vær deg selv fra første dag.', 'La ham også ta et steg mot deg: svar varmt, uten hast.',
         'Foreslå enkle ting: en kaffe, en tur.', 'Fortsett å leve livet ditt, med venninnene dine og det du liker å gjøre.',
         'Fortell ham litt etter litt hva du føler, uten drama.', 'Gi det tid: det som hører deg til, forsvinner ikke.']
NOHACER = ['Ikke snakk med ham om «tvillingflammer» eller skjebnen de første ukene: det skremmer ham.', 'Ikke skriv flere ganger på rad når han ikke svarer.',
           'Ikke sjekk sosiale medier hans eller hvem han følger.', 'Ikke krev en avgjørelse fra ham for tidlig.',
           'Ikke forandre deg selv bare for å falle i smak hos ham.', 'Ikke sammenlign ham med eksene dine.']
TEST = ['Første gang jeg så ham, føltes det som om jeg hadde kjent ham hele livet.', 'Jeg klarer nesten ikke å holde blikket hans, eller jeg klarer ikke å ta øynene fra ham.',
        'Siden jeg møtte ham, ser jeg tall som gjentar seg (11:11, 22:22…).', 'Før jeg møtte ham, drømte jeg om ham eller om noen som ligner ham.',
        'Når han snakker til meg, strammer det seg i brystet.', 'Det skjer tilfeldigheter mellom oss som er vanskelige å forklare.',
        'Vi har uvanlige interesser til felles.', 'Jeg kan være stille ved siden av ham uten at det føles ubehagelig.',
        'Han vekker ting fra fortiden i meg som jeg trodde var avsluttet.', 'Det har vært et øyeblikk da han trakk seg unna uten noen tydelig grunn.',
        'Selv når han trekker seg unna, kjenner jeg at denne historien ikke er over.', 'Han forstår meg uten at jeg må forklare så mye.',
        'Ved siden av ham vil jeg være et bedre menneske.', 'Han har allerede sagt noe som «det føles som om jeg kjenner deg».',
        'Ansiktet hans ligner det på portrettet mitt.', 'Vi møttes da jeg minst ventet det.',
        'Med ham kjenner jeg ro, selv om jeg er litt nervøs.', 'Jeg tenkte på ham rett før han skrev til meg.',
        'De som står meg nær, har sagt: «Du er annerledes med ham.»', 'Han respekterer meg og behandler meg med omtanke.',
        'Jeg kjenner at vi har noe å lære sammen.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Tegn {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Hva du skal se etter:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">KJÆRLIGHETENS PORTRETT · MARTA ELVESTAD</div><h1>De 7 tegnene<br>på tvilling-<br>flammen din</h1>
<p>Hvordan du kjenner ham igjen når han kommer, hva du gjør de første ukene så du ikke skremmer ham bort, og en test som viser deg om det er ham.</p>
<div class="firma">Med kjærlighet, Marta</div></div>

<div class="page"><h2>En tvillingflamme kommer nesten aldri slik du forestiller deg</h2>
<p>Han kommer ikke med blomster eller en sang. Noen ganger dukker han opp stille, litt kjølig, litt klossete. Noen ganger liker du ham ikke engang i begynnelsen. Og mange kvinner lar ham gå nettopp derfor: de ventet noe annet.</p>
<p>Men når to tvillingflammer møtes, dukker alltid de samme sju tegnene opp. Her forklarer jeg dem ett etter ett, så du kjenner ham igjen når han står foran deg.</p>
<div class="box gold"><h3 style="margin-top:0">Tre setninger han ofte sier første gang dere møtes</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>De sju tegnene</h2>{sen}</div>

<div class="sig"><h2>De første ukene: slik skremmer du ham ikke bort</h2>
<p>En tvillingflamme er redd for det han føler. Presser du ham, trekker han seg unna. Gir du ham rom, kommer han tilbake.</p>
<div class="box"><h3 style="margin-top:0">Hva du skal gjøre</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Hva du ikke skal gjøre</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Dette er IKKE en tvillingflamme</h3>
<p style="margin:0">At han trekker seg unna og kommer tilbake, hører med på veien. Men hvis han behandler deg dårlig, ydmyker deg, sjekker telefonen din, skiller deg fra menneskene du er glad i, eller skremmer deg, er det <b>ikke</b> en tvillingflamme. Det er ikke skjebne eller en sjelsforbindelse: det er vold. Hvis dette skjer med deg, betro deg til noen du stoler på, eller ring Mental Helses hjelpetelefon 116 123 (døgnåpen). Er du i fare, ring 112.</p></div></div>

<div class="sig"><h2>Test: er det ham?</h2>
<p>Ta den når du har sett ham minst to eller tre ganger. Kryss av for hver setning som stemmer for deg. Det tar fem minutter.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Resultatet ditt</h3>
<p style="margin:0"><b>15 til 21 avkryssede setninger:</b> alle tegnene tyder på at han er tvillingflammen din. Ta vare på forbindelsen og ikke press ham.<br>
<b>8 til 14:</b> det er en sterk forbindelse mellom dere. Gi det tid, og ta testen igjen om en måned.<br>
<b>Færre enn 8:</b> kanskje er han bare et godt menneske på veien din, eller enda en lærepenge. Ikke lukk deg: tvillingflammen din er fortsatt på vei.<br>
<b>Viktig:</b> hvis du ikke krysset av for setning 20 (han respekterer meg og behandler meg med omtanke), er han ikke for deg, uansett hvem han er.</p></div></div>
"""
    return doc('De 7 tegnene på tvillingflammen din', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp()
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # det TSL-sidene lover, må stå i PDF-en
    for frase in ['bad med roser og salt', 'grovt salt', '12 ønsker med 12 druer', 'tolv druene', 'Hva du skal ha på deg', 'Brenn arket', 'Asken', 'Lyset som viser ham veien',
                  'brevet ditt til universet', 'Hvor du skal oppbevare', 'Nymånene i 2027', 'fem minutter', 'portrettet ditt ved siden av']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'Gratisversjonene', 'TRE kort', 'HVA DU SKAL GJØRE', 'HVA DU IKKE SKAL GJØRE', 'førti spørsmål', 'lesningen av møtet', '116 123', '112']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Øynene', 'Tallet som gjentar seg', 'Drømmen før møtet', 'i brystet', 'De første ukene', 'skremmer', 'Test', '116 123']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Nyttårsritualet for kjærlighet.pdf'), tmp)
    render(a, os.path.join(dst, 'Martas personlige assistent.pdf'), tmp)
    render(l, os.path.join(dst, 'De 7 tegnene på tvillingflammen din.pdf'), tmp)
