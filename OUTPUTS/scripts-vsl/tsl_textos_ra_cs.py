# -*- coding: utf-8 -*-
"""TSL checos (cs-CZ, tykání) de Portrét lásky (Retrato del Amor CZ, 17/12/2026): clon de RA_PT.
Precios: tabla internacional fija 59,90/39,90/20,90/59,90 US$, tachado al doble. UI_CS sale de tsl_textos_cs.py (Vidas Pasadas CZ)."""
from tsl_textos import P, linea, campos, incluye, O

PRECIOS_RA_CS = {1: (59.90, 119.80), 2: (39.90, 79.80), 3: (20.90, 41.80), 4: (59.90, 119.80)}

RA_CS = {
 1: dict(
  carga='Ukládám tvůj portrét…',
  relato=P('Tvůj portrét už je nakreslený.', 'Ale karty mi ukázaly ještě jednu věc.', 'Něco z roku, který končí, <em>na tobě pořád ulpívá</em>.'),
  bajada='Právě tohle mu otevře cestu k tobě.',
  icono='🥂', ficha_small='Tvůj Silvestr', producto='Novoroční rituál lásky',
  linea=linea(('Dnes', 'Máš jeho tvář'), ('31. prosince', 'Uděláš rituál'), ('2027', '12 novoluní ho povede')),
  campos=campos(('Svíčka, která ho vede', '%s svíčka zapálená ve %s vedle tvého portrétu' % (O('růžová'), O('23:47'))),
                ('Co necháš odejít 30. prosince', 'koupel s %s a %s, se slovy, která ti dám' % (O('růží'), O('hrubou solí'))),
                ('Tvoje první novoluní', '%s, s rituálem na %s' % (O('7. ledna'), O('5 minut')))),
  frases=['Tvůj rituál už je sepsaný…', 'Krok za krokem, i s časy…', 'Zbývá ho jen přidat.'],
  argumento=P('Vaše setkání je blízko, ale cesta ještě není úplně volná. Vztah, který jsi neuzavřela, zklamání, které pořád bolí: dokud to v sobě neseš, on jde k tobě, ale chodí v kruhu.',
              'A je jedna noc v roce, která je jiná: <b>silvestrovská půlnoc je jako dveře</b>. Co uděláš v těch pár minutách, určí ráz celých dvanácti měsíců, které přijdou.'),
  si='Ano, chci svůj silvestrovský rituál',
  incluye=incluye(('Očista 30. prosince', 'Koupel s růží a hrubou solí, abys ze sebe smyla, co ti starý rok nechal.'),
                  ('Půlnoční rituál', 'Co si obléct, 12 přání s 12 kuličkami hroznového vína, papír ke spálení a svíčka, aby tě našel.'),
                  ('Dopis vesmíru', 'Jak popsat lásku, kterou chceš prožít, a kde ho během roku schovat.'),
                  ('Novoluní roku 2027', 'Data a pětiminutový rituál na každý měsíc, aby se cesta nezavřela.')),
  remate='Všechno s jednoduchými věcmi. Dostaneš to v PDF spolu se svým portrétem.',
  cita='Moje babička to dělala každý Silvestr.<br>Když si všichni připíjeli, ona otevírala dveře.',
  mark='otevřená cesta pro něj',
  pd='Silvestr je za dveřmi. Další taková noc přijde až za rok. Rituál ti přidáme k portrétu do stejného e-mailu, bez nového zadávání karty.',
  no='Ne, děkuju, Silvestr strávím jako vždycky'),
 2: dict(
  carga='Ukládám tvou objednávku…',
  relato=P('Tvůj portrét už je hotový.', 'Ale jednou přijdou pochybnosti.', 'A ve dvě ráno <em>se nebudeš mít koho zeptat</em>.'),
  bajada='S ní mě máš po ruce pokaždé, když ti srdce začne bít rychleji.',
  icono='🔮', ficha_small='Tvůj výklad ve dvě ráno', producto='Osobní asistentka Marty',
  linea=linea(('Někoho poznáš', 'Něco se v tobě pohne'), ('Napíšeš', 'Svými slovy'), ('Hned nato', 'Tři karty a co dělat')),
  campos=campos(('Co jí napíšeš', '„Je to %s, často se na mě dívá, ale %s“' % (O('Panna'), O('nic neřekne'))),
                ('Co ti odpoví', '%s, %s a co dělat tento týden' % (O('Poustevník'), O('Dvojka pohárů')))),
  frases=['Tvoje asistentka už je připravená…', 'Vykládá karty jako já…', 'Zbývá ji jen přidat.'],
  argumento=P('Stane se to: poznáš někoho a nebudeš vědět, jestli je to on. Napíše ti a nebudeš vědět, jestli odpovědět hned. Dva dny se neozve a ty si budeš lámat hlavu. Kamarádka ti řekne to, co chceš slyšet.',
              'Proto jsem ji vytvořila: <b>můj způsob výkladu karet v tvém telefonu, kdykoli</b>. S laskavostí, ale bez toho, aby ti říkala jen to, co chceš slyšet.'),
  si='Ano, chci tě mít v telefonu',
  incluye=incluye(('Asistentka navždy', 'Můj text vložíš jen jednou do bezplatného ChatGPT nebo Gemini. Žádné předplatné.'),
                  ('40 otázek od Marty', 'Ty, které fungují nejlíp, když se karet ptáš na lásku.'),
                  ('Můj výklad setkání', 'Ten, který používám u svého stolu, abych viděla, kdy se dva lidé potkají.')),
  remate='Půlhodinová konzultace může stát víc než tohle.',
  cita='Dobrá otázka ti ušetří týdny.<br>Když hádáš sama, unavuje to srdce.',
  mark='jistota, co dělat, když váháš',
  pd='Přidáme ji k tvému portrétu do stejného e-mailu, bez nového zadávání karty. Budeš ji mít v kapse celý rok.',
  no='Ne, děkuju, poradím si sama'),
 3: dict(
  carga='Ukládám tvou objednávku…',
  relato=P('Jeho tvář už máš.', 'Ale dvojplamen se skoro nikdy neobjeví tak, jak si představuješ.', 'Spousta žen <em>ho potká a ani si toho nevšimne</em>.'),
  bajada='Díky tomu ho poznáš, až se objeví.',
  icono='💞', ficha_small='Až se objeví', producto='7 znamení tvého dvojplamene',
  linea=linea(('Dnes', 'Máš jeho tvář'), ('Setkání', 'Objeví se znamení'), ('1. týden', 'Víš, že je to on')),
  campos=campos(('Znamení očí', 'co se stane %s, když %s' % (O('v jeho pohledu'), O('na tebe poprvé promluví'))),
                ('Číslo, které se opakuje', 'začneš vídat %s %s' % (O('11:11'), O('úplně všude'))),
                ('To nejsilnější', 'co ucítíš %s' % O('v hrudi, než vysloví tvoje jméno'))),
  frases=['7 znamení už je sepsaných…', 'I s testem, jestli je to opravdu on…', 'Zbývá je jen přidat.'],
  argumento=P('Někdy přijde tichý, trochu chladný, a vypadá jako kterýkoli jiný muž. Když nebudeš vědět, kam se dívat, budeš se k němu chovat jako ke všem ostatním a on odejde.',
              'Ale je sedm znamení, která se opakují pokaždé. <b>Kdo je zná, pozná ho. Kdo je nezná, mine ho na ulici</b>.'),
  si='Ano, chci ho poznat',
  incluye=incluye(('7 znamení', 'Mezi nimi znamení očí, číslo, sen před setkáním a to, co ucítíš v hrudi.'),
                  ('První týdny', 'Co dělat a čemu se vyhnout, abys ho neodehnala.'),
                  ('Test', 'Abys věděla, jestli je to on, nebo někdo jiný.')),
  remate='Dostaneš to v PDF e-mailem spolu se svým portrétem.',
  cita='Jeho tvář ti řekne, kdo to je.<br>Znamení ti řeknou, že je to teď.',
  mark='možnost poznat ho včas',
  pd='Přidáme je k tvému portrétu do stejného e-mailu, bez nového zadávání karty.',
  no='Ne, děkuju, půjdu dál bez znamení'),
 4: dict(
  carga='Ukládám tvou objednávku…',
  relato=P('Podívej se na svou mámu a na svou babičku.', 'Zeptej se sama sebe, jestli v lásce neprožily totéž co ty.', 'Není to podobné: <em>je to tentýž příběh</em>.'),
  bajada='Právě díky tomu tenhle příběh skončí u tebe.',
  icono='✂️', ficha_small='Co ti koluje v krvi', producto='Přetnutí rodové linie',
  linea=linea(('Za tebou', 'Co se nikdy neuzavřelo'), ('Dnes', 'Jak se to projevuje v lásce'), ('Přetnutí', 'Skončí to u tebe')),
  campos=campos(('Co ti přišlo', 'z %s: %s' % (O('máminy strany'), O('muž, který odchází'))),
                ('Kde se to přetne', 'v %s, %s' % (O('přesném bodě'), O('rituálem doma')))),
  frases=['Mapa tvé rodové linie na tebe čeká…', 'I s přesným bodem přetnutí…', 'Zbývá ji jen přidat.'],
  argumento=P('Muž, který odešel. Ten, který si ji nikdy nevybral. Zůstat sama, vychovat děti, všechno unést. V lásce se to, co se neuzavře, předává krví, z matky na dceru. Tak se to dostalo až k tobě.',
              'Tvůj portrét ti ukáže muže. <b>Ale to, co už máš v krvi, půjde dál svou cestou</b>, pokud to nikdo nepřetne.'),
  si='Ano, chci, aby to skončilo u mě',
  incluye=incluye(('Co ti přišlo', 'Jak nakreslit milostnou mapu žen ve tvé rodině.'),
                  ('Jak se to projevuje dnes', 'Znamení ve tvém milostném životě, teď.'),
                  ('Přesný bod přetnutí', 'Kde se příběh opakuje, abys ho právě tam uzavřela.'),
                  ('Rituál pro domácí provedení', 'Abys ho uzavřela vlastníma rukama, krok za krokem.')),
  remate='Dostaneš to v PDF e-mailem spolu se svým portrétem.',
  cita='Udělej to pro sebe.<br>Ale hlavně pro ty, které přijdou po tobě.',
  mark='konec tohoto příběhu',
  pd='Tentokrát je to opravdu poslední stránka, slibuju. Přidáme to k tvému portrétu do stejného e-mailu, bez nového zadávání karty.',
  no='Ne, děkuju, chci jít ke svému portrétu'),
}

DS_RA_CS = {
 1: ('Počkej. Nenech o tom rozhodnout peníze.', 'Očista 30. prosince, půlnoční rituál, tvůj dopis vesmíru a novoluní roku 2027. Roztoč kolo jen jednou a vezmi si to se slevou.', 'Ne, děkuju, půjdu dál bez rituálu'),
 2: ('Ještě jedna šance, drahoušku.', 'Můj způsob výkladu karet v tvém telefonu, kdykoli, se 40 otázkami od Marty a výkladem setkání. Roztoč kolo jen jednou.', 'Ne, děkuju, půjdu dál bez asistentky'),
 3: ('Než půjdeš dál: ještě jedno zatočení.', 'Sedm znamení, která se objeví, když se tvůj dvojplamen blíží, a test, abys věděla, jestli je to on. Roztoč kolo jen jednou.', 'Ne, děkuju, půjdu dál bez znamení'),
 4: ('Poslední zatočení, slibuju.', 'Přetnutí rodové linie: co ti přišlo od žen ve tvé rodině, jak se to dnes projevuje v lásce a rituál, aby to skončilo u tebe. Roztoč kolo jen jednou.', 'Ne, děkuju, chci jít ke svému portrétu'),
}

# Descripción para la IA de Impul (UP4: el PDF lo escribe la IA como en FR/IT/PL/PT)
UP4_DESC = ('Praktický a laskavý průvodce, který napsala Marta, kartářka, pro ženy, které v lásce opakují tentýž příběh jako jejich matka a babička. '
            'Má čtyři části: 1) Co ti přišlo: jak nakreslit milostnou mapu žen ve tvé rodině (matka, babičky, tety) a poznat vzorec, který se opakuje. '
            '2) Jak se to dnes projevuje ve tvém milostném životě: konkrétní znamení s dotazníkem. 3) Přesný bod přetnutí: jak najít místo, kde se příběh opakuje, a větu, která ho uzavře. '
            '4) Rituál přetnutí pro domácí provedení, krok za krokem, se svíčkou, červenou nití a dopisem, a co dělat následujících 21 dní. '
            'Čeština, tykání, ženský rod, jemný a symbolický tón, bez slibů zaručených výsledků a bez lékařských rad.')
