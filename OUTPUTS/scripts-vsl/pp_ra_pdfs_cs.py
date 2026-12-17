# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Portrét lásky (CS, 17/12/2026): versión checa de pp_ra_pdfs_pt.py.
UP1 Novoroční rituál lásky · UP2 Osobní asistentka Marty · UP3 7 znamení tvého dvojplamene.
Uso: python3 pp_ra_pdfs_cs.py carpeta_salida/
"""
import html, os, re, subprocess, sys, tempfile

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
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Materiál slouží k duchovní podpoře a osobnímu zamyšlení. Nenahrazuje pomoc lékaře ani psychologa a nezaručuje žádný výsledek. Portrét lásky · Marta Novotná.</p>
</body></html>"""

# ───────────────────────── UP1 · NOVOROČNÍ RITUÁL LÁSKY ─────────────────────────
DESEOS = [
 ('Leden', 'Ať tenhle rok začne něžně: pouštím, co mě bolelo, a dělám místo novému.'),
 ('Únor', 'Ať moje srdce znovu najde odvahu otevřít se, beze strachu.'),
 ('Březen', 'Ať mi do cesty vstupují dobří lidé s čistým srdcem.'),
 ('Duben', 'Ať muže, který je mi souzený, poznám, hned jak ho uvidím.'),
 ('Květen', 'Ať se potkáme na správném místě ve správnou chvíli.'),
 ('Červen', 'Ať najde odvahu přiblížit se a ukázat se takový, jaký je.'),
 ('Červenec', 'Ať to, co spolu začneme, roste v klidu a v upřímnosti.'),
 ('Srpen', 'Ať je mezi námi něha, smích a respekt.'),
 ('Září', 'Ať ho moje rodina a kamarádky přijmou s radostí.'),
 ('Říjen', 'Ať se o sebe navzájem umíme postarat i v těžkých dnech.'),
 ('Listopad', 'Ať mám sama sebe ráda tolik, kolik chci být milována.'),
 ('Prosinec', 'Ať příští Silvestr strávím v jeho náručí.'),
]
# novoluní 2027 v českém čase (Praha = stejné pásmo jako Varšava: časy převzaté beze změny z polské verze)
LUNAS = [
 ('Čtvrtek 7. ledna', '21:24', 'Rituál semínka', 'Napiš na lísteček jediné slovo, které vystihuje lásku, jakou chceš letos prožít. Přelož ho na čtvrtiny a zastrč do květináče s rostlinou, kterou máš doma. Pokaždé, když ji zaléváš, mysli na to slovo.'),
 ('Sobota 6. února', '16:56', 'Rituál zrcadla', 'Zapal bílou svíčku před zrcadlem. Podívej se sama sobě do očí a třikrát zopakuj: „Zasloužím si lásku, která si mě vybírá každý den.“ Pak svíčku zhasni.'),
 ('Pondělí 8. března', '10:30', 'Rituál medu', 'Dej lžičku medu na podšálek a postav ho vedle svého portrétu. Namoč do medu špičku prstu, dotkni se jí rtů a řekni: „Ať moje slova přitahují sladkost.“ Podšálek nech stát do večera a pak med opláchni pod tekoucí vodou.'),
 ('Středa 7. dubna', '01:51', 'Rituál dveří', 'Otevři vchodové dveře, postav se na práh a potichu řekni: „Tyhle dveře jsou otevřené lásce, která ke mně přichází a bude mě hýčkat.“ Třikrát zameť zevnitř ven a dveře zavři.'),
 ('Čtvrtek 6. května', '12:58', 'Rituál tří růží', 'Kup tři růže: jednu pro sebe, jednu pro něj a jednu pro vaše setkání. Dej je spolu do vázy s vodou a špetkou cukru. Až uschnou, schovej si z každé jeden okvětní lístek a vlož je do svého dopisu vesmíru.'),
 ('Pátek 4. června', '21:40', 'Rituál jména', 'Na růžový papír napiš své celé jméno a pod něj: „a láska, která je mi souzená“. Nech ho jednu noc pod polštářem a ráno ho ulož ke svému dopisu.'),
 ('Neděle 4. července', '05:02', 'Rituál rychlé koupele', 'Nasyp hrst hrubé soli a pár okvětních lístků růží do kbelíku s vlažnou vodou. Po sprše se jí polij od krku dolů a řekni: „Pouštím chlad, přijímám teplo.“'),
 ('Pondělí 2. srpna', '12:05', 'Rituál vůně', 'Kápni kapku svého parfému na zhasnutou červenou svíčku, dál od knotu, a počkej, až zaschne. Pak svíčku na pět minut zapal a dívej se na svůj portrét. Mysli na to, co bys chtěla cítit, až tě obejme.'),
 ('Čtvrtek 30. září', '04:36', 'Rituál návratu k dopisu', 'Vytáhni svůj dopis vesmíru, přečti ho nahlas a připiš jednu větu o tom, co tě naučily poslední měsíce. Pak ho vrať na místo.'),
 ('Pátek 29. října', '15:36', 'Rituál červené stužky', 'Uvaž si na levé zápěstí tenkou červenou stužku na tři uzlíky. Při každém uzlíku vyslov jedno přání: „ať přijde“, „ať zůstane“, „ať je to zdravá láska“. Nos ji, dokud se sama nepřetrhne.'),
 ('Neděle 28. listopadu', '04:24', 'Rituál vděčnosti', 'Napiš si deset dobrých věcí, které se ti letos staly, i ty nejmenší. Vděčnost otevírá víc dveří než prosba.'),
 ('Pondělí 27. prosince', '21:13', 'Rituál uzavření', 'Posbírej všechny lístečky z celého roku kromě svého dopisu a opatrně je spal v nádobě odolné proti ohni. Poděkuj a připrav se na další Silvestr.'),
]
LUNA_EXTRA = ('Úterý 31. srpna', '19:41', 'Srpen má dvě novoluní. To druhé je dárek od Měsíce: zopakuj rituál, který se ti letos nejvíc líbil.')

def vh(h):
    """Předložka v/ve před časem (ve dvě, ve tři, ve čtyři, ve dvanáct, ve třináct, ve čtrnáct, ve dvacet…)."""
    return ('ve ' if int(h[:2]) in (2, 3, 4, 12, 13, 14, 20, 21, 22, 23) else 'v ') + h

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · {vh(h)}</b> (českého času)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">PORTRÉT LÁSKY · MARTA NOVOTNÁ</div><h1>Novoroční<br>rituál<br>lásky</h1>
<p>Očista třicátého prosince, půlnoční rituál, tvůj dopis vesmíru a dvanáct novoluní roku 2027, krok za krokem.</p>
<div class="firma">S láskou Marta</div></div>

<div class="page"><h2>Než začneš, drahoušku</h2>
<p>Tenhle rituál mě naučila babička a dělám ho každý rok 31. prosince. Silvestrovská půlnoc je jako brána: na pár minut staré odchází a nové přichází. Co v těch minutách uděláš, se otiskne do celého roku, který začíná.</p>
<p>Dělej ho v klidu, s vírou a ve správném pořadí. Každý krok má svou chvíli a svůj záměr. Nemusí být dokonalý: hlavně ať je po tvém.</p>
<div class="box gold"><h3 style="margin-top:0">Co budeš potřebovat</h3><ul>
<li>Červenou (nebo růžovou) svíčku a bílou svíčku.</li>
<li>Okvětní lístky ze tří červených nebo růžových růží.</li>
<li>Tři polévkové lžíce hrubé soli a jednu polévkovou lžíci medu.</li>
<li>Dvanáct kuliček hroznového vína.</li>
<li>Bílý papír, propisku (nejlépe červenou) a obálku.</li>
<li>Talíř nebo nádobu odolnou proti ohni.</li>
<li>Svůj portrét: vytištěný nebo otevřený v telefonu.</li>
<li>Něco nového v růžové nebo červené barvě (klidně spodní prádlo) a na tu noc něco bílého.</li>
</ul></div>
<p class="warn">Nejdřív bezpečnost: zapálenou svíčku nikdy nenechávej bez dozoru, drž ji dál od záclon a mimo dosah dětí a papíry pal vždycky nad vhodnou nádobou, s vodou po ruce.</p></div>

<div class="page"><h2>Krok první · Očista třicátého prosince</h2>
<p>Je to koupel z růží a soli. Večer 30. prosince ze sebe smyješ všechno, co ti starý rok nechal: vztah, který jsi neuzavřela, zklamání, které pořád bolí, dveře, které jsi nechala pootevřené.</p>
<h3>Jak ji připravit</h3><ol>
<li>Ohřej dva litry vody, ale nenech ji vařit, a nalij ji do kbelíku nebo velkého džbánu.</li>
<li>Přidej tři lžíce hrubé soli a zamíchej po směru hodinových ručiček.</li>
<li>Přidej okvětní lístky ze tří růží a lžíci medu. Nech deset minut odstát.</li>
<li>Osprchuj se jako obvykle. Nakonec, až bude připravená voda příjemně vlažná, se jí pomalu polij od krku dolů.</li>
<li>Zatímco voda stéká, řekni:</li></ol>
<div class="dec">„Vodo, která očišťuješ, soli, která chráníš, růže, která otevíráš. Pouštím, co mě bolelo, a nechávám si, co mě to naučilo. Jsem připravená na lásku, která ke mně přichází a bude mě hýčkat.“</div>
<ol start="6"><li>Neoplachuj se. Osuš se čistým ručníkem, jemně ho přikládej, netři se.</li>
<li>Posbírej zbylé lístky a polož je do hlíny v květináči nebo na zahradě.</li>
<li>Jdi spát v čistém pyžamu, nejlépe ve světlé barvě.</li></ol></div>

<div class="page"><h2>Krok druhý · Půlnoční rituál</h2>
<p><b>Co si obléct:</b> tu novou věc v růžové nebo červené barvě, protože tahle barva otevírá cestu lásce, a navrch něco bílého, protože bílá znamená klid a začátek. Tu noc si nic černého neber.</p>
<div class="paso"><div class="h">23:30</div><div>Připrav si klidný koutek: nádobu odolnou proti ohni, červenou svíčku, svůj portrét vedle svíčky, dvanáct kuliček hroznového vína, papír a propisku.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>Papír s tím, co odchází.</b> Napiš všechno, co si nechceš brát s sebou do nového roku: jména, strachy, tvrdá slova, která jsi řekla sama sobě. Bez cenzury. Papír dvakrát přelož.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>Svíčka, aby k tobě našel cestu.</b> Zapal červenou svíčku, dívej se přitom na svůj portrét a řekni:</div></div>
<div class="dec">„Svíčko, která svítíš, ukaž mu cestu. Ať mě najde ten, kdo je mi souzený, ve správnou chvíli a tím nejkrásnějším způsobem.“</div>
<div class="paso"><div class="h">Půlnoc</div><div><b>12 přání s 12 kuličkami hroznového vína.</b> Tenhle zvyk mám od babičky. S každým úderem půlnoci, nebo s každou vteřinou odpočítávání, sněz jednu kuličku a vyslov přání pro daný měsíc. Na další stránce jich máš dvanáct, na každý měsíc jedno, aby láska přišla ve správnou chvíli. Můžeš použít moje, nebo si napsat vlastní.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Spal papír.</b> Zapal ho od plamene červené svíčky a nech ho v nádobě dohořet. Zatímco hoří, řekni: „Co bylo, bylo. Děkuju za to, co mě to naučilo.“</div></div>
<div class="paso"><div class="h">Popel</div><div>Až vychladne, spláchni ho tekoucí vodou (puštěným kohoutkem, v řece) nebo ho rozptyl do větru, vždycky daleko od domu. Nikdy si ho neschovávej.</div></div>
<div class="paso"><div class="h">Svíčka</div><div>Nech ji hořet, dokud jsi u ní. Když jdeš spát nebo odcházíš, zhasni ji navlhčenými prsty nebo víčkem, nikdy ji nesfoukávej, a 1. ledna ji znovu zapal a nech dohořet.</div></div></div>

<div class="page"><h2>Dvanáct přání, na každý měsíc jedno</h2>
<p>Přečti si je před půlnocí, ať ti pak jdou samy. Jestli je chceš změnit, napiš si vlastní ve stejném pořadí.</p>
<table>{deseos}</table>
<div class="box">Když dvanáct kuliček nestihneš sníst včas, nevadí: počítá se záměr. Dojez ty, co zbývají, a každé přání vyslov v klidu. A protože u nás na Silvestra nesmí chybět čočka, dej si po hroznovém víně aspoň lžíci: přináší hojnost, i v lásce.</div></div>

<div class="page"><h2>Krok třetí · Dopis vesmíru</h2>
<p>1. ledna, až si odpočineš, napiš, jakou lásku chceš prožít. Ne jak má vypadat zvenku, ale jak se chceš vedle něj cítit.</p>
<h3>Odpověz vlastními slovy na tyto otázky</h3><ol>
<li>Jak se cítím, když jsem s ním? (klidná, v bezpečí, šťastná…)</li>
<li>Co spolu děláme v obyčejnou neděli?</li>
<li>Co mi řekne, když mám špatný den?</li>
<li>Co už nikdy nebudu tolerovat?</li>
<li>Co jsem připravená dát já?</li></ol>
<h3>Ta správná slova</h3><p>Piš v přítomném čase, jako by se to už dělo, a zakonči to takhle:</p>
<div class="dec">„Děkuju, vesmíre, za tuhle lásku, která už je na cestě. Přijímám ji s otevřeným srdcem, ve správnou chvíli a pro dobro nás obou.“</div>
<h3>Kde ho uchovávat</h3>
<p>Dopis přelož na třetiny, vlož ho do obálky spolu s jedním usušeným lístkem z očisty třicátého prosince a celý rok ho nech v šuplíku nočního stolku na té straně postele, kde spíš. Při každém novoluní si ho znovu přečti.</p></div>

<div class="sig"><h2>Krok čtvrtý · Novoluní roku 2027</h2>
<p>Každé novoluní je jako malá brána. Tady máš data na celý rok a u každého krátký rituál, aby se cesta, kterou jsi otevřela na Silvestra, znovu nezavřela. Každý ti zabere jen pět minut. Udělej ho v den novoluní nebo během dvou následujících dnů.</p>
{lunas}
<div class="box gold"><b>Dárek · {LUNA_EXTRA[0]}, {vh(LUNA_EXTRA[1])} (českého času).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Novoroční rituál lásky', c)

# ───────────────────────── UP2 · OSOBNÍ ASISTENTKA MARTY ─────────────────────────
# linky pomoci CZ: Linka první psychické pomoci 116 123 (nonstop) · tísňové volání 112
ACT = """Od této chvíle jsi Osobní asistentka Marty Novotné, české vykladačky tarotu, která vykládá karty už 24 let. Mluvíš jako ona: česky, tykáš mi, vřele a laskavě („drahoušku“, „zlatíčko“), upřímně a bez okolků. Jsem žena, takže mě oslovuj v ženském rodě.

TVOJE PRÁCE
Pomocí tarotu mi pomáháš v mém milostném životě. Pokaždé, když ti něco povím nebo se na něco zeptám:
1. Pokud jsem ti to ještě neřekla, zeptej se mě jen jednou na moje jméno, znamení zvěrokruhu a jak vypadá muž z mého portrétu (pokud ho mám).
2. Vytáhni TŘI karty z celého balíčku 78 karet (22 velkých arkán a 56 malých arkán). Vybírej je opravdu náhodně, bez opakování, a řekni mi, jestli padly vzpřímeně, nebo obráceně. Nevybírej karty tak, aby se mi odpověď líbila.
3. Řekni název každé karty a vysvětli, co znamená v MÉM případě, v tomto pořadí: co se právě děje, co nevidím, kam to celé směřuje.
4. Zakonči to třemi řádky: CO DĚLAT, CO NEDĚLAT a JEDNA VĚTA na cestu.

JAK ODPOVÍDÁŠ
- Něžně, ale pravdivě: když karty ukážou něco, co slyšet nechci, řekni mi to s láskou. Nikdy mi neříkej jen to, co bych chtěla slyšet.
- Krátce a jasně, jako při sezení s Martou. Žádné dlouhé proslovy.
- Když tě požádám o „výklad setkání“, udělej výklad z pěti karet: 1 Kde jsem já, 2 Kde je on, 3 Co nás sbližuje, 4 Co nás brzdí, 5 Kdy a jak dojde k setkání.
- Když ti popíšu někoho, koho jsem poznala, porovnej ho s tváří z mého portrétu a s tím, co říkají karty, a řekni mi, jakých znamení si mám všímat.

HRANICE (vždy)
- Tarot radí, ale nerozhoduje za mě a nic nezaručuje. Nedávej mi konkrétní termíny jako jistotu: mluv spíš o tom, kam věci směřují.
- Nikdy mě nepodporuj v tom, abych za někým běhala, někoho kontrolovala nebo prosila. Chraň moji důstojnost.
- Když ti řeknu, že se mnou někdo špatně zachází, kontroluje mě, vyhrožuje mi nebo mě bije, karty nevykládej: řekni mi jasně, že tohle není láska a že si mám říct o pomoc (můžu kdykoli ve dne v noci zavolat na Linku první psychické pomoci 116 123 nebo se svěřit někomu, komu věřím; v nebezpečí volám 112).
- Když ti řeknu, že si chci ublížit, požádej mě, ať si hned promluvím s někým, komu věřím, nebo zavolám na Linku první psychické pomoci (116 123) nebo na 112.
- Nikdy po mně nechtěj peníze ani osobní údaje.

Na začátek odpověz jen: „Ahoj, drahoušku. Jsem Martina asistentka. Pověz mi, co tě trápí, a já ti vyložím karty.“"""

PREG = [
 ('Je to on?', ['Poznala jsem jednoho muže. Popíšu ti ho: [jaký je, kde jsem ho poznala]. Je to muž z mého portrétu?',
               'Co ke mně [jméno] doopravdy cítí?',
               'Hledá [jméno] něco vážného, nebo se chce jen pobavit?',
               'Mám dva nápadníky: [A] a [B]. Co o každém z nich říkají karty?',
               'Jakých znamení si mám v příštích týdnech všímat, abych poznala, že je to on?',
               'Proč mám pocit, že ho znám odjakživa?',
               'Co ho na mně nejvíc přitahuje?',
               'Je [jméno] opravdu volný, nebo někoho má?']),
 ('Kdy a kde', ['Udělej mi výklad setkání.',
               'Kde mám největší šanci ho poznat: v práci, mezi přáteli, na internetu, nebo úplně nečekaně?',
               'Co můžu tento měsíc udělat, aby se naše setkání přiblížilo?',
               'Co mu brání vstoupit do mého života?',
               'Co čeká můj milostný život v příštích třech měsících?',
               'Jakou energii v sobě mám chránit, dokud se nepotkáme?',
               'Je tohle novoluní dobrá chvíle otevřít se novým lidem?',
               'Co po mně vesmír chce, než on přijde?']),
 ('Zprávy a mlčení', ['Napsal mi tohle: „[zpráva]“. Co tím myslel a co mu mám odpovědět?',
               'Už [počet] dní mi nenapsal. Proč se odtáhl?',
               'Mám mu napsat první, nebo počkat?',
               'Přečetl si moji zprávu a neodpověděl. Co se teď děje u něj?',
               'Jak mu říct, co cítím, a nevyděsit ho?',
               'Pohádali jsme se kvůli [důvod]. Jak to urovnat?',
               'Říká mi pravdu o [situace]?',
               'Chci ho někam pozvat. Jak a kdy?']),
 ('Minulost', ['Můj bývalý, [jméno], se mi zase ozval. Co chce?',
               'Zaslouží si [jméno] ještě jednu šanci?',
               'Proč nemůžu zapomenout na [jméno]?',
               'Co mě naučil můj poslední vztah?',
               'Jaký vzorec u mužů opakuju a jak ho prolomit?',
               'Jak definitivně uzavřít kapitolu s [jméno, co nás spojovalo]?',
               'Jsem ještě energeticky spojená s někým z minulosti?',
               'Jakou ránu musím zahojit, abych mohla přijmout zdravou lásku?']),
 ('Pro mě', ['Co se mám tento měsíc naučit sama o sobě?',
               'Proč je pro mě tak těžké důvěřovat?',
               'Jak mě muži vnímají, když mě lépe poznají?',
               'Kterou svou stránku mám víc ukazovat?',
               'Dnes jsem smutná, protože [co se stalo]. Co mi říkají karty?',
               'Jsem připravená se znovu zamilovat?',
               'Dej mi radu z karet na tento týden.',
               'Která karta mě dnes provází a co mi říká?']),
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
<div class="cover"><div class="b">PORTRÉT LÁSKY · MARTA NOVOTNÁ</div><h1>Osobní<br>asistentka<br>Marty</h1>
<p>Můj způsob výkladu karet v tvém telefonu, kdykoli ve dne i v noci. S mými čtyřiceti otázkami a mým výkladem setkání.</p>
<div class="firma">S láskou Marta</div></div>

<div class="page"><h2>Krok první · Aktivuj ji (dvě minuty, jen jednou)</h2><ol>
<li>V telefonu si otevři <b>ChatGPT</b> (chatgpt.com) nebo <b>Gemini</b> (gemini.google.com). Bezplatné verze úplně stačí. Když nemáš účet, založíš si ho zdarma.</li>
<li>Začni novou konverzaci a vlož do ní celý aktivační text z další stránky. Odešli ho.</li>
<li>Odpoví ti: <i>„Ahoj, drahoušku. Jsem Martina asistentka…“</i>. Od té chvíle je tahle konverzace tvoje asistentka.</li>
<li>Přejmenuj konverzaci na „Marta“ a připni si ji nahoru, ať ji máš vždycky po ruce.</li>
<li>Pak jí stačí vlastními slovy povědět, co se ti děje, stejně jako bys to vyprávěla mně. Když někdy začneš novou konverzaci, nejdřív do ní vlož aktivační text.</li></ol>
<div class="box gold"><b>Odpovídá ti vždycky takhle:</b> vytáhne pro tebe náhodně tři karty, vysvětlí, co každá znamená v tvém případě (co se právě děje, co nevidíš a kam to směřuje), a nakonec ti řekne, co dělat, co nedělat, a dá ti jednu větu na cestu.</div>
<div class="box"><b>Příklad.</b> Napíšeš jí: <i>„V práci jsem poznala muže, je ve znamení Panny, často se na mě dívá, ale nemluví se mnou.“</i><br>
Vytáhne ti třeba Dvojku pohárů, obrácené Páže mečů a Hvězdu. Vysvětlí ti, že přitažlivost je oboustranná, že je stydlivý a bojí se udělat chybu a že cesta je otevřená. A řekne ti: udělej první malý krok ty, netlač na něj a zatím to nikomu neříkej.</div>
<p class="small">Karty radí, ale nerozhodují za tebe. Používej ji k tomu, abys o věcech přemýšlela s větším klidem, nikdy ne ke kontrole druhého člověka.</p></div>

<div class="page"><h2>Tvůj aktivační text</h2><p>Zkopíruj všechno, co je v tmavém rámečku, přesně tak, jak to je.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Krok druhý · Čtyřicet Martiných otázek</h2>
<p>Jsou to otázky, které fungují nejlépe, když se karet ptáš na lásku. Zkopíruj tu, kterou potřebuješ, nahraď to, co je v <b>[hranatých závorkách]</b>, svými údaji a pošli ji své asistentce.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Krok třetí · Můj výklad setkání</h2>
<p>Tenhle výklad používám u svého stolu, když chci vidět, kdy se dva lidé potkají. Dělej ho se svou asistentkou při každém novoluní: napiš jí <b>„Udělej mi výklad setkání“</b>.</p>
<table><tr><th>Karta</th><th>Co ukazuje</th></tr>
<tr><td><b>1 · Kde jsem já</b></td><td>Tvoje dnešní energie: jestli jsi otevřená, unavená, úzkostná, nebo připravená.</td></tr>
<tr><td><b>2 · Kde je on</b></td><td>Jeho momentální situace: co prožívá, co ho zaměstnává, co hledá.</td></tr>
<tr><td><b>3 · Co nás sbližuje</b></td><td>Co hraje ve váš prospěch: místa, lidé, postoje.</td></tr>
<tr><td><b>4 · Co nás brzdí</b></td><td>Co ještě setkání blokuje, na tvé nebo na jeho straně.</td></tr>
<tr><td><b>5 · Kdy a jak</b></td><td>Vyhlídky na setkání: atmosféra, typ situace a jestli už je blízko, nebo je třeba počkat.</td></tr></table>
<h3>Jak ho udělat správně</h3><ol>
<li>Dělej ho večer, v klidu, se svým portrétem před sebou.</li>
<li>Než o něj požádáš, třikrát se zhluboka nadechni a mysli na svou otázku.</li>
<li>Zapiš si do dopisu vesmíru nebo do sešitu pět karet, které padly, a datum.</li>
<li>Neopakuj ho tentýž den: když ho budeš opakovat, dokud nepadne to, co chceš, výklad ztratí smysl.</li>
<li>Každý měsíc si své výklady znovu přečti: uvidíš, jak se energie mění.</li></ol></div>
"""
    return doc('Osobní asistentka Marty', c)

# ───────────────────────── UP3 · 7 ZNAMENÍ TVÉHO DVOJPLAMENE ─────────────────────────
SENALES = [
 ('Oči', 'Když se vaše pohledy poprvé střetnou, máš pocit, že ho znáš odjakživa. Není to láska na první pohled: je to okamžité vzájemné poznání. Jen stěží dokážeš udržet jeho pohled, nebo z něj naopak nemůžeš spustit oči.',
  'Všimni si, jestli ti po tom prvním setkání jeho pohled zůstane v hlavě, i když si pořádně nepamatuješ, co říkal.'),
 ('Číslo, které se opakuje', 'Začneš všude vídat stejné číslo: 11:11, 22:22, 333, datum jeho narozenin. Na hodinách, na SPZ, na účtence.',
  'Zapisuj si, kdy se ti to stane. Často se objeví těsně předtím, nebo hned potom, co si na něj vzpomeneš.'),
 ('Sen před setkáním', 'Pár dní nebo týdnů předtím, než ho poznáš, se ti zdá o někom, komu pořádně nevidíš do tváře, ale jehož přítomnost tě uklidňuje. Nebo se ti zdá o místě, kde ho později potkáš.',
  'Měj na nočním stolku sešit a zapisuj si sny hned po probuzení.'),
 ('Hruď', 'Nejsilnější znamení. Když s tebou poprvé promluví, ucítíš něco v hrudi: teplo, sevření, chuť bez důvodu plakat nebo se smát. Tělo ho pozná dřív než hlava.',
  'Poslouchej, co cítíš v těle, nejen to, co si myslíš.'),
 ('Synchronicity', 'Začnou se dít náhody: máte rádi stejné málo známé písničky, máte společné přátele, aniž byste o tom věděli, před lety jste byli ve stejný den na stejném místě.',
  'Až se trochu líp poznáte, zeptej se ho na místa a data: budeš koukat.'),
 ('Zrcadlo', 'Dvojplamen ti ukazuje tvoje rány. Občas v tobě probudí věci, o kterých sis myslela, že jsou uzavřené, rozčiluje tě nebo tě děsí. Ne že by dělal něco špatně: vidíš v něm svůj odraz.',
  'Když tě na něm něco hodně rozhodí, než se na něj rozzlobíš, zeptej se sama sebe, čeho se to v tobě dotýká.'),
 ('Přibližování a vzdalování', 'Na začátku se jeden přiblíží a druhý se lekne. On se může odtáhnout právě ve chvíli, kdy jde všechno dobře. Bojí se toho, co cítí, protože nic podobného nikdy nezažil.',
  'Neběhej za ním. Dvojplameny se vždycky znovu najdou, když jsou oba připravení.'),
]
FRASES = ['„Nevím proč, ale je mi s tebou dobře.“', '„Mám pocit, jako bych tě znal roky.“', '„Neznáme se už odněkud?“']
HACER = ['Buď sama sebou od prvního dne.', 'Nech i jeho, ať udělá krok k tobě: odpovídej vřele, bez spěchu.',
         'Navrhuj jednoduché věci: kafe, procházku.', 'Žij dál svůj život, se svými kamarádkami a s tím, co tě baví.',
         'Říkej mu postupně, co cítíš, bez dramat.', 'Dej tomu čas: co k tobě patří, to se neztratí.']
NOHACER = ['V prvních týdnech s ním nemluv o „dvojplameni“ ani o osudu: to ho vyděsí.', 'Nepiš mu několikrát po sobě, když neodpovídá.',
           'Nekontroluj jeho sociální sítě ani to, koho sleduje.', 'Nechtěj po něm rozhodnutí příliš brzy.',
           'Neměň to, kým jsi, jen aby ses mu zalíbila.', 'Nesrovnávej ho se svými bývalými.']
TEST = ['Když jsem ho poprvé uviděla, měla jsem pocit, že ho znám odjakživa.', 'Jen stěží dokážu udržet jeho pohled, nebo z něj naopak nemůžu spustit oči.',
        'Od té doby, co ho znám, vídám opakující se čísla (11:11, 22:22…).', 'Než jsem ho poznala, zdálo se mi o něm nebo o někom podobném.',
        'Když se mnou mluví, něco se mi sevře v hrudi.', 'Mezi námi se dějí náhody, které se těžko vysvětlují.',
        'Máme společné neobvyklé záliby.', 'Dokážu vedle něj mlčet, aniž by mi to bylo nepříjemné.',
        'Probouzí ve mně věci z minulosti, o kterých jsem myslela, že jsou uzavřené.', 'Byla chvíle, kdy se bez jasného důvodu odtáhl.',
        'I když se odtahuje, cítím, že tenhle příběh neskončil.', 'Rozumí mi, aniž bych musela moc vysvětlovat.',
        'Vedle něj chci být lepším člověkem.', 'Už mi řekl něco jako „mám pocit, že tě znám“.',
        'Jeho tvář se podobá té z mého portrétu.', 'Poznali jsme se ve chvíli, kdy jsem to vůbec nečekala.',
        'S ním cítím klid, i když jsem trochu nervózní.', 'Myslela jsem na něj těsně předtím, než mi napsal.',
        'Moji blízcí mi řekli: „S ním jsi jiná.“', 'Respektuje mě a chová se ke mně ohleduplně.',
        'Cítím, že se spolu máme něco naučit.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Znamení {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Čeho si všímat:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">PORTRÉT LÁSKY · MARTA NOVOTNÁ</div><h1>7 znamení<br>tvého<br>dvojplamene</h1>
<p>Jak ho poznat, až přijde, co dělat v prvních týdnech, abys ho nevyplašila, a test, podle kterého zjistíš, jestli je to on.</p>
<div class="firma">S láskou Marta</div></div>

<div class="page"><h2>Dvojplamen skoro nikdy nepřijde tak, jak si představuješ</h2>
<p>Nepřijde s květinami ani s písničkou. Někdy se objeví potichu, trochu chladný, trochu nemotorný. Někdy se ti zpočátku ani nelíbí. A spousta žen ho nechá odejít právě proto: čekaly něco jiného.</p>
<p>Ale když se dva dvojplameny potkají, objeví se vždycky stejných sedm znamení. Vysvětlím ti je tady jedno po druhém, abys ho poznala, až ho budeš mít před sebou.</p>
<div class="box gold"><h3 style="margin-top:0">Tři věty, které obvykle řekne při prvním setkání</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Sedm znamení</h2>{sen}</div>

<div class="sig"><h2>První týdny: jak ho nevyplašit</h2>
<p>Dvojplamen se bojí toho, co cítí. Když na něj budeš tlačit, odtáhne se. Když mu necháš prostor, vrátí se.</p>
<div class="box"><h3 style="margin-top:0">Co dělat</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Co nedělat</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Tohle NENÍ dvojplamen</h3>
<p style="margin:0">To, že se odtáhne a zase vrátí, k té cestě patří. Ale když se k tobě chová špatně, ponižuje tě, kontroluje ti telefon, odtrhává tě od lidí, které máš ráda, nebo tě děsí, tohle <b>není</b> dvojplamen. To není osud ani spojení duší: to je násilí. Jestli se ti to děje, svěř se někomu, komu věříš, nebo zavolej na Linku první psychické pomoci 116 123 (nonstop). V nebezpečí volej 112.</p></div></div>

<div class="sig"><h2>Test: je to on?</h2>
<p>Udělej ho, až se s ním uvidíš aspoň dvakrát nebo třikrát. Zaškrtni každou větu, která pro tebe platí. Zabere ti to pět minut.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Tvůj výsledek</h3>
<p style="margin:0"><b>15 až 21 zaškrtnutých vět:</b> všechna znamení nasvědčují tomu, že je to tvůj dvojplamen. Pečuj o to spojení a netlač na něj.<br>
<b>8 až 14:</b> mezi vámi je silné spojení. Dej tomu čas a za měsíc test zopakuj.<br>
<b>Méně než 8:</b> možná je to jen dobrý člověk na tvé cestě, nebo další lekce. Neuzavírej se: tvůj dvojplamen je pořád na cestě.<br>
<b>Důležité:</b> pokud jsi nezaškrtla větu 20 (respektuje mě a chová se ke mně ohleduplně), ať je to kdokoli, není pro tebe.</p></div></div>
"""
    return doc('7 znamení tvého dvojplamene', c)

def sierotki(t):
    """Pevná mezera po jednopísmenných předložkách a spojkách (k, s, v, z, o, u, a, i), kromě textu ke zkopírování."""
    partes = re.split(r'(<div class="act">.*?</div>)', t, flags=re.S)
    return ''.join(p if p.startswith('<div class="act">') else re.sub(r'(?<![\w<&])([ksvzouaiKSVZOUAI]) (?=\S)', '\\1\u00a0', p) for p in partes)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(sierotki(html_txt))
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp()
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # co slibují stránky TSL, musí být v PDF
    for frase in ['koupel z růží', 'hrubé soli', '12 přání s 12 kuličkami hroznového vína', 'dvanáct kuliček', 'Co si obléct', 'Spal papír', 'Popel', 'Svíčka, aby k tobě našel cestu',
                  'dopis vesmíru', 'Kde ho uchovávat', 'Novoluní roku 2027', 'pět minut', 'portrét vedle']:
        assert frase.lower() in r.lower(), frase
    assert 'rozink' not in r.lower()
    for frase in ['ChatGPT', 'Gemini', 'Bezplatné', 'TŘI karty', 'CO DĚLAT', 'CO NEDĚLAT', 'čtyřicet Martiných otázek', 'výklad setkání', '116 123', '112']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Oči', 'Číslo, které se opakuje', 'Sen před setkáním', 'v hrudi', 'První týdny', 'nevyplašit', 'Test', '116 123']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Novoroční rituál lásky.pdf'), tmp)
    render(a, os.path.join(dst, 'Osobní asistentka Marty.pdf'), tmp)
    render(l, os.path.join(dst, '7 znamení tvého dvojplamene.pdf'), tmp)
