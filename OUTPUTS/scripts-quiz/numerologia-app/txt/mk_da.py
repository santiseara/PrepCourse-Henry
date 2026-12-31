# traducción danesa de es.json -> da.json ; uso: python3 txt/mk_da.py
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
lib=open('../../numerologia-fr-da/tienda/libros.py').read();lib=lib[lib.index("\nelse:\n    MES='Januar"):]
ns={};exec(re.search(r"ACC=\{.*?\n9:.*?\)\}",lib,re.S)[0],ns);ACC=ns['ACC']   # textos ya aprobados, tal cual
def kv(t): return dict(l.split(': ',1) for l in t.strip().split('\n'))
ui=dict(marca='Indisk Numerologi',prod='Det Gamle Indiske Numerologiritual',guia='med Anaya Sharma',dir='ltr',
 meses='januar februar marts april maj juni juli august september oktober november december'.split(),dsem='MTOTFLS',lun1=1,fecha='{d}. {m}',veces=['ingen gange','én gang','{n} gange'])
ui.update(kv('''
b_k: Dit personlige ritual
b_h: Hej. Jeg er Anaya.
b_p: For at gøre din læsning klar skal jeg bruge det samme som i testen: dit fulde navn og din fødselsdato.
b_nom: Dit fulde navn
b_nomh: Ligesom i testen, med alle dine efternavne.
b_ph: Fornavn og efternavn
b_lla: Hvad bliver du kaldt?
b_llah: Det navn, folk bruger til daglig, eller dit kælenavn. Hvis du ikke skriver noget, bruger jeg dit første fornavn.
b_fec: Din fødselsdato
dia: Dag
mes: Måned
ano: År
b_go: Gør min læsning klar
e_nom: Skriv dit fornavn og mindst ét efternavn.
e_fec: Vælg hele din fødselsdato.
e_fec2: Den dato findes ikke. Tjek dagen.
e_alf: Skriv dit navn med danske bogstaver, ligesom i testen.
b_priv: Dine oplysninger bliver på denne telefon. De bliver ikke sendt til nogen.
c_h: Jeg gør din læsning klar…
c1: Jeg læser din dato
c2: Jeg lægger bogstaverne i dit navn sammen
c3: Jeg finder dine tre knuder
c4: Jeg beregner dit mestertal
n_in: Hjem
n_le: Læsning
n_ri: Ritual
n_fe: Datoer
n_ma: Mere
volver: Tilbage
cerrar: Luk
letra: Større tekst
hola: Hej, {n}
i_k: Dit mestertal
i_b: Læs om mit tal
i_tres: De tre tal, der blokerer dig
i_tresp: Tryk på hvert tal, og se, hvor meget det fylder i dit navn.
i_sig: Dit næste skridt
i_hoy: Din dag i dag
i_hoyf: I dag er en stærk dag for dig
i_preg: Til eftertanke i dag:
i_prox: Din næste stærke dag: {f}
i_reg: Dine gaver
g1: Tjek af dit navn
g1s: Dit navn, dit kælenavn og din underskrift
g2: Pengenes Hemmelige Datoer 2027
g2s: Dine dage, måned for måned
g3: Dine beregningsark
g3s: Dine udregninger, færdige og klar til print
s_lec: Læs hele din læsning
s_lecs: Ti minutter. Begynd med dit skæbnetal.
s_n: {t}: {s}
s_ns: I aften, ti minutter før du skal sove.
s_esp: Kom tilbage i aften
s_esps: Den næste nat i ritualet er i dag, før du skal sove.
s_cua: Den fjerde morgen
s_cuas: Hvad du gør med papiret.
s_d: Dag {n} af 7: {t}
s_ds: En sætning og en lille handling.
s_fin: Du har gennemført dit ritual
s_fins: Læs dine noter igen, og vælg din næste stærke dag.
l_h: Din læsning
l_sub: Beregnet ud fra dit navn og din fødselsdato.
l_leido: {a} af {b} dele læst
l_pdf: Gem min læsning som PDF
l_leer: Markér som læst
l_ok: Læst
sig: Næste
t_des: Dit skæbnetal
t_dess: Det, din dato fortæller om dig
t_dia: Dagen og planeten
t_dias: Det, der stod på himlen, da du blev født
t_nom: Dit navnetal
t_noms: Sådan læser verden dig
t_rel: Din dato og dit navn
t_rels: Det, du har brug for, og det, dine bogstaver viser
t_blo: Dine tre knuder
t_blos: Hvilken der tynger mest, og hvor den virker
t_fal: De tal, der mangler
t_fals: Det, dit navn ikke har med, og som kan øves
t_mae: Dit mestertal
t_maes: Nøglen til de tre knuder
t_ano: Dit personlige år
t_anos: Hvad dette år beder dig om
cuenta: Udregningen
r_dia: Dag
r_mes: Måned
r_ano: År
r_tot: I alt
ult: sidste ciffer: {n}
planeta: Planet: {p}
h_fue: Dine styrker
h_som: Det, der bremser dig
h_din: Dig og penge
h_amo: Kærlighed og familie
h_tra: Dit arbejde
h_des: Din hvile
h_con: Dit første skridt
h_fra: Din sætning
d_num: Dit fødselsdagstal er {n}
d_num2: Det kommer alene fra dagen: {d}.
d_sem: Du er født på en {d}
nm_full: Dit fulde navn har summen {s} og giver {n}
nm_lla: Når nogen kalder dig ”{x}”, klinger tallet {n}
nm_ini: Døren til dit navn
nm_init: Dit første bogstav er {l}, som har værdien {n}. Før du overhovedet siger noget, handler dit navn allerede om at {c}.
bl_h: Det tal, der tynger dig mest lige nu, er {n}
bl_p: Jeg måler det ud fra bogstaverne i dit navn, dit skæbnetal og din fødselsdag.
bl_1: Tynger mest
bl_2: Tynger en del
bl_3: Tynger mindst
bl_des: Det er samtidig dit skæbnetal, så det kan mærkes i de store beslutninger.
bl_dia: Det er samtidig dit fødselsdagstal, så det viser sig i den måde, du reagerer på.
bl_vida: Sådan viser det sig i hverdagen
bl_preg: Spørgsmål til dig
bl_ejer: En kort øvelse
bl_nota: Dine svar
fa_no: Dit navn har alle ni tal. Du mangler ingen af dem. Din opgave er at bruge dem i balance.
fa_si: Disse tal findes ikke i dit navn: {l}. Det er ikke en fejl. Det er det, man lærer ved at øve sig.
fa_mas: Tallet {n} går igen flest gange: at {c}. Det er den styrke, du har tættest på, og den, du let overdriver.
fa_tab: Dine bogstaver, talt op
ma_calc: Sådan finder du mestertallet
ma_l1: Summen af dit navn × 2
ma_l2: Fødselsdag × 3
ma_l3: Fødselsår
ma_abre: Det åbner
ma_hoja: Sådan skriver du det på papiret
ma_pedir: Det kan du bruge det til
ma_dia: I din hverdag
ma_rit: Gå til ritualet over 3 nætter
an_h: I {y} er du i et {n}-år
r_h: Ritualet over 3 nætter
r_sub: Ti minutter hver aften. Tre nætter i træk.
r_vid: Anaya forklarer det for dig
r_nec: Det skal du bruge
r_hoja: Sådan ser dit papir ud
r_hojap: Kun tallet, stort og midt på papiret.
r_man: Mantraet
r_mant: Om Gam Ganapataye Namaha
r_manp: Om · Gam · Gana-pa-ta-ye · Na-ma-ha
r_manq: Det er sanskrit. Det er en hilsen til Ganesha, som i Indien er den, der åbner vejen. Det betyder omtrent: ”Jeg bøjer mig for den, der fjerner forhindringerne”.
r_manc: Hør mantraet
r_manl: Ånd ud på hvert ”Om”. Sig det langsomt, uden at synge.
r_res: Træk vejret med Anaya
r_ins: Træk vejret ind
r_exh: Pust ud
r_listo: Godt. Nu skal du skrive.
r_cta: Jeg er færdig for i aften
r_ctad: Jeg er færdig med denne dag
r_ctam: Det har jeg gjort
r_hecha: Gennemført den {f}
r_des: Fortryd
r_nota: Skriv her
r_temprano: Det er ikke længe siden, du gennemførte den forrige nat. Det bedste er én nat ad gangen, så kom tilbage i morgen, før du skal sove. Har du allerede sovet, så fortsæt bare.
r_igual: Fortsæt alligevel
r_7: De 7 dage bagefter
r_7p: En sætning og en handling om dagen. Fem minutter.
r_fr: Sætningen
r_ac: Handlingen
r_nd: Hvad lagde jeg mærke til i dag?
r_ics: Føj de 3 nætter til min kalender
r_icsn: Fra i aften klokken 22.00.
r_rep: Begynd ritualet forfra
r_repq: Markeringerne i ritualet bliver slettet. Dine noter bliver. Skal vi fortsætte?
si: Ja
no: Nej
f_h: Dine datoer i {y}
f_sub: Beregnet ud fra dit skæbnetal, {n}, og din fødselsdato.
f_cu: Dine stærke dage har samme tal som dit skæbnetal. Derudover markerer jeg hver måned en dato til hver af de vigtige ting.
f_mes: Denne måned
f_vis: Aftenen før
f_dia: Selve dagen
f_ojo: Hvis nogen presser dig til at skrive under med det samme, så stop op. Også på en stærk dag læser man, før man skriver under.
f_ics: Føj mine datoer til kalenderen
f_icsm: Tilføj kun denne måned
f_nota: Det vil jeg gerne gøre i denne måned
f_ant: Forrige måned
f_sigm: Næste måned
f_acc: Det kan du gøre på din stærke dag
no_h: Tjek af dit navn
no_sub: Skriv alle de måder, dit navn bliver brugt på, og se, hvilket tal der klinger.
no_tab: Dine navne
no_ph: Skriv det her
no_vac: Ikke udfyldt
no_rec: Min anbefaling
no_r1: Din stærkeste form er ”{x}”. Brug den, når du skriver under, præsenterer dig og beder om noget.
no_r2: Ingen af dine former passer helt sammen med dit skæbnetal, og sådan er det for de fleste. Du behøver ikke skifte navn. Prøv disse varianter, når du skriver under:
no_r3: Du behøver ikke ændre noget officielt. Det er nok at se på, hvordan du skriver under, og hvordan du præsenterer dig.
no_var: Varianter af dit navn, der støtter dit skæbnetal
no_fir: Tjek din underskrift
no_firp: Skriv din underskrift på et stykke papir, og se på den, mens du svarer.
no_ok: {n} ting at rette
no_bien: Din underskrift er rigtig god. Skriv den altid på samme måde.
no_7: 7 dage, der styrker dit navn
hj_h: Dine beregningsark
hj_sub: Alle dine udregninger, bogstav for bogstav. Du kan printe dem eller skrive dem af i hånden.
hj_imp: Print mine ark
hj_blk: Ark til de 3 nætter
hj_let: Bogstav
hj_val: Værdi
hj_tab: Bogstavtabellen
hj_7: Opfølgning i 7 dage
hj_not: Det lagde jeg mærke til
hj_acc: Én lille handling
m_h: Mere
m_dat: Mine oplysninger
m_dats: Navn og dato
m_ay: Hjælp og spørgsmål
m_ays: Hvis du er i tvivl om ritualet eller appen
m_not: Mine noter
m_nots: Alt det, du har skrevet
m_tie: Næste skridt
m_ties: De fire tilføjelser
m_pdf: Min læsning som PDF
m_pdfs: Til at gemme eller printe
m_let: Tekststørrelse
m_nov: Du har ikke skrevet noget endnu. Dine noter fra ritualet dukker op her.
buscar: Søg efter et spørgsmål
nada: Jeg fandt ikke det spørgsmål. Svar på mailen fra dit køb, så hjælper vi dig.
dat_g: Gem ændringer
dat_a: Hvis du ændrer navnet eller datoen, bliver alle dine tal beregnet på ny. Dine noter bliver.
legal: Indhold til personlig udvikling og underholdning. Det erstatter ikke lægelig, juridisk eller økonomisk rådgivning.
u_k: Når de 3 nætter er gået
u_h: Gør dit ritual komplet
u_p: De bliver føjet til dit køb og sendt til dig på mail.
u_mas: Se mere
u_c: Føj til mit ritual
u_uno: Engangsbetaling. Du får det på mail i løbet af få minutter.
u_gar: Med 30 dages garanti.
u_ya: Det har jeg allerede
u_tengo: Du har det allerede. Det ligger i mailen fra dit køb.
u_desh: Jeg har det ikke endnu
u_no: Ikke nu
u_lib: Dine tilføjelser
uc_nom: Hvad med tallene i din familie?
uc_blo: Går denne knude igen i din familie?
uc_rit: Og hvad så i morgen tidlig?
uc_7: Er du begyndt at se tal, der gentager sig?
tst_g: Gemt
tst_c: Datoerne er klar til din kalender
tst_p: Hvis udskriften ikke åbner, så åbn appen i Safari eller Chrome.
tst_s: Denne browser gemmer ikke det, du når. Åbn appen i Safari eller Chrome, og brug ikke privat browsing.
'''))
ui.update(r_necl=['Et hvidt stykke papir, helst uden linjer','En kuglepen, du godt kan lide','Ti minutter uden afbrydelser','Dit mestertal: {m}'],
r_dob=['Første fold: 8','Anden fold: 5','Tredje fold: 1'],
f_tip=[['Stærk dag','Til det, du allerede har besluttet dig for.'],['Penge','Få dine penge hjem, forhandle, få styr på regnskabet.'],['Begyndelse','Begynde på noget nyt.'],['Gennembrud','Bede om noget, præsentere dig, overbevise.'],['Forsoning','Tale med en, der betyder noget for dig.']],
f_visl=['Skriv én handling til i morgen. Kun én.','Find de papirer og beløb frem, du får brug for.','Skriv det spørgsmål ned, du gerne vil have svar på.'],
f_dial=['Én dyb indånding, før du begynder.','Tjek beløbet, datoen og vilkårene igen.','Gør det, og skriv to linjer om, hvordan det gik.'],
no_l=['I dit pas','Det, du bliver kaldt','Det, du skriver under med','Dit pigenavn','En anden form (sociale medier, arbejde)'],
no_rel=['Det klinger ligesom dit skæbnetal. Det er den form, der støtter dig mest.','Det er i samme familie som dit skæbnetal. Det følger dig godt på vej.','Det er i en anden familie end dit skæbnetal. Det kan sagtens bruges, men det kræver mere af dig.'])
K='ti pl cu lead fue som din amo tra des con fra nom lla dia fal anio'.split()
def N(n,*v):
    assert len(v)==len(K),(n,len(v));d=dict(zip(K,v))
    for k in('fue','som'): d[k]=d[k].split(' | ')
    d['acc']=list(ACC[n]);return d
num={}
num['1']=N(1,'Den, der går forrest','Solen','begynde',
'Du er kommet til verden for at sætte ting i gang. Hvor andre venter på at få lov, har du allerede taget det første skridt. 1 er Solens tal: Det lyser op, beslutter og går foran. Derfor er det så svært for dig at bede om hjælp, og derfor kommer folk til dig, når noget skal løses.',
'Du beslutter dig hurtigt, når noget betyder noget for dig | Du behøver ikke bifald for at gå i gang | Når du falder, rejser du dig selv igen',
'Du bærer hellere det hele end at bede om en hånd | Du bliver irriteret, når noget går langsomt | Du begynder på tre ting og gør én færdig',
'Pengene kommer til dig, når du viser, hvad du kan. De forsvinder, når du betaler for at undgå en diskussion, eller når du begynder på noget nyt uden at afslutte det gamle. Din regel: ét projekt ad gangen, og en pris, der bliver sagt højt.',
'Du viser kærlighed gennem det, du gør. Den anden har nogle gange brug for ord. Sig, hvad du føler, før du løser det, der mangler. I familien er du i forvejen den, der holder sammen på det hele. Lad også nogen holde om dig.',
'Du arbejder bedst, når du har ansvaret for noget, der er dit eget, også selv om det er småt. En chef, der hænger over dig, slukker din glød. Find den del af arbejdet, hvor ingen dikterer hvert skridt.',
'Din hvile begynder, når du slipper kontrollen. Ti minutter om dagen, hvor du ikke bestemmer noget, ikke engang hvad I skal have til aftensmad.',
'Bed om hjælp til én ting i denne uge. Kun én. Og lad være med at rette på, hvordan den bliver gjort.',
'Jeg tager det første skridt og lader andre følge med.',
'Dit fulde navn klinger af begyndelse. Folk oplever dig som stærk, også de dage, hvor du ikke er det.',
'Når nogen kalder på dig, åbner dit navn døre. Det lyder bestemt og direkte. Det er godt, når du skal bede om noget, præsentere dig eller sætte en grænse.',
'Den dag, du blev født, gav dig din egen drivkraft. Du reagerer først og tænker bagefter. Tæl til ti, før du svarer på en besked, der irriterer dig.',
'Dit navn mangler tallet 1. Det er svært for dig at sige ”jeg vil gerne” uden at forklare hvorfor. Øvelse: Sig én gang om dagen, hvad du gerne vil, i én kort sætning og uden begrundelse.',
'Et år til at begynde. Det, du planter i 2027, præger de næste ni år. Vælg én eneste ting, og begynd på den før marts.')
num['2']=N(2,'Den, der samler','Månen','samle',
'Du mærker stemningen i et rum, før nogen siger noget. 2 er Månens tal: Det fornemmer, følger og samler det, der er skilt ad. Din følsomhed er ikke en svaghed. Det er din måde at vide ting på.',
'Du lytter rigtigt | Du kan få et skænderi til at falde til ro | Du husker, hvad der betyder noget for andre',
'Du tier for at undgå problemer | En hård tone kan såre dig | Du beslutter dig efter, hvad andre forventer',
'Pengene kommer til dig gennem andre mennesker: en anbefaling, en aftale, en, der kommer i tanke om dig. De forsvinder i lån, du ikke tør bede om at få tilbage. Din regel: Spørg dig selv, om du kunne forære pengene væk, før du låner dem ud.',
'Du giver meget og håber, at den anden lægger mærke til det. Nogle gange sker det ikke, og det er ikke ond vilje. Bed om det med ord. Du trives i forhold, hvor begge giver lige meget.',
'Du arbejder bedst sammen med en anden. Du har brug for et sted, hvor man taler ordentligt til hinanden. I et anspændt miljø når du kun det halve.',
'Din krop siger til, før dit hoved gør. Hvis du pludselig lukker af, så tag ikke diskussionen den dag. Sov på det, og tal om det i morgen.',
'Tænk på én ting, du har tiet om i denne måned. Sig den i denne uge, i et roligt tonefald og med to sætninger.',
'Jeg lytter til andre uden at holde op med at lytte til mig selv.',
'Dit fulde navn klinger blidt og skaber tillid. Folk fortæller dig ting, de ikke fortæller andre.',
'Når nogen kalder på dig, bringer dit navn folk tættere på. Det er godt til at forsone og blive enige. Når du skal sætte grænser, må du tale mere bestemt, end det falder dig naturligt.',
'Den dag, du blev født, gav dig en fin intuition. Dit første indtryk rammer ofte rigtigt. Skriv det ned, før nogen overtaler dig til noget andet.',
'Dit navn mangler tallet 2. Det er svært for dig at bede om selskab og at vente på andres tempo. Øvelse: Lad den anden tale færdig, og tæl til tre, før du svarer.',
'Et år til relationer og tålmodighed. Det, du har sået, vokser i stilhed. Det er et godt år til aftaler, til at komme tættere på nogen og til ikke at skynde sig.')
num['3']=N(3,'Den, der taler og spreder glæde','Jupiter','tale',
'Hvor du er, bliver samtalen en anden. 3 er tallet for Jupiter, læremesteren: Det lærer fra sig, fortæller og smitter med lyst. Du har en gave med ord, og når du holder den for dig selv, bliver den til tristhed.',
'Du kan forklare svære ting enkelt | Du kan få hvem som helst til at smile | Du har masser af idéer',
'Du laver sjov, når noget gør ondt | Du spreder dig over for meget | Du lover mere, end du kan holde',
'Pengene kommer til dig, når du taler: når du tilbyder, spørger og viser frem. De forsvinder i små fornøjelser, der trøster efter en dårlig dag. Din regel: Skriv hver udgift på under 100 kroner ned. Det er dem, du ikke lægger mærke til.',
'Du vinder hjerter med ord. Det er også med ord, du sårer, når du er træt. Et oprigtigt spørgsmål er mere værd end et godt råd.',
'Du har brug for kontakt med mennesker. At hjælpe kunder, undervise, sælge, organisere. Lukket inde med papirer mister du gnisten.',
'Du hviler, når du skaber noget med hænderne eller synger, mens du laver mad. Skærmen giver dig ikke hvile, den distraherer dig.',
'Vælg én af de idéer, der kører rundt i hovedet på dig, og fortæl den i dag til en, der kan hjælpe dig.',
'Jeg siger, hvad jeg føler, og holder, hvad jeg siger.',
'Dit fulde navn klinger glad. Folk husker dig, også dem, der kun har mødt dig én gang.',
'Når nogen kalder på dig, inviterer dit navn til en snak. Brug hele navnet, når du gerne vil tages alvorligt.',
'Den dag, du blev født, gjorde det let for dig at udtrykke dig. Når du skriver, falder tankerne på plads: én side om ugen, uden at læse den igennem.',
'Dit navn mangler tallet 3. Du holder dine tanker for dig selv, indtil det hele eksploderer. Øvelse: Fortæl hver dag nogen om én god ting fra din dag.',
'Et år til at vise dig frem. Tal, tilbyd, genoptag gamle kontakter. Det, der bliver sagt i år, finder nogen, der vil lytte.')
num['4']=N(4,'Den, der bygger','Rahu','skabe orden',
'Du får tingene til at fungere. 4 er tallet for Rahu, der leder efter det, der mangler. Derfor ser du straks, hvad der sidder forkert. Du bygger langsomt, og det, du bygger, holder. Ingen ser alt det, du holder oppe, før den dag, du ikke er der.',
'Du gør det, du siger | Du finder en løsning med få midler | Du bliver ved, når andre giver op',
'Du har svært ved at ændre planer | Du arbejder, også når ingen beder dig om det | Du ser først, hvad der kan gå galt',
'Pengene kommer lidt efter lidt og bliver hos dig, når der er orden. De forsvinder til hastereparationer, der kunne være forudset. Din regel: en kuvert eller en særskilt konto kun til det uforudsete.',
'Du viser kærlighed ved at gøre noget: Du laver mad, reparerer, kører for andre. Fortæl, at det er kærlighed, for det kan ikke alle se. Og sæt tid af uden opgaver, hvor I bare er sammen.',
'Du er den, virksomhederne ikke vil miste, og som de glemmer at give lønforhøjelse. Saml dokumentation for det, du laver, og bed om et møde.',
'Du har brug for faste tider. At gå i seng på samme tid hver aften gør dig mere godt end en hel weekends hvile.',
'Smid i dag én ødelagt ting ud, som du har gemt ”for en sikkerheds skyld”.',
'Jeg bygger i ro og mag. Ikke alt afhænger af mig.',
'Dit fulde navn klinger solidt. Folk betror dig nøgler, penge og hemmeligheder.',
'Når nogen kalder på dig, lyder dit navn seriøst og pålideligt. Vil du virke mere nærværende, så brug dit kælenavn sammen med dem, du er tryg ved.',
'Den dag, du blev født, gav dig udholdenhed. Men husk, at det ikke altid er svaret at holde ud. Spørg dig selv, om det stadig er nødvendigt.',
'Dit navn mangler tallet 4. Papirer og datoer smutter for dig. Øvelse: ti faste minutter om ugen til regninger og papirer, altid på samme dag.',
'Et år til at lægge fundamentet. Arbejde, orden og papirer, der er ajour. Det er ikke et prangende år, men det bærer det, der kommer bagefter.')
num['5']=N(5,'Den, der er i bevægelse','Merkur','skabe forandring',
'Det, der aldrig ændrer sig, keder dig. 5 er Merkurs tal: budbringeren, der rejser, sammenligner og lærer hurtigt. Du har levet flere liv i ét. Din frihed er ikke til forhandling, og når nogen spærrer dig inde, leder noget i dig efter døren.',
'Du kan falde til hvor som helst | Du lærer på få dage det, andre bruger måneder på | Du finder udvejen, når alt er lukket',
'Du efterlader ting halvfærdige | Du har svært ved rutiner | Du beslutter dig på en indskydelse og forklarer det bagefter',
'Pengene kommer ind flere steder fra og forsvinder endnu flere steder hen. 5 er bevægelse, og uden en retning flyder det hele ud. Din regel: Vent en nat med ethvert køb, der ikke stod på listen.',
'Du har brug for luft i kærligheden. Sig det med netop de ord, før den anden opfatter det som afstand. Og kom selv med forslag til nye ting, I kan lave.',
'Søg variation: forskellige mennesker, forskellige opgaver. Et arbejde, der er ens hver dag, trætter dig, også selv om det er let.',
'Dit hoved står aldrig stille. En gåtur på et kvarter uden telefon giver dig mere ro end at prøve på ikke at tænke.',
'Vælg én ting, du har efterladt halvfærdig. Gør den færdig, eller sig farvel til den, men tag beslutningen i denne uge.',
'Jeg ændrer det, jeg vil ændre, og værner om det, jeg vil beholde.',
'Dit fulde navn klinger livligt. Folk forestiller sig, at du har travlt og har set verden, også når du holder dig i ro.',
'Når nogen kalder på dig, lyder dit navn let og nysgerrigt. Det er godt, når du skal møde nye mennesker og sælge en idé.',
'Den dag, du blev født, gav dig nysgerrighed. Brug den med retning: ét emne om måneden, og helt til bunds.',
'Dit navn mangler tallet 5. Forandring skræmmer dig mere, end du vil indrømme. Øvelse: Gør en gang om ugen noget velkendt på en ny måde.',
'Et år med forandringer. Der kan ske noget med boligen, arbejdet eller menneskene omkring dig. Sørg for luft i kalenderen og også i økonomien.')
num['6']=N(6,'Den, der drager omsorg','Venus','drage omsorg',
'Dit hjem er et tilflugtssted for andre. 6 er tallet for Venus: skønhed, hjem og hengivenhed. Få kan drage omsorg, som du kan. Men det spørgsmål, der førte dig hertil, er et andet: Hvem tager sig af dig?',
'Du får alle til at føle sig hjemme | Du har god smag, også med små midler | Du svigter ikke dine nærmeste',
'Du blander dig uden at være spurgt, i den bedste mening | Du glemmer dig selv | Du holder regnskab med, hvad du har givet',
'Pengene kommer til hjemmet og går til de andre. 6 giver, før det tæller efter. Din regel: Læg først dit eget til side, også selv om det er lidt, og del så ud bagefter.',
'Du elsker ved at drage omsorg, og nogle gange bliver omsorg til kontrol. Spørg: ”Vil du have hjælp, eller skal jeg bare lytte?” Den sætning kan ændre meget i en familie.',
'Du stråler dér, hvor der er mennesker at tage sig af eller ting at gøre smukkere. Pas på ikke altid at være den, der bliver længst.',
'Du hviler, når der er stille i huset. Sæt en halv time af, der kun er din, og sig, at du ikke er til rådighed.',
'Gør noget dejligt for dig selv i denne uge, uden at det gavner nogen andre.',
'Jeg giver mig selv den samme kærlighed, som jeg giver andre.',
'Dit fulde navn klinger varmt. Folk søger hen til dig, når de har brug for trøst.',
'Når nogen kalder på dig, klinger dit navn af familie. Det er godt til at samle alle og til at sige undskyld.',
'Den dag, du blev født, gav dig ansvarsfølelse. Du lærte tidligt at tage dig af tingene. Ikke alt det, du bærer på, er dit.',
'Dit navn mangler tallet 6. Det er svært for dig at tage imod omsorg uden straks at give igen. Øvelse: Når nogen tilbyder dig noget, så sig ”tak” og ikke mere.',
'Et år til hjem og hengivenhed. Beslutninger i familien, forbedringer i hjemmet, forpligtelser. Skriv dine grænser ned, også selv om det kun er på en seddel til dig selv.')
num['7']=N(7,'Den, der ser bagom','Ketu','forstå',
'Du nøjes ikke med det første svar. 7 er tallet for Ketu, det usynliges tal: Det leder efter det, der ligger bagved. Allerede som barn vidste du ting uden at vide hvordan. Du har brug for stilhed, ligesom andre har brug for selskab.',
'Du ser den detalje, som ingen andre så | Du tænker, før du taler | Du hopper ikke på hvad som helst',
'Du trækker dig, når du har allermest brug for nogen | Du har svært ved at stole på det gode | Du ligger om natten og vender det samme igen og igen',
'Penge er ikke dit yndlingsemne, og derfor kommer der let rod i dem. 7 stoler på, at det nok går. Din regel: Se på det rigtige tal en gang om ugen uden at dømme det.',
'Du elsker dybt og viser kun lidt af det. Den anden må gætte og gætter forkert. Fortæl, hvordan du har det, mens det står på, ikke tre uger senere.',
'Du arbejder bedst, når du får lov at koncentrere dig. At undersøge, kontrollere, læse dig ind på noget, udføre et fint håndværk. Lange møder dræner dig.',
'Din hvile er at være alene uden dårlig samvittighed. Sig ”jeg har brug for lidt tid alene”, og kom så tilbage. Det sparer jer for halvdelen af skænderierne.',
'Fortæl en, du stoler på, noget, du har gået og tænkt på alene.',
'Jeg stoler på det, jeg ser, og også på det, jeg føler.',
'Dit fulde navn klinger gådefuldt. Folk har respekt for dig, og nogle gange tør de ikke komme nærmere.',
'Når nogen kalder på dig, beder dit navn om ro. Det er godt, når du vil have folk til at lytte. Smil, når du præsenterer dig, så virker det blidere.',
'Den dag, du blev født, gav dig dit eget blik på tingene. Skriv dine drømme og fornemmelser ned. Om en måned kan du se en rød tråd.',
'Dit navn mangler tallet 7. Det er svært for dig at være stille sammen med dig selv. Øvelse: fem minutter om dagen uden telefon, uden musik og uden noget, du skal nå.',
'Et år til pause og eftertanke. Læs, hvil dig, gå dine papirer igennem. Tving ikke det igennem, der ikke vil lykkes. Dette år viser, det næste høster.')
num['8']=N(8,'Den, der har kraften','Saturn','skabe resultater',
'Dit liv har ikke været let, og det ved du godt. 8 er tallet for Saturn, som først kræver en indsats og betaler bagefter. Det er også tallet for overflod. Begge dele er sandt: Det, andre får på én gang, bygger du op sten for sten, og det bliver stående.',
'Du kan holde til det, andre ikke kan | Du kan tage styringen, når det er nødvendigt | Du har næse for, hvad der har værdi',
'Du har svært ved at slappe af | Du måler dit værd på det, du har opnået | Du bærer på gammel gæld i hjertet',
'Penge er din store læremester. De viser sig, når du får folk til at respektere dig, og går i stå, når du tager imod mindre af frygt for at miste. Din regel: Før du siger ja til en pris, så sig ”jeg tænker over det og svarer i morgen”.',
'Du beskytter meget og viser kun lidt af det, der gør ondt. Den anden tror ikke, at du har brug for noget. Fortæl, at det har du. I familien bærer du på historier, der begyndte længe før dig.',
'Du kan lede. Måske gør du det allerede uden hverken titlen eller lønnen. Skriv ned, hvad du har ansvaret for. Det får du brug for, når du skal forhandle.',
'Du stopper først, når kroppen siger stop. Kom den i forkøbet: én eftermiddag om ugen uden noget nyttigt på programmet.',
'Lav en liste over tre gamle ting, du skylder, i penge eller i ord. Vælg den mindste, og få den afsluttet.',
'Jeg tager imod det, mit arbejde er værd.',
'Dit fulde navn klinger af autoritet. Folk taler til dig med respekt og nogle gange også med lidt frygt.',
'Når nogen kalder på dig, har dit navn vægt. Det er godt til at forhandle og til at stå fast på dit krav. Derhjemme må du gerne skrue lidt ned.',
'Den dag, du blev født, gjorde dig tidligt moden. Du blev hurtigt voksen. Giv plads til den leg, du aldrig fik.',
'Dit navn mangler tallet 8. Du bliver flov, når du skal tale om penge. Øvelse: Sig en gang om ugen et beløb højt: det, du tjener, det, du tager for dit arbejde, eller det, du gerne vil have.',
'Et år til høst og klare regnskaber. Nu kan man se resultatet af det, du har gjort. Forhandl, få styr på din gæld, og bed om at få det, andre skylder dig.')
num['9']=N(9,'Den, der afslutter','Mars','give slip',
'Du mærker andres smerte, som var den din egen. 9 er tallet for Mars: mod, hengivelse og afslutningen på en cyklus. Du har hjulpet mange, som ikke længere er i dit liv. Din opgave er svær og smuk: at lære at afslutte tingene godt.',
'Du giver uden at regne efter | Du forsvarer den, der ikke selv kan | Du forstår mennesker, der er meget forskellige',
'Du bliver, hvor det allerede er slut | Uretfærdighed får dig til at blusse op, og bagefter fortryder du | Du lover din tid væk til alle',
'Pengene kommer til dig og ryger direkte videre til en, der havde mere brug for dem. 9 giver slip, også på det, du selv havde brug for. Din regel: Hjælp med et fast beløb om måneden. Når det er brugt, er det brugt.',
'Du elsker stort og har svært ved at sætte et punktum. Der er en samtale eller en historie, som stadig står åben. Du behøver ikke altid vende tilbage. Nogle gange er det nok at skrive den ned og gemme den.',
'Du har brug for, at dit arbejde gavner nogen. Hvis det kun er for lønnens skyld, løber du tør. Find ud af, hvem det, du laver, hjælper.',
'Din hvile er at give slip. Skriv sidst på dagen det ned, du ikke fik løst, og lad det ligge på papiret til i morgen.',
'Vælg én ting, der allerede er slut, og giv den en synlig afslutning: Aflever den, læg den i arkivet, sig farvel.',
'Jeg takker for det, der var, og åbner hænderne.',
'Dit fulde navn klinger gavmildt. Folk beder dig om tjenester, før de siger goddag.',
'Når nogen kalder på dig, rører dit navn folk. Det er godt, når du beder om noget for andre. Øv dig i også at bede om noget for dig selv.',
'Den dag, du blev født, gav dig mod. Du bruger det for andres skyld. Brug det en gang om måneden for din egen.',
'Dit navn mangler tallet 9. Det er svært for dig at sige farvel og smide ting ud. Øvelse: Giv én ting væk om ugen i en måned.',
'Et år til afslutning. Gør færdig, giv slip, skab plads. Begynd ikke på noget stort før årets sidste tre måneder. Ryd først ud i huset.')
def B(t,s,zona,que,vacio,justo,cargado,vida,preg,ejer): return dict(t=t,s=s,zona=zona,que=que,vacio=vacio,justo=justo,cargado=cargado,vida=vida.split(' | '),preg=preg.split(' | '),ejer=ejer)
bl={'8':B('8-tallets knude','Karmisk blokering','det, du slæber på',
'8 handler om det, der kommer bagfra: gæld, skyld, løfter, familiehistorier. Når det er ude af balance, føles det som en byrde, og du ved ikke, hvor den kommer fra. Du arbejder, du kommer fremad, og noget sender dig tilbage til det samme punkt.',
'Der er ingen bogstaver med værdien 8 i dit navn. Det er en knude, der skyldes en mangel: Du har ikke lært at kræve det, der er dit. Du giver efter, du forærer dit arbejde væk, du siger ”det er ikke noget”. Byrden kan ikke ses, for du bærer den i stilhed.',
'8-tallet optræder {c} i dit navn. Det er en løs knude: Den er der, men den bestemmer ikke. Den strammer til i bestemte perioder, når en gammel gæld og en ny bekymring mødes.',
'8-tallet optræder {c} i dit navn, og det er mere end normalt. Det er en knude, der skyldes for meget: Du har taget for stort et ansvar på dig. Du løser alles problemer, og dine egne må vente.',
'Du betaler noget, som ikke var dit ansvar | Du har svært ved at bede om dine penge eller kræve din ret | Du gentager noget, dine forældre sagde om penge | Du hviler dig med dårlig samvittighed',
'Hvilken gæld, i penge eller i ord, bærer jeg stadig på? | Hvem har jeg lært det af, at holde ud på den måde? | Hvad ville der ske, hvis det ikke var mig, der løste det i denne uge?',
'Del et stykke papir i to. Skriv ”det her er mit” til venstre og ”det her er ikke mit” til højre. Skriv fem byrder fra dit liv ned, én efter én, på den side, hvor de hører til. Fold papiret på midten, og klip det over. Gem kun din egen halvdel.'),
'5':B('5-tallets knude','Problemer med penge','dine penge',
'5 er bevægelse. Når det er i balance, får det pengene til at cirkulere. Når det er ude af balance, kommer de ind ad én dør og ud ad en anden. Det er ikke, fordi der ikke kommer noget. Det bliver bare ikke hos dig.',
'Der er ingen bogstaver med værdien 5 i dit navn. Det er en knude, der skyldes en mangel: Penge gør dig bange eller keder dig, og du ser sjældent på dem. Når der sker noget uventet, har du ikke noget at stå imod med.',
'5-tallet optræder {c} i dit navn. Det er en løs knude: Du kan godt styre det, men en gang imellem vælter et impulskøb månedens budget.',
'5-tallet optræder {c} i dit navn, og det er mere end normalt. Det er en knude, der skyldes for meget: Alting bevæger sig for hurtigt. Penge kommer ind og går ud, og sidst på måneden ved du ikke, hvad de er gået til.',
'Udgifterne kommer på én gang | Du køber noget efter en dårlig dag | Du undgår at se på kontoen | Det, du har sparet op, går til at lukke et hul',
'Hvad mærker jeg, lige før jeg åbner netbanken? | Hvad brugte jeg de sidste ekstra penge på? | Hvilken udgift betaler jeg for ikke at mærke noget?',
'Skriv i syv dage hver udgift ned med det samme, og sæt ét ord ved siden af: behov, lyst eller plaster. Tæl plastrene på den syvende dag. Døm dem ikke. Vælg kun ét, du vil ændre.'),
'1':B('1-tallets knude','Manglende selvtillid','din selvtillid',
'1 er din stemme. Når det er i balance, siger det ”jeg kan” og ”jeg vil”. Når det er ude af balance, beder det om lov, venter på det perfekte øjeblik og gør sig lille, netop når en dør går op.',
'Der er ingen bogstaver med værdien 1 i dit navn. Det er en knude, der skyldes en mangel: Du kender andres behov udenad, og du har svært ved at sige, hvad du selv vil.',
'1-tallet optræder {c} i dit navn. Det er en løs knude: Du har selvtillid nok til at forsvare andre, men den forsvinder, når det handler om dig selv.',
'1-tallet optræder {c} i dit navn, og det er mere end normalt. Det er en knude, der skyldes for meget: Udadtil virker du sikker, og derfor opdager ingen, når du tvivler. Du klarer det alene.',
'Du øver dig på en besked og sender den ikke | Du siger ”det er lige meget”, når det ikke er det | Du venter på at blive klar | Du sammenligner dig med andre og taber',
'Hvad ville jeg gøre, hvis ingen havde en mening om det? | Hvem lærte mig, at jeg ikke måtte være til besvær? | Hvad kan jeg allerede, som jeg ikke fortæller om?',
'Stil dig foran spejlet, og sig dit fulde navn højt tre gange, lidt langsommere for hver gang. Gør så sætningen færdig: ”Jeg, [dit navn], vil gerne …” Kun én ting. Skriv den ned, og læg den et sted, hvor du ser den om morgenen.')}
def M(t,lead,abre,hoja,pedir,dia,fra): return dict(t=t,lead=lead,abre=abre,hoja=hoja,pedir=pedir.split(' | '),dia=dia,fra=fra)
ma={'11':M('11, intuitionens dør',
'Dit mestertal er 11. Det er to ettaller ved siden af hinanden, som to søjler med en dør imellem. Det er nøglen for den, der ved ting, før de kan forklares.',
'11 giver 1 sin stemme tilbage, tager farten af 5 og viser 8, hvilken del af byrden der ikke er din. Det virker gennem klarhed: Pludselig ser du det, der lå lige foran dig.',
'Skriv de to ettaller helt lige og med lidt luft imellem. Det mellemrum er døren. Lad dem ikke røre hinanden, og streg dem ikke under.',
'Klarhed til en beslutning, du har udskudt | At se, hvem det er godt for dig at lytte til | At stole på dit første indtryk',
'Læg mærke til klokken 11 om formiddagen og klokken 11 om aftenen. Stop op et minut, og spørg dig selv: Hvad er det, jeg allerede ved?',
'Jeg kender allerede det næste skridt. I dag tør jeg se det.'),
'22':M('22, bygmesterens dør',
'Dit mestertal er 22. Det er to toere, der støtter hinanden, og sammen giver de 4, fundamentets tal. Det er nøglen for den, der gør en idé til noget, man kan røre ved.',
'22 giver 5 en retning, så pengene kan blive hos dig, giver 1 en plan i stedet for en tvivl og gør byrden i 8 til et fast fundament. Det virker trin for trin: først ét, så det næste.',
'Lad de to tal stå på den samme usynlige linje, lige høje, som to grundsten. Skriv dem store og langsomt.',
'At gøre noget færdigt, du har begyndt på | Orden i din økonomi | Mennesker, der vil bygge sammen med dig',
'Vælg én opgave på 22 minutter om dagen. Sæt uret, gå i gang, og stop, når det ringer, også selv om du ikke er færdig.',
'Jeg bygger ét skridt om dagen, og det holder.'),
'33':M('33, hjertets dør',
'Dit mestertal er 33. Det er to tretaller, ordet, der gentages, og sammen giver de 6, hjemmets tal. Det er nøglen for den, der bringer trøst, hvor end vejen går, men endnu ikke har sat sig selv på listen.',
'33 minder 1 om, at din stemme også tæller derhjemme, lærer 5 at bruge penge på dig selv uden dårlig samvittighed og blødgør 8, for nogle byrder letter først, når man sætter ord på dem. Det virker gennem relationer.',
'Tegn kurverne runde, og luk dem blødt. Hvis stregen ryster lidt, er det helt i orden. Tegn den ikke op igen.',
'Fred med en i familien | At tage imod uden at føle, at du skylder noget | De rette ord til en samtale, der venter',
'Fortæl en gang om dagen nogen noget godt, du har tænkt, men ikke har sagt. Sig det en dag om ugen til dig selv.',
'Det, jeg giver, er også til mig.'),
'44':M('44, den rolige styrkes dør',
'Dit mestertal er 44. Det er to firtaller, fire solide vægge, og sammen giver de 8: det samme tal, som tyngede dig, men nu på sin rette plads. Det er nøglen for den, der har holdt ud længe og gerne vil have noget ud af det.',
'44 arbejder direkte med 8: Det skaber orden i det, du slæber på, indtil det kan løftes. Det giver 5 klare grænser, og det viser 1 i handling, at du godt kan. Det er langsomt, og det er solidt.',
'Lav stregerne lige og hjørnerne skarpe. Tag fire åndedrag, før du begynder at skrive.',
'At dit arbejde bliver anerkendt | At få afsluttet en gammel gæld | At hvile, uden at det hele falder sammen',
'Vælg hver morgen dagens fire ting. Fire, ikke ti. Resten må vente.',
'Det, jeg har gjort, bærer mig. Nu kan jeg hvile på det.'),
'88':M('88, overflodens dør',
'Dit mestertal er 88. Det er to ottetaller, to kredsløb, der aldrig brydes: Det, der går ud, kommer tilbage. Det er nøglen for den, der skal lære at tage imod lige så meget, som der bliver givet.',
'88 tager det 8, der blokerede dig, og sætter to af dem sammen i balance: at give og at tage imod. Det lærer 5 at finde hjem og 1 at sige en pris uden at slå blikket ned. Det virker gennem udveksling.',
'Tegn hvert 8 i ét træk uden at løfte kuglepennen. Stregen skal slutte, hvor den begyndte. Hvis den ikke gør det, så tag et nyt stykke papir.',
'At få den betaling, dit arbejde er værd | At noget, du har lånt ud, kommer tilbage | At tage imod hjælp uden at skamme dig',
'Hver gang du betaler noget, så sig indeni: ”Det går ud, og det kommer tilbage.” Hver gang du får noget, så sig ”tak” og ikke mere.',
'Jeg giver og tager imod i lige mål.')}
sem=[['søndag','Solen','Du er født på Solens dag. Det kan mærkes, når du kommer ind et sted, også når du helst vil gå ubemærket forbi. Din dag til at vise dig og bede om noget er søndag.'],
['mandag','Månen','Du er født på Månens dag. Dit humør går op og ned som tidevandet, og det er ikke en fejl: Det er dit indre ur. Din dag til at lytte og komme andre nærmere er mandag.'],
['tirsdag','Mars','Du er født på Mars’ dag. Du har masser af mod og ikke ret meget tålmodighed. Din dag til at tage fat på det, du undgår, er tirsdag.'],
['onsdag','Merkur','Du er født på Merkurs dag. Dit hoved forbinder tingene hurtigt, og ordene følger med. Din dag til at ringe, skrive og forhandle er onsdag.'],
['torsdag','Jupiter','Du er født på Jupiters dag, læremesterens dag. Folk spørger dig til råds. Din dag til at lære, undervise og bede om lønforhøjelse er torsdag.'],
['fredag','Venus','Du er født på Venus’ dag. Du søger harmoni og skønhed i det, du laver. Din dag til at blive gode venner igen og til at forkæle dig selv er fredag.'],
['lørdag','Saturn','Du er født på Saturns dag. Du lærte tidligt, at tingene har en pris. Din dag til at rydde op, afslutte og planlægge er lørdag.']]
rel=dict(igual='Din dato og dit navn giver det samme tal, {a}. Det sker sjældent. Den, du er indeni, og det, du viser udadtil, trækker i samme retning: at {ca}. Det giver dig stor styrke, men det efterlader dig også uden modvægt. Når trangen til at {ca} tager overhånd, så find en, der kærligt kan bremse dig.',
familia='Din dato giver {a}, og dit navn giver {b}. De to tal er i samme familie og forstår hinanden uden besvær. Din dato beder dig om at {ca}, og dit navn hjælper dig med at {cb}. Når du gør begge dele i samme uge, føles det, som om alt går let. Når du kun gør det ene, mangler du noget og ved ikke hvad.',
distinta='Din dato giver {a}, og dit navn giver {b}. De er i hver sin familie, og det er dér, din evige spænding ligger: Indeni har du brug for at {ca}, og alle andre forventer af dig, at du skal {cb}. Du behøver ikke vælge. Giv hver ting sin tid: først til at {ca} for din egen skyld, så til at {cb} for de andres.')
def Nt(t,s,i,p,o,m): return dict(t=t,s=s,in_=i,pasos=p,obs=o,man=m)
noc=[Nt('Første nat','Åbne','I aften åbner du. Du skal ikke opnå noget. Du skal bare skrive dit tal, sige mantraet og lade papiret gøre sin del.',
['Sluk fjernsynet, og sæt telefonen på lydløs. Sæt dig på sengen eller ved bordet med et hvidt stykke papir og en kuglepen.','Træk vejret langsomt tre gange. Brug åndedrætsknappen, hvis det hjælper dig.','Skriv dit mestertal, {m}, stort og midt på papiret. Ikke andet: hverken dit navn eller et ønske.','Se på tallet, og sig mantraet stille tre gange: {mantra}.','Fold papiret på midten: Det er for 8, det, du slæber på. Fold det igen: Det er for 5, dine penge. Fold det en tredje gang: Det er for 1, din selvtillid.','Læg papiret under madrassen, ud for brystet. Sluk lyset.'],
'Før jeg sover: Hvad vil jeg give slip på?','Om morgenen: det første, du husker, også selv om det kun er ét ord.'),
Nt('Anden nat','Lytte','I aften skriver du ikke noget tal. Papiret bliver, hvor det er. Din opgave er at lytte.',
['Tjek, at papiret stadig ligger under madrassen. Fold det ikke ud.','Læg dig ned, og læg en hånd på brystet.','Træk vejret langsomt tre gange.','Sig mantraet stille tre gange: {mantra}.','Tænk på den knude, der tynger dig mest: {nudo}. Led ikke efter en løsning. Spørg kun dig selv: Hvor længe har det været sådan?','Sluk lyset med det spørgsmål i tankerne.'],
'Før jeg sover: Hvor længe har det her tynget mig?','Om morgenen: Dukkede der en person, et sted eller en dato op?'),
Nt('Tredje nat','Lukke','Det er den sidste nat. Du slipper knuden og vælger, hvad der skal have dens plads.',
['Tjek, at papiret stadig ligger på sin plads, foldet.','Læg dig ned med den ene hånd på brystet og den anden på maven.','Træk vejret langsomt tre gange.','Sig mantraet stille tre gange: {mantra}.','Sig din sætning: ”{frase}”','Tænk på én eneste ting, du vil gøre anderledes i denne uge. Lille og konkret.'],
'Før jeg sover: Hvad skal have den plads?','Om morgenen: Tag papiret frem fra under madrassen, og gå videre til den fjerde morgen.')]
cua=dict(t='Den fjerde morgen',s='Hvad du gør med papiret',tx=['Tag papiret frem uden at folde det ud, og hold det et øjeblik mellem hænderne.','Sig: ”Tak, nu er det gjort.”','Vælg, hvad der skal ske med det: Riv det i små stykker, og smid det ud, eller begrav det i en urtepotte. Vil du hellere gemme det, så læg det i en skuffe, du sjældent bruger.','Brænd det ikke indendørs.','Skriv én linje om, hvordan du har det i dag. Du skal sammenligne den om syv dage.'])
sie=[dict(t=a,fra=b,acc=c) for a,b,c in[
('Se','I dag ser jeg mit liv, som det er, uden at kæmpe imod det.','Skriv tre rigtige tal ned: hvor meget du har, hvor meget du skylder, og hvor meget andre skylder dig.'),
('Sætte ord på','Jeg sætter ord på det, der tynger mig.','Skriv navnet på din vigtigste knude, og hvor du mærkede den i går.'),
('Bede om','Jeg beder klart om det, jeg vil, uden at undskylde.','Send den besked, du har udskudt. To sætninger er nok.'),
('Afslutte','Det, der er slut, er slut.','Få afsluttet én lille ting: et abonnement, en skuffe, et svar, du skylder.'),
('Tage imod','Jeg siger tak og gør det ikke mindre, end det er.','Tag i dag imod en ros, en hjælpende hånd eller en kop kaffe uden straks at give igen.'),
('Rydde op','Hver ting på sin plads, og jeg begynder med mig selv.','Tyve minutter med dine papirer eller dit regnskab. Sæt uret.'),
('Vælge','Jeg vælger, hvad der skal følge mig herfra.','Læs igen, hvad du skrev de tre nætter. Streg én sætning under, og læg den, hvor du kan se den.')]]
fir=[['Går din underskrift nedad mod slutningen?','Tegn en lige linje på et stykke papir, og skriv under på den, indtil underskriften bliver lige eller peger en anelse opad.'],
['Er der en streg, der går gennem dit navn?','Flyt stregen ned under navnet, så den støtter det, eller drop den.'],
['Kan man i det mindste læse dit forbogstav?','Skriv det første bogstav tydeligt. Det er døren til dit navn.'],
['Er din underskrift meget mindre end din almindelige skrift?','Gør den større, indtil den er på størrelse med din normale håndskrift.'],
['Mangler dit fornavn, så der kun står efternavnet?','Tilføj i det mindste dit forbogstav. Fornavnet er den del, der er din egen.'],
['Er det første bogstav mindre end de andre?','Gør det lidt højere end resten.'],
['Er stregen brudt i flere stykker?','Øv dig i at skrive underskriften i et eller to træk, i ro og mag.'],
['Står det sidste bogstav åbent, eller falder det nedad?','Slut med en kort streg opad eller fremad.'],
['Ser den forskellig ud, hver gang du skriver under?','Vælg én version, og gentag den tyve gange på et ark.'],
['Trykker du så hårdt, at det kan ses på arket nedenunder?','Slap af i hånden, og ånd ud, mens du skriver under.']]
pra=['Skriv dit fulde navn ti gange, langsomt, og se, hvilket bogstav du altid skynder dig med.','Vælg den rettelse på listen, du bedst kunne lide, og øv den tyve gange.','Sig dit fulde navn højt tre gange foran spejlet.','Skriv under ti gange med blikket på det første bogstav.','Præsenter dig i dag med det navn, du har valgt, uden at gøre det mindre.','Øv din nye underskrift på tre stykker papir uden betydning: en liste, en seddel, en kuvert.','Sammenlign underskriften fra dag 1 med den fra i dag. Behold den, der får dig til at rette ryggen.']
faq=[dict(q=a,a=b) for a,b in[
('Jeg får et andet mestertal end i testen','Tjek, at navnet er skrevet præcis som i testen, med de samme efternavne og mellemnavne. Ét bogstav ændrer summen. Tjek også dagen og året. Du kan rette det under ”Mere” og ”Mine oplysninger”.'),
('Hvilket navn skal jeg skrive?','Det fulde navn, som det står i dit pas. Dit kælenavn og din underskrift tjekker du for sig under ”Tjek af dit navn”.'),
('Jeg er blevet gift og har skiftet efternavn','Brug det navn, du tog testen med. Prøv bagefter det andet under ”Tjek af dit navn”, og se, hvad der ændrer sig. Begge navne er dine: Det, du blev født med, fortæller, hvor du kommer fra, og det nuværende, hvordan du præsenterer dig.'),
('Jeg skrev tallet forkert','Tag et nyt stykke papir, og begynd forfra på den nat. Det gør ikke noget.'),
('Jeg sprang en nat over','Fortsæt næste aften, hvor du slap. Er der gået mere end tre dage, er det bedst at begynde igen fra første nat med et nyt stykke papir.'),
('Kan jeg gøre det, hvis jeg ikke sover alene?','Ja. Læg papiret i din side af sengen. Du behøver ikke fortælle om det.'),
('Min seng har ikke en madras, jeg kan løfte','Læg papiret inde i pudebetrækket eller under sengen, ud for brystet.'),
('Skal jeg udtale mantraet perfekt?','Nej. Sig det langsomt og stille, sådan som det står i guiden. Det vigtigste er, at du giver det din opmærksomhed.'),
('Kan jeg sige det, hvis jeg har en anden religion?','Mantraet er en traditionel indisk hilsen til Ganesha, den, der åbner vejen. Vil du hellere lade være med at bruge det, så brug din personlige sætning eller en af dine egne bønner i stedet.'),
('Hvornår kan jeg gentage ritualet?','Når du er færdig med de 7 dage. Mange gentager det, når de begynder på noget nyt i livet, eller på deres stærke dag.'),
('Hvad er en stærk dag?','En dag, hvis tal er det samme som dit skæbnetal. Du kan bruge den til at vælge, hvornår du gør noget, du allerede har besluttet. Også på en stærk dag skal du læse det hele, før du skriver under.'),
('Hvad hvis jeg ikke mærker noget?','Det er almindeligt de første dage. Fortsæt med de 7 dage, og skriv ned undervejs. Hvis du bagefter føler, at det ikke er noget for dig, har du 30 dages garanti fra købet.'),
('Bliver mine noter slettet?','De bliver gemt på denne telefon og i denne browser. Dine tal kan altid beregnes igen ud fra dit navn og din dato, men det kan dine noter ikke. Gem din læsning som PDF, så du ikke mister dem.'),
('Hvordan gemmer jeg appen på telefonen?','iPhone: Åbn den i Safari, tryk på Del og ”Føj til hjemmeskærm”. Android: Åbn den i Chrome, tryk på de tre prikker og ”Føj til startskærm”.'),
('Jeg har købt en tilføjelse. Hvor er den?','Du får den på mail, på den adresse, du brugte ved købet. Kig også under Kampagner og i Spam. Hvis den ikke er der, så svar på mailen fra dit køb.'),
('Jeg har et andet spørgsmål','Svar på mailen fra dit køb, og fortæl os, hvad det drejer sig om.')]]
ups=[dict(t=t,s=s,intro=i,ben=b.split(' | ')) for t,s,i,b in[
('Min fars notesbog: 21 talritualer','Ét ritual om dagen efter de 3 nætter','Ritualet over tre nætter åbner. En vane gennem mange år vender tilbage på den fjerde dag. Denne notesbog fortsætter i 21 dage til med et kort ritual hver dag.',
'21 ritualer, ét om dagen, med det, du allerede har derhjemme | Tidspunktet og stedet for hvert ritual | Tegnet at lægge mærke til og plads til at skrive | Det ugentlige ritual, man bliver ved med efter dag 21'),
('Dine nærmestes tal','Din partner, dine børn, dine forældre','Du kender allerede dine egne tal. Med denne bog beregner du tallene for dem, du holder af, og ser, hvad der sker mellem jer.',
'Beregningsark til 8 personer | 9 profiler: som partner, som barn og som forælder | 45 kombinationer: hvad der fungerer, og hvor det går i stå | 10 sætninger, der åbner en samtale igen'),
('Klip familiebåndet over','Det, der går i arv fra generation til generation','Der er ting, du ikke selv har valgt. Du fik dem med hjemmefra. Denne guide hjælper dig med at finde det tal, der går igen i din familie, og sætte et punktum.',
'Taltræet over 3 generationer | De 9 mønstre, og hvad man kan gøre anderledes | Snoreritualet, trin for trin | Afslutningsbrevet og velsignelsen til dine børn og børnebørn'),
('Dine 90 dage: tegnenes dagbog','11:11, 222, 777, 888…','Efter ritualet begynder du at lægge mærke til ting. Denne dagbog følger dig i 90 dage, så du kan se, hvad der har ændret sig.',
'Ordbogen over tal, der gentager sig | 90 guidede dage: ét spørgsmål og én handling | Testen med 5 spørgsmål: tegn eller tilfælde | 4 pauser til at gøre status: dag 7, 30, 60 og 90')]]
D=dict(ui=ui,num=num,bl=bl,ma=ma,sem=sem,rel=rel,noc=noc,cua=cua,sie=sie,fir=fir,pra=pra,faq=faq,ups=ups)
tx=open('../../numerologia-fr-da/tienda/textos.py').read()
for u in ups: assert "t='"+u['t']+"'" in tx,u['t']
json.dump(D,open('da.json','w'),ensure_ascii=False,indent=1)
