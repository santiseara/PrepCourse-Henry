MAPA = 'Karte der früheren Leben'
LEGAL = 'Dieser Inhalt ist spiritueller und unterhaltender Natur und dient der persönlichen Reflexion. Er ersetzt keine ärztliche, psychologische, rechtliche oder finanzielle Beratung.'

def mapa():
    P = [tapa('03', 'Dein karmischer Eintrag', 'Karte der<br><i>früheren<br>Leben</i>', 'Aus welchem Leben deine Schuld stammt und wie du sie schließt')]
    P.append(pagina("""
<div class="kick">Bevor du beginnst</div><h2>Ein Brief an dich</h2>
<p>Wenn du diese Karte in den Händen hältst, dann tust du etwas, das viele ihr ganzes Leben lang aufschieben: <b>Du siehst dir aus der Nähe an, was sich wiederholt</b>.</p>
<p>Jahrelang gibst du alles, arbeitest, sparst, kümmerst dich um andere. Und trotzdem nimmt immer etwas das mit, was zu dir kommen sollte. Das liegt nicht an mangelnder Mühe. In der karmischen Numerologie nennen wir es eine alte Schuld: etwas, das in einem anderen Leben offen blieb und sich in diesem meldet.</p>
<p>Auf diesen Seiten entdeckst du, was deine Zahlen verbergen: <b>wer du in jenem Leben bist</b>, welchen <b>Namen du darin trägst</b>, <b>wie viele Leben sich noch immer in dir melden</b> und welches die schwerste Schuld hinterlassen hat, <b>wer aus deinem heutigen Leben schon an deiner Seite ging</b> und auch dein <b>Zeichen</b>.</p>
<p>Lies langsam, am besten in einem ruhigen Moment, mit etwas Warmem zu trinken. Manches spricht sofort zu dir, anderes ergibt erst mit der Zeit einen Sinn.</p>
<p>Du musst nichts können und nichts nachsprechen. Dein Teil ist, zu lesen und deine Zeichen aufzuschreiben.</p>
<div class="firma">Elias Varela</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Die Karte ist Teil des Karmischen Ausgleichsrituals. Mit ihr bekommst du drei Geschenke: <i>Die Erleichterung der Ersten Nacht</i> (Aufnahme), <i>Die Karte der Karmischen Bindungen</i> und <i>Der Kalender deiner Stärksten Tage</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Schritt 1</div><h2>Finde deine drei Zahlen</h2>
<p>Sie entstehen aus deinem Geburtsdatum und deinem Namen, also aus denselben Angaben wie im Test:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Die Zahl deines Weges</h3>
<p>Zähle <b>alle Ziffern</b> deines Geburtsdatums zusammen. Ist das Ergebnis größer als 9, zähle weiter zusammen, bis eine einzige Ziffer bleibt.</p>
<h3>2 · Die Zahl deines Tages</h3>
<p>Nimm nur den <b>Tag</b> deiner Geburt und mach dasselbe (23 ergibt 2 + 3 = 5).</p>
<h3>3 · Deine karmische Zahl</h3>
<p>Zähle die Zahl deines Weges, die Zahl deines Tages und die <b>Anzahl der Buchstaben deines Namens</b> zusammen (wie im Test eingegeben, mit Leerzeichen) und führe alles auf eine Ziffer zurück. <b>Das ist die Zahl, die im Test noch verschlossen war.</b></p></div>
<div class="caja violeta"><b>Beispiel:</b> Helga, geboren am 14. April 1968.<br>
Weg: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Tag: 14 → 1+4 = <b>5</b><br>
Karmisch: 6 + 5 + 5 Buchstaben (H-e-l-g-a) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Trag deine ein:</b></p>
<div class="fila"><div class="casillero"><small>Weg</small><div class="v"></div></div><div class="casillero"><small>Tag</small><div class="v"></div></div><div class="casillero"><small>Karmisch</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Schritt 2</div><h2>Wie dein Ausgleich funktioniert</h2>
<img class="fotito" src="{img('52')}">
<p>Das Karmische Ausgleichsritual hat drei Schritte, immer in derselben Reihenfolge:</p>
<p><b>1. Die Schuld finden.</b> Der Test zeigt ein Leben, nämlich das, das heute am schwersten auf dir lastet. So eine Schuld kommt selten allein, deshalb stehen in der Karte alle.</p>
<p><b>2. Jede Schuld schließen, eine nach der anderen.</b> Das ist eine Geste, die die Linie von Meister Salim seit Generationen hütet. Da ist keine schwarze Magie dabei und nichts gegen deinen Glauben.</p>
<p><b>3. Alles schwarz auf weiß haben.</b> Genau das ist diese Karte: wer du in jenem Leben bist, welche Schuld offen bleibt und welche Geste hilft, sie zu schließen.</p>
<div class="caja"><b>Dein Teil:</b> Lies in Ruhe deinen Eintrag, hör heute Abend die Aufnahme <i>Die Erleichterung der Ersten Nacht</i> und schreib in den nächsten Tagen deine Zeichen auf (der Platz dafür ist am Ende der Karte).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Neun Einträge</div><h2>Bevor du deine Zahl liest</h2>
<p>Jede karmische Zahl birgt einen Eintrag: ein Leben, das eine so tiefe Spur hinterlassen hat, dass sie die Zeit überdauert. In jedem findest du:</p>
<ul class="cobro">
<li><b>Wer du in jenem Leben bist:</b> die Zeit, den Ort und deine Rolle.</li>
<li><b>Den Namen, den du trägst:</b> drei Möglichkeiten. Bleib bei dem, der beim Lesen etwas in dir berührt.</li>
<li><b>Die Schuld, die offen geblieben ist</b>, und <b>wie viele Leben sich noch in dir melden</b>.</li>
<li><b>Wo sie sich heute meldet:</b> bei Geld, Liebe, Körper oder Ruhe. Achte auf den Bereich, den du im Test gewählt hast.</li>
<li><b>Wer an deiner Seite ging:</b> jemand aus deinem heutigen Leben.</li>
<li><b>Dein Zeichen:</b> ein Moment, in dem es sich lohnt, innezuhalten.</li>
</ul>
<div class="caja violeta">Lies zuerst deinen eigenen Eintrag. Danach, wenn du magst, die deiner Liebsten: In der <i>Karte der Karmischen Bindungen</i> zeige ich dir, wie du ihre Zahlen berechnest.</div>
<p class="small">Zeiten und Orte sind die Art, wie deine Zahlen jenes Leben beschreiben. Du musst dich an nichts „erinnern“. Achte darauf, was du heute spürst.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmische Zahl {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Wer du in jenem Leben bist</h3><p>{e(r['quien'])}</p>
<h3>Der Name, den du trägst</h3>
<div class="nombres"><div><small>Wenn du eine Frau bist</small>{e(r['nombres'][0])}</div><div><small>Wenn du ein Mann bist</small>{e(r['nombres'][1])}</div></div>
<h3>Die Schuld, die offen geblieben ist</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Eintrag {n}'))
        P.append(pagina(f"""
<div class="kick">Karmische Zahl {n} · Fortsetzung</div>
<h3 style="margin-top:0">Wo sie sich heute meldet</h3><ul class="cobro">{cobro}</ul>
<h3>Wer an deiner Seite ging</h3><p>{e(r['quien_hoy'])}</p>
<h3>Dein Zeichen</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Die Geste, die diese Schuld schließt:</b> {GESTEN[n]}</div>
""", f'Eintrag {n}'))
    P.append(pagina("""
<div class="kick">Nach dem Ausgleich</div><h2>Dein Weg, Tag für Tag</h2>
<div class="caja"><h3 style="margin-top:0">Die ersten Nächte</h3><p>Du hörst die Aufnahme und lässt deinen Körper ausruhen. Du liegst da und atmest ruhiger. Mehr braucht es nicht.</p>
<h3>Die erste Woche</h3><p>Du liest deinen Eintrag, am besten mehr als einmal. Du fängst an zu bemerken, was sich wiederholt: dieselben Situationen, dieselben Gedanken.</p>
<h3>Die nächsten Wochen</h3><p>Du machst die Geste aus deinem Eintrag und führst das Tagebuch der Zeichen. Ein Satz am Tag genügt.</p>
<h3>Nach dreißig Tagen</h3><p>Du gehst zur ersten Seite des Tagebuchs zurück und vergleichst. Was siehst du heute anders? Was lastet nicht mehr auf dir?</p></div>
<p class="small">Jeder geht in seinem eigenen Tempo. Es ist ein Weg zu dir selbst und kein Versprechen auf Geld oder Ereignisse. Wenn dir an einem Tag die Kraft fehlt, leg die Karte weg und komm zurück, wann du möchtest.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Dein Tagebuch der Zeichen</div><h2>Schreib auf, was geschieht</h2>
<p class="small">Das Datum und was passiert ist. Auch wenn es nach Zufall aussieht.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Zum Abschluss</div><h2>Was Meister Salim mir gesagt hat</h2>
<p>In der Nacht, in der sich meine eigene Schuld schloss, sagte Meister Salim etwas zu mir, das ich nie vergessen werde:</p>
<p class="senal">„Was der Gerichtsvollzieher mitnimmt, nimmt dir nicht deinen Wert. Dein Wert war immer hier. Er war nur verdeckt.“</p>
<p style="margin-top:3mm">Ein Blatt Papier verändert kein Leben. Es verändert sich, wenn du anders auf deine Geschichte blickst und aufhörst zu tragen, was du ablegen darfst.</p>
<p>Bewahr diese Karte auf. Komm zu ihr zurück, wenn du zweifelst.</p>
<div class="firma">Von Herzen, Elias</div>
<div class="caja" style="margin-top:6mm"><b>Eine Garantie wie ein Handschlag.</b> Wenn du innerhalb von 30 Tagen spürst, dass es nichts für dich ist, antworte auf die E-Mail mit deiner Kaufbestätigung, und wir geben dir jeden Cent zurück. Ohne Fragen. Die drei Geschenke behältst du trotzdem.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTEN = {
1: "Gib diese Woche eine Sache ab, die du sonst immer selbst erledigst, und lass zu, dass jemand sie auf seine Weise macht.",
2: "Sag einem Menschen ruhig und in einem einzigen Satz das, was du sonst verschweigst.",
3: "Mach etwas mit deinen eigenen Händen und setz deinen Namen darunter. Zeig es einem Menschen.",
4: "Nimm einen Tag lang keine fremden Sorgen auf dich. Antworte auf jede Bitte: „Ich überlege es mir und sage dir Bescheid.“",
5: "Ruf jemanden an, der einmal auf dich gewartet hat. Ohne Grund. Nur um zu fragen, wie es geht.",
6: "Bitte jemanden um eine Kleinigkeit für dich und nimm sie an, ohne dich zu rechtfertigen.",
7: "Teil etwas, das du weißt und das jemandem nützen kann, auch wenn niemand danach fragt.",
8: "Lass eine kleine Rechnung los: einen Gefallen, einen Groll oder das Rechthaben in einem alten Streit. Schreib auf, wie es dir damit geht.",
9: "Verabschiede dich von etwas, das ohne ein Wort zu Ende ging: Schreib einen Brief, den du nicht abschicken musst.",
}

TIPOS = {
 'Spiegel': ("Ihr tragt dieselbe Zahl: Einer sieht sich im anderen. Deshalb versteht ihr euch ohne Worte … und deshalb funkt es manchmal, ohne dass jemand weiß, warum.", "Die Schuld des Spiegels ist der Stolz: Niemand will zuerst nachgeben.", "Gib einmal nach, in einer kleinen Sache, und verlange nichts dafür."),
 'Ergänzung': ("Eure Zahlen ergeben zusammen zehn: Ihr ergänzt euch. Was dem einen Menschen fehlt, bringt der andere mit.", "Die Schuld der Ergänzung ist die Abhängigkeit: Einer trägt, was der andere nicht tut.", "Jeder von euch nimmt seinen eigenen Teil wieder an sich, auch wenn es am Anfang schwerfällt."),
 'Weggefährten': ("Eure Zahlen liegen nebeneinander: In einem anderen Leben geht ihr Seite an Seite, im selben Handwerk oder in derselben Familie.", "Die Schuld der Weggefährten ist die Rivalität: wer weiter gekommen ist, wer mehr getan hat.", "Sag diesem Menschen laut eine Sache, die er gut macht."),
 'Schuld der Fürsorge': ("In einem früheren Leben kümmert sich einer von euch um den anderen und gibt alles. Deshalb ist heute Zärtlichkeit zwischen euch, manchmal aber auch Groll.", "Die Schuld der Fürsorge ist der Vorwurf: „Nach allem, was ich für dich getan habe.“", "Bedanke dich für das, was du von diesem Menschen hast, und lass los, was er von dir bekommen hat. Gegeben ist gegeben."),
 'Meister und Schüler': ("Einer von euch soll dem anderen etwas beibringen. Nicht immer ist es der Ältere: Manchmal ist der Jüngere der Meister.", "Die Schuld von Meister und Schüler ist die Distanz: Einer spürt, dass der andere nicht zuhört.", "Frag diesen Menschen, was er von dir gelernt hat, und sag ihm, was du von ihm lernst."),
}
def tipo(a, b):
    if a == b: return 'Spiegel'
    if a + b == 10: return 'Ergänzung'
    if abs(a - b) == 1: return 'Weggefährten'
    if (a + b) % 3 == 0: return 'Schuld der Fürsorge'
    return 'Meister und Schüler'
ABREV = {'Spiegel': 'S', 'Ergänzung': 'E', 'Weggefährten': 'W', 'Schuld der Fürsorge': 'F', 'Meister und Schüler': 'M'}
VINCULOS = 'Karte der Karmischen Bindungen'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Geschenk 2', 'Karte der<br><i>Karmischen<br>Bindungen</i>', 'Wer aus deiner Familie mit dir eine alte Schuld trägt')]
    P.append(pagina("""
<div class="kick">Wozu dieses Geschenk</div><h2>Wenn die Schuld auch andere betrifft</h2>
<p>Manchmal bleibt eine alte Schuld nicht bei einem Menschen: <b>Sie betrifft auch die, die ihm nahestehen</b>. Es gibt Menschen in der Familie, die sie mit dir tragen, und daher kommt diese Distanz, diese Spannung oder Traurigkeit, die sich niemand erklären kann.</p>
<p>Denk an Renate, von der ich im Video erzähle. Sie ist nur ein Beispiel, aber vielleicht kennst du so jemanden: Ihr Sohn lässt sich seit fast zwei Jahren nicht mehr blicken. In solchen Zahlen ist die schwerste oft die Schuld gegenüber den Nächsten. Dann fängt man genau bei ihm an.</p>
<p>Mit dieser Karte siehst du, Mensch für Mensch, <b>welche karmische Bindung euch verbindet</b>, welche Schuld zwischen euch am häufigsten offen bleibt und <b>welche eine Geste sie lockern kann</b>.</p>
<div class="caja violeta"><b>Was du brauchst:</b> deine karmische Zahl (du findest sie mit der Karte der früheren Leben) sowie das Geburtsdatum und den Namen des anderen Menschen.</div>
""", F))
    P.append(pagina("""
<div class="kick">Schritt 1</div><h2>Berechne die Zahl des anderen</h2>
<p>Genau so wie deine eigene:</p>
<p><b>Weg:</b> alle Ziffern des Geburtsdatums, auf eine zurückgeführt.<br><b>Tag:</b> der Geburtstag, auf eine Ziffer zurückgeführt.<br><b>Karmisch:</b> Weg + Tag + Anzahl der Buchstaben des Namens, auf eine Ziffer zurückgeführt.</p>
<div class="caja"><b>Beispiel:</b> Thomas, geboren am 2. September 1991.<br>Weg: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Tag: <b>2</b> · Karmisch: 4 + 2 + 6 Buchstaben = 12 → <b>3</b></div>
<p>Trag hier die Menschen ein, die dir am wichtigsten sind:</p>
<table><tr><th>Name</th><th>Karmische Zahl</th><th>Bindung</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Schritt 2</div><h2>Finde eure Bindung in der Tabelle</h2>
<p>Such deine Zahl in der linken Spalte und die Zahl des anderen Menschen in der oberen Zeile. Der Buchstabe zeigt dir, welche Bindung euch verbindet.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>S</b> Spiegel · <b>E</b> Ergänzung · <b>W</b> Weggefährten · <b>F</b> Schuld der Fürsorge · <b>M</b> Meister und Schüler</p>
<div class="caja">Es gibt keine „schlechte“ Bindung. Jede bringt etwas Schönes mit, und jede kann ihre eigene Schuld haben. Zu wissen, welche Schuld es ist, ist die halbe Arbeit. Die andere Hälfte ist die Geste, die du bei jeder Bindung findest.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Bindung · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Was euch verbindet</h3><p>{e(que)}</p>
<h3>Die Schuld, die oft offen bleibt</h3><p>{e(cuenta)}</p>
<h3>Die Geste, die sie lockert</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Worauf du achten kannst:</b> ob ihr ein wenig länger miteinander redet, ob sich Themen, die sonst immer im Streit endeten, ruhig ansprechen lassen und wie es dir nach so einem Gespräch geht.</div>
<h3>Meine Notizen</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Für jede Bindung</div><h2>Der Brief, den du nicht abschickst</h2>
<p>Wenn zwischen euch etwas festgefahren ist und du nicht weißt, wo du anfangen sollst, fang hier an.</p>
<p><b>1.</b> Schreib diesem Menschen an einem ruhigen Abend einen Brief, von Hand und ohne etwas zu beschönigen: was dir wehtut, was dir fehlt, was nie gesagt werden konnte.</p>
<p><b>2.</b> Schreib ans Ende: <em>„Was zwischen uns offen geblieben ist, in diesem Leben oder in einem anderen, darf sich heute schließen.“</em></p>
<p><b>3.</b> Schick ihn nicht ab. Falte ihn dreimal und leg ihn für sieben Tage in einen Umschlag.</p>
<p><b>4.</b> Lies ihn am siebten Tag noch einmal. Wenn etwas darin steht, das du wirklich sagen willst, sag es mit deinen eigenen Worten. Wenn nicht, zerreiß ihn.</p>
<div class="caja violeta">Wir haben keinen Einfluss darauf, was der andere Mensch tut. Wir haben Einfluss darauf, mit welcher Haltung wir in das Gespräch gehen. Oft reicht das, um zum Hörer zu greifen.</div>
<p class="small" style="margin-top:4mm">Wenn dir eine Beziehung schadet, musst du sie nicht reparieren. Deine Sicherheit geht vor. {LEGAL}</p>
""", F))
    portada(f'Geschenk 2 - {VINCULOS}', P[0]); a_pdf('bindungen.html', f'Geschenk 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
ANIO = 2027
def numero_del_dia(d): return red(sum(int(c) for c in d.strftime('%Y%m%d')))
def _dias(k):
    out = {m: [] for m in range(1, 13)}; d = datetime.date(ANIO, 1, 1)
    while d.year == ANIO:
        if numero_del_dia(d) == k: out[d.month].append(d.day)
        d += datetime.timedelta(days=1)
    return out
def dias_fuerza(n): return _dias(n)
def dias_cierre(n): return _dias(n - 1 if n > 1 else 9)
QUE_HACER = {1: "etwas Neues anfangen, eine Idee vorstellen, den ersten Schritt machen", 2: "verhandeln, um etwas bitten, dich mit jemandem versöhnen",
             3: "zeigen, was du machst, und das Wort ergreifen", 4: "Haushaltskasse und Papiere ordnen",
             5: "aufbrechen, die Richtung ändern, etwas wagen", 6: "Familie und Zuhause: für andere sorgen und für dich sorgen lassen",
             7: "lernen, mit klarem Kopf entscheiden, um Rat fragen", 8: "deinen Anteil einfordern und Geldangelegenheiten abschließen",
             9: "Abschnitte beenden, Vergangenes verabschieden, verzeihen"}
CALENDARIO = 'Kalender deiner Stärksten Tage'

def calendario_():
    F = f'Kalender {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Geschenk 3 · {ANIO}', 'Kalender<br><i>deiner<br>Stärksten<br>Tage</i>', 'Das ganze Jahr, berechnet aus deiner Zahl')]
    P.append(pagina(f"""
<div class="kick">So benutzt du ihn</div><h2>Nicht alle Tage sind gleich</h2>
<p>Es gibt Tage im Monat, die dir laut Numerologie wohlgesonnener sind als andere. Das sind die, an denen <b>die Zahl des Tages dieselbe ist wie deine karmische Zahl</b>.</p>
<p>In diesem Kalender findest du für das ganze Jahr {ANIO}:</p>
<div class="caja"><p><b>✦ Deine stärksten Tage.</b> Für das, was wichtig ist: bitten, anfangen, entscheiden.</p>
<p style="margin:0"><b>○ Deine Tage des Abschließens.</b> Zum Loslassen: Liegengebliebenes beenden, verzeihen, Vergangenes verabschieden.</p></div>
<h3>So berechnest du die Zahl eines Tages</h3>
<p>Zähle alle Ziffern des Datums zusammen und führe sie auf eine zurück. Zum Beispiel der 15. März {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Geh zur Seite deiner karmischen Zahl (du findest sie mit der Karte der früheren Leben) und markiere deine Tage in einem normalen Kalender. Du musst nichts auf den Kopf stellen: Heb dir für diese Tage einfach auf, was dir am Herzen liegt.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmische Zahl {n} · {ANIO}</div><h2>Deine stärksten Tage</h2>
<p class="small" style="max-width:92mm">Eine gute Zeit für: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Monat</th><th>✦ Stärkste Tage</th><th style="width:30%">○ Abschließen</th></tr>{filas}</table>
""", f'{F} · Zahl {n}'))
    P.append(pagina(f"""
<div class="kick">Ein Rat von Elias</div><h2>Wie du deinen Tag gut nutzt</h2>
<p><b>Am Abend davor:</b> Schreib auf einen Zettel eine Sache, die du in Bewegung bringen willst.</p>
<p><b>An dem Tag:</b> Ruf an, schreib, bitte. Tu das, was du schon lange aufschiebst.</p>
<p><b>Am Abend:</b> Schreib ins Tagebuch der Zeichen, was passiert ist, auch wenn es nur eine Kleinigkeit war.</p>
<div class="caja">Fang an den Tagen des Abschließens nichts Neues an. Nutze sie, um etwas zu beenden: Geliehenes zurückgeben, Liegengebliebenes erledigen, um Verzeihung bitten oder verzeihen.</div>
<p>Und wenn etwas Dringendes auf einen gewöhnlichen Tag fällt? Dann tu es. Der Kalender soll dir helfen, nicht dich aufhalten.</p>
<p class="small" style="margin-top:4mm">Schieb Entscheidungen über Gesundheit und Geld nicht wegen des Kalenders auf. {LEGAL}</p>
""", F))
    portada(f'Geschenk 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('kalender.html', f'Geschenk 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_()
