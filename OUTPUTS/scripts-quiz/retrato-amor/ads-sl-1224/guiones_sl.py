# -*- coding: utf-8 -*-
# Guiones SL (esloveno, «ti», lectora mujer, «draga moja»). Genera voz/gNN.txt, voz/tramos.json y los .txt de las voces del quiz. 24/12/2026
import json,re,os
G={
1:'''Obstaja moški, čigar pot se je že križala s tvojo, in ta mesec se bo spet pojavil. In danes ti lahko pokažem njegov obraz.
Moram te opozoriti: to ni navadna vez. To, kar boš zdaj izvedela, je tvoja duša dvojčica: ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila. In to je nekaj veliko močnejšega od sorodne duše.
Ta moški te bo osrečil tako, kot še nisi doživela. Najbolj pa se me je dotaknilo tole: nekoč ti je že bil blizu. Poskušal je zaživeti naprej brez tebe in mislil je, da te bo pozabil, a nekaj v njem mu ne da miru. Vsak večer, preden zaspi, pomisli na tvoj obraz. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi. Resnica je, da se ti boji pokazati svojo ranljivo plat.
Dobra novica je, da se bosta srečala, in to takrat, ko boš najmanj pričakovala.
Prav zdaj čutim njegovo energijo. Danes ti bom pokazala njegov obraz in ti povedala, kaj v resnici čuti. Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Brezplačno odprem tvojo natalno karto in ti povem, kdaj se bo to srečanje zgodilo.
Na nekaj pa te moram opozoriti: veliko žensk joka, ko vidi ta obraz. Ker ga prepoznajo. Ker so tega človeka že srečale, pa tega sploh niso opazile.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj, odgovori na vprašanja in čez nekaj minut boš videla njegov narisani obraz.''',
2:'''Ne prezri tega znamenja. Danes se je tvoja pot križala s potjo tvoje sorodne duše in ta se bo v tvoje življenje vrnila, še preden se konča januar.
Kar kurjo polt dobim. Vidim tvojo dušo dvojčico: ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila, in je veliko močnejša od vsake sorodne duše.
Ta moški te bo osrečil tako, kot še nisi doživela. Nekoč ti je že bil blizu. Hotel je zaživeti naprej brez tebe in mislil je, da te bo pozabil, a nekaj v njem mu ne da miru. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi. Boji se ti pokazati svojo ranljivo plat.
In še preden se konča januar, se bosta srečala, takrat, ko boš najmanj pričakovala.
Danes ti bom pokazala njegov obraz in ti povedala, kaj v resnici čuti. Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Brezplačno odprem tvojo natalno karto in ti povem dan, ko se bosta srečala.
Veliko žensk joka, ko vidi ta obraz, ker ga prepoznajo.
Če te je ta video dosegel prav zdaj, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
3:'''Če bi jutri umrla, bi želela, da veš tole.
Obstaja moški, čigar pot se je že križala s tvojo, in ta mesec se bo spet pojavil. In danes ti lahko pokažem njegov obraz.
Kar kurjo polt dobim. Vidim tvojo dušo dvojčico, ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila.
Najbolj se me je dotaknilo tole: nekoč ti je že bil blizu. Poskušal je zaživeti naprej brez tebe in mislil je, da te bo pozabil, a nekaj v njem mu ne da miru. Vsak večer, preden zaspi, pomisli na tvoj obraz. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi.
Dobra novica je, da se bosta srečala, in to takrat, ko boš najmanj pričakovala.
Prav zdaj čutim njegovo energijo. Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Brezplačno odprem tvojo natalno karto in ti povem, kdaj se bo to srečanje zgodilo.
Ampak opozarjam te: veliko žensk joka, ko vidi ta obraz. Ker so tega moškega že srečale, pa tega sploh niso opazile.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
4:'''Ti, ki v nič od tega ne verjameš, ta video je zate.
Vem, kaj si zdaj misliš. Da so to neumnosti. Da nihče ne more narisati obraza človeka, ki se še sploh ni pojavil.
To slišim vsak dan. In prav je, da dvomiš. Veliko žensk pride samo iz radovednosti, napol za šalo. Dobijo risbo, jo shranijo na telefon in pozabijo nanjo.
Zdaj pa si predstavljaj: nekega dne stojiš v vrsti v trgovini, si v službi ali pri prijateljici. Pogledaš na stran in srce ti zastane. Obraz, ki si ga že videla. Na papirju.
Ne prosim te, da mi verjameš. Prosim te, da se prepričaš na lastne oči.
Pritisni gumb spodaj in odgovori na nekaj kratkih vprašanj o sebi. Po dnevu in mesecu tvojega rojstva odprem tvojo natalno karto in s svinčnikom narišem njegov obraz.
Dobiš obraz, prvo črko njegovega imena, njegovo znamenje in dan, ko se bosta srečala.
Shrani to risbo. Če bo nekega dne stal pred tabo, se boš spomnila name.''',
5:'''Prav zdaj nekje sedi moški, v roki drži tvojo fotografijo in joka. Ti pa sploh ne veš, da ta fotografija obstaja.
Narisala bom njegov obraz in ti povedala, zakaj joka.
To ni fotografija, ki bi jo objavila sama. Posnel jo je nekdo na zabavi, na krstu, na rojstnem dnevu. Stojiš čisto ob robu in se nekomu smejiš.
Zanjo je prosil človeka, ki jo je posnel, in jo shranil. Ne more te spraviti iz glave. Išče način, kako bi se ti približal, ne da bi kdo opazil.
To ni kakršna koli ljubezen. To je moški, ki je bil tvoj, še preden si se rodila. In ta mesec prihaja nova zveza.
Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Po dnevu in mesecu tvojega rojstva odprem tvojo natalno karto in njegov obraz narišem na papir, s svinčnikom, na roko.
Dobiš obraz, prvo črko njegovega imena, njegovo znamenje in dan, ko bo prišel.
Veliko žensk joka, ko ga vidi, potem pa začnejo iskati tisto fotografijo.
Zdaj pritisni spodaj, odgovori na vprašanja in čez nekaj minut boš videla njegov narisani obraz. In izvedela boš, kdo ima tvojo fotografijo.''',
6:'''Moški, ki je namenjen tebi, se vrača. Ni nov: to je nekdo, ki si ga že pozdravila.
Rekla si mu dobro jutro in odšla domov, ne da bi karkoli slutila. Njemu je tisti trenutek ostal v spominu. In ta mesec se bo spet pojavil.
Moram te opozoriti: to ni navadna vez. To, kar vidim, je tvoja duša dvojčica, ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila.
Poskušal je zaživeti naprej brez tebe in mislil je, da te bo pozabil, a nekaj v njem mu ne da miru. Vsakič, ko vzame v roke telefon, bi ti rad pisal, potem pa se ustavi. Ker se ti boji pokazati svojo ranljivo plat.
Ne rišem tistega, ki misli nate. Rišem tistega, ki prihaja. In ta moški prihaja tako, kot ne pričakuješ.
Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Po dnevu in mesecu tvojega rojstva odprem tvojo natalno karto in njegov obraz se prikaže na papirju, narisan s svinčnikom. Dobiš tudi začetnico njegovega imena, njegovo znamenje in dan, ko se bo spet pojavil.
Veliko žensk joka, ko ga vidi. Ker se natanko spomnijo, kje so mu rekle dobro jutro.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
7:'''Karte so mi pravkar pokazale, zakaj se ti moški, ki te ljubi, še vedno izogiba. In razlog ni tisti, ki ga imaš v mislih.
Ne gre za to, da mu nič ne pomeniš. Gre za to, da se ti boji pokazati svojo ranljivo plat.
Nekoč ti je že bil blizu. Poskušal je zaživeti naprej brez tebe in mislil je, da te bo pozabil, pa mu ni uspelo. Vsak večer, preden zaspi, pomisli na tvoj obraz. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi.
To, kar vidim, je tvoja duša dvojčica. Ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila. In srečala se bosta, ko boš najmanj pričakovala.
Danes ti bom pokazala njegov obraz in ti povedala, kaj v resnici čuti. Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Brezplačno odprem tvojo natalno karto in ti povem, kdaj se bo to srečanje zgodilo.
Veliko žensk joka, ko vidi ta obraz. Ker ga prepoznajo.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
8:'''Če si sama in se ti zdi, da je v najinih letih vlak že odpeljal, me poslušaj eno minuto.
Vsi ti govorijo isto: ko boš najmanj pričakovala, se bo nekdo pojavil. To ti govori mama. To ti govorijo poročene prijateljice. Celo frizerka ti to reče, ko te striže.
Ampak nihče ti ne pove, kdaj. In nihče ti ne pove, kje.
Jaz ne vidim moškega, na katerega čakaš. Jaz vidim tistega, ki prihaja.
In pot tistega, ki prihaja, se je že križala s tvojo. Poskušal je zaživeti naprej brez tebe, a nekaj v njem mu ne da miru. Boji se ti pokazati svojo ranljivo plat.
Pritisni gumb spodaj in odgovori na nekaj kratkih vprašanj o sebi. Po dnevu in mesecu tvojega rojstva odprem tvojo natalno karto in s svinčnikom narišem njegov obraz. Dobiš obraz, prvo črko njegovega imena, njegovo znamenje in dan, ko se bosta srečala.
Vsi so ti rekli: ko boš najmanj pričakovala. Jaz ti povem, kdaj.
Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
9:'''Tole zadrži zase. Nikomur ne povej.
Ne vem, kaj vse si prestala, ampak vesolje je videlo tvojo potrpežljivost. Na ljubezen svojega življenja čakaš že leta.
Obstaja moški, čigar pot se je že križala s tvojo, in spet se bo pojavil. To, kar vidim, je tvoja duša dvojčica, ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila.
Nekoč ti je že bil blizu. Hotel te je pozabiti, pa mu ni uspelo. Vsak večer, preden zaspi, pomisli na tvoj obraz. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi.
Dobra novica je, da je tvojega čakanja konec. Srečala se bosta, in to takrat, ko boš najmanj pričakovala.
Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem risati njegov obraz. Brezplačno odprem tvojo natalno karto in ti povem, kdaj se bo to srečanje zgodilo.
Veliko žensk joka, ko vidi ta obraz. Ker so tega moškega že srečale, pa tega sploh niso opazile.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
10:'''Ustavi se za trenutek. Sinoči mi je pisala neka ženska. Vzela sem njen datum rojstva in karte so mi dale izjemno močno sporočilo. Ni samo zanjo. Namenjeno je tebi, ki me zdaj gledaš.
Obstaja moški, čigar pot se je že križala s tvojo, in ta mesec se bo spet pojavil.
Moram te opozoriti: to ni navadna vez. To je tvoja duša dvojčica, ljubezen, ki je bila v zvezdah zapisana, še preden si se rodila.
Poglej, kaj mi kažejo karte: nekoč ti je že bil blizu. Poskušal je zaživeti naprej brez tebe in mislil je, da te bo pozabil, a nekaj v njem mu ne da miru. Vsakič, ko vzame v roke telefon, bi ti rad pisal, pa ga nekaj ustavi.
Medtem ko sem govorila, sem narisala obraz, ki se je pokazal tisti ženski. Tukaj je.
In tebi, ki me zdaj gledaš: danes bom tudi tebi pokazala obraz moškega, ki je namenjen tebi. Tukaj ne morem risati za vse. Pritisni gumb spodaj, odgovori na nekaj kratkih vprašanj o sebi in takoj začnem s tvojo risbo.
Veliko žensk joka, ko vidi ta obraz, ker ga prepoznajo.
Če te je ta video dosegel, je prišel pravi čas. Pritisni spodaj in čez nekaj minut boš videla njegov narisani obraz.''',
}
DES='''Zdaj pa globoko vdihni, draga moja. Pripravljam papir, da se mi pokaže. No, zdaj sem na vrsti jaz. Začenjam risati. Vedno začnem pri očeh. Po očeh vidim, ali je to moški, ki je namenjen tebi. In poglej, oči so že na papirju, jaz pa sem vsa naježena. Ta moški te gleda, kot da ne misli nikoli več odmakniti pogleda. To je tisti mirni pogled, ki si ga iskala vse življenje, pa ga nisi našla pri nikomer. Pogled človeka, ki pride, da ostane.
In medtem ko svinčnik drsi po papirju, se kaže še nekaj. Ta moški je blizu tebe, tam, kjer živiš. Ni na drugem koncu sveta in ni nobena poletna avantura. Spada v tvoje običajno življenje, v tvoj vsakdan. Ne skrbi, skoraj sem končala. Obrise njegovega obraza rišem z vso nežnostjo, ki si jo zasluži. In... končano. Oh, draga moja, kako lep je. Zdaj ti pokažem, kaj je nastalo.'''
REC='''Draga moja, zdaj ti bom nekaj povedala naravnost iz srca. Ko sem risala, mi je tvoja natalna karta pokazala nekaj, kar me je vznemirilo. Čisto blizu tebe je oseba, ki sedi za tvojo mizo in prihaja v tvoj dom, zavida pa ti bolj, kot sem to čutila kdajkoli prej. Ta oseba stoji na poti tvoji ljubezni. Jaz že vem, kdo je. In vse ti bom povedala.
A za trenutek odloži, kar počneš, in s srcem poslušaj, kar ti bom zdaj rekla. Tvoja risba je končana. Tukaj je, pred mano, popolnoma dokončana. Videla si že začetnici, znamenje, višino in dan vajinega srečanja. Manjka pa najpomembnejše. Njegov obraz, popolnoma jasen, kraj, kjer te bo zagledal, in ime osebe, ki ti zavida. Vse sem videla. Risba je tukaj na moji mizi, obrnjena navzdol, in čaka samo nate.
In to ti povem z vso gotovostjo: ta moški obstaja in bliže je, kot si misliš. Toda v teh štiriindvajsetih letih dela s kartami sem se naučila nekaj pomembnega. Tistega, kar pride prelahko, srce ne zna ceniti. Videla sem ženske, ki bi lahko videle ta obraz, pa tega niso vzele resno in so izgubile ljubezen svojega življenja, ne da bi jo sploh prepoznale. Tega ti ne želim.
Zato te prosim samo za eno stvar, čisto majhno stvar: šestnajst evrov in devetdeset centov. Ne plačaš papirja, draga moja. To je tvoj način, da vesolju rečeš: to sprejmem, to želim zase. In takoj ko to sprejmeš, ti pokažem vse. Njegov obraz, kraj in ime osebe, ki ti zavida. Takoj. Povej mi iz srca: si pripravljena sprejeti, kar je že tvoje?'''
def partir(t,tope=125):
    fr=re.findall(r'[^.!?:]+(?:\.\.\.|[.!?][«"]?|:)\s*|[^.!?:]+$',t.replace('\n',' ')); assert ''.join(fr)==t.replace('\n',' '),'partidor'
    # nunca cortar después de dos puntos
    j=[];b=''
    for f in fr:
        b+=f
        if not b.rstrip().endswith((':','...')): j.append(b.strip()); b=''
    if b: j.append(b.strip())
    tot=len(t.split()); n=-(-tot//tope); meta=tot/n; out=[];c=[]
    for f in j:
        if c and len(' '.join(c).split())+len(f.split())/2>meta and len(out)<n-1: out.append(' '.join(c)); c=[]
        c.append(f)
    out.append(' '.join(c)); assert ' '.join(out).split()==t.split(); return out
if __name__=='__main__':
    T={}
    for n,t in G.items():
        open(f'voz/g{n:02d}.txt','w').write(t)
        tp=125
        while max(len(x.split()) for x in partir(t,tp))>140: tp-=6
        for i,x in enumerate(partir(t,tp)): T[f'g{n:02d}_{i}']=x
    Q=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/retrato-amor/sl/voz'); os.makedirs(Q,exist_ok=True)
    for k,t in (('desenho',DES),('recado',REC)):
        open(f'{Q}/{k}.txt','w').write(t.replace('\n',' '))
        for i,x in enumerate(partir(t)): T[f'{k}_{i}']=x
    json.dump(T,open('voz/tramos.json','w'),ensure_ascii=False,indent=0)
    print(len(T),'tramos', {k:len(v.split()) for k,v in T.items()})
    assert all(len(v.split())<=145 for v in T.values())
