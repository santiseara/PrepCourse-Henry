import json,re
A={}
A['v1']=("Orus","""Odważyłbyś się zobaczyć, kim byłeś przed tym życiem? Ja się odważyłem i aż mnie zamurowało.

Czułem, że coś w moim życiu ciągle się powtarza, i długo nie wiedziałem co. Zawsze to samo. Umowa prawie podpisana, klient już ściskał mi dłoń, a dzień wcześniej znikał. Potem przez tydzień zastanawiałem się, co zrobiłem źle, i nigdy nic nie znajdowałem.

Mój zięć zrobił swój test i nie przestawał o nim mówić. Tak długo nalegał, że zrobiłem test poprzednich wcieleń, tylko po to, żeby dał mi spokój.

Wpisujesz imię i datę urodzenia, a test pokazuje, kim byłeś w innym życiu. Pojawiło się, kim byłem, i zaniemówiłem. Siedziałem dziesięć minut z telefonem w ręku, bez słowa. Nikomu tego nie pokazałem.

Potem coś we mnie puściło. Myślałem, że nie nadaję się do prowadzenia firmy, i ta myśl powoli odeszła. Przestałem budzić się o czwartej rano i liczyć w głowie rachunki. Gdybym zrobił to, mając trzydzieści lat. Trzydzieści.

Dziś zadaję sobie pytanie, z którego kiedyś się śmiałem. Kim byłeś przed tym życiem? I co z tamtego życia powtarzasz dziś, nawet o tym nie wiedząc?

Jeśli jesteś nieufny tak jak ja wtedy, tym lepiej. Zrób go i sam wyciągnij wnioski. Jest pod przyciskiem „Dowiedz się więcej”, tuż poniżej. Nazywa się test poprzednich wcieleń, trwa minutę i nic nie kosztuje. Na końcu pojawia się osoba, którą byłeś przed tym życiem.

Zrób go dziś, zanim kolejna sprawa znowu rozpadnie się w ostatniej chwili. A potem powiesz mi, czy zrobił na tobie takie samo wrażenie jak na mnie.""")
A['v2']=("Leda","""A gdybym ci powiedziała, że można odkryć, kim byłaś przed tym życiem?

Po tylu latach słuchania tych samych historii zrozumiałam jedno. Człowiek przychodzi zmęczony i nie rozumie, dlaczego jego życie zawsze zacina się w tym samym miejscu. I szuka odpowiedzi wszędzie, tylko nie tam, gdzie może ona być.

Bo prawie nikt nie zatrzymuje się, żeby zapytać: a kim byłam przed tym życiem?

Jest sposób, żeby to odkryć. Wystarczy twoje imię i data urodzenia. Kliknij „Dowiedz się więcej”, tuż poniżej. To nic nie kosztuje i trwa niecałą minutę. Nazywa się test poprzednich wcieleń.

Nie odkładaj tego na kiedyś.""")
# v3: podcast. S = señora, E = entrevistador
V3=[("S","Wszyscy przychodzimy na świat ze swoim zwierzęciem mocy: wilkiem, orłem, sową, niedźwiedziem. I całe życie nie wiesz, które jest twoje ani co robi."),
("S","Moja przyjaciółka myślała, że to wiek. Potem, że to rynek pracy. W końcu uwierzyła, że to ona sama. A to nie było nic z tego."),
("S","Każdy idzie przez życie ze swoim zwierzęciem. Jeden jest sową, drugi sokołem, trzeci wilkiem. I to zwierzę albo otwiera ci drogę, albo ją zamyka."),
("E","A jej zwierzę?"),
("S","Jej nigdy drogi nie otworzyło. Przeszła na emeryturę, wróciła do pracy i nigdy się nie dowiedziała, które to było."),
("E","I przez cały ten czas miała do siebie żal. Niepotrzebnie. A data urodzenia już to mówi. Kto nas teraz słucha, może sprawdzić swoje?"),
("S","Tak, możesz je odkryć od razu. Chcesz wiedzieć, które jest twoje i czy otwiera ci drogę, czy ją zamyka? Kliknij „Dowiedz się więcej”, tuż poniżej, i zrób test zwierzęcia mocy. Nic nie kosztuje, trwa niecałą minutę. Zanim minie kolejny rok, a ty znowu będziesz się zastanawiać. Kliknij tutaj.")]
A['v3s']=("Leda","\n\n".join(t for q,t in V3 if q=="S")); A['v3e']=("Orus","\n\n".join(t for q,t in V3 if q=="E"))
def v46(f):
    g=lambda a,b:a if f else b
    return f"""Poprzednie wcielenie wyjaśniło mi, dlaczego ja i pewna osoba z mojej rodziny nigdy się nie rozumiemy.

Posłuchaj. Jest ktoś bardzo mi bliski, nie powiem kto, powiem tylko, że widujemy się na każde święta. Tak było przez całe życie. W drodze powtarzałem sobie, co jej powiem. Jechałem tam z postanowieniem, że będę miły, a po dziesięciu minutach już się kłóciliśmy. Wychodziłem z ciężarem na sercu i wracałem do domu, przysięgając, że to był ostatni raz.

Próbowałem już wszystkiego. Pisałem listy, chodziłem na terapię. Potem się zmęczyłem i po prostu się odsunąłem. {g('Mój mąż już nawet nie pytał. Widział moją minę w drzwiach i wszystko wiedział.','Moja żona już nawet nie pytała. Widziała moją minę w drzwiach i wszystko wiedziała.')}

Bratowa znalazła mnie w łazience, płakałem, na czyichś urodzinach. Następnego dnia zadzwoniła i wysłała mi test poprzednich wcieleń. Pyta o imię i dzień, w którym się urodziłeś, i pokazuje, kim byłeś w innym życiu.

Zrobiłem go i pojawiło się coś o mnie, o czym myślałem, że wiem tylko ja. Nie umiem dobrze wytłumaczyć, co się zmieniło. Wiem, że teraz mogę być z nią w jednym pokoju i nie liczyć minut.

A teraz pytanie do ciebie. Kim ty byłeś przed tym życiem? I co z tamtego życia wciąż powtarza się w twoim?

Zrobię dla ciebie to, co bratowa zrobiła dla mnie. Kliknij „Dowiedz się więcej”, tuż poniżej. Test poprzednich wcieleń nic nie kosztuje i trwa najwyżej minutę. Odkryjesz, kim byłeś w życiu przed tym.

Zrób go przed następnymi świętami, żeby pojechać tam, już wiedząc. Kliknij tutaj i zrób to dla siebie. Choćby po to, żeby przestać myśleć, że to z tobą jest coś nie tak."""
A['v6']=("Orus",v46(False))
F=v46(True)
for a,b in [("powtarzałem","powtarzałam"),("Jechałem","Jechałam"),("będę miły","będę miła"),("już się kłóciliśmy","już się kłóciłyśmy"),("Wychodziłem","Wychodziłam"),("wracałem","wracałam"),("Próbowałem","Próbowałam"),("Pisałem","Pisałam"),("chodziłem","chodziłam"),("się zmęczyłem","się zmęczyłam"),("się odsunąłem","się odsunęłam"),("płakałem","płakałam"),("się urodziłeś","się urodziłaś"),("kim byłeś","kim byłaś"),("Zrobiłem","Zrobiłam"),("myślałem","myślałam"),("Kim ty byłeś","Kim ty byłaś")]:
    assert a in F,a; F=F.replace(a,b)
A['v4']=("Leda",F)
A['v5']=("Leda","""Umierałam z zazdrości o moją sąsiadkę. Ta zazdrość zżerała mnie od środka, aż odkryłam, że ona męczyła się tak samo jak ja. A to, co pomogło jej wszystko zrozumieć, przyszło z poprzedniego wcielenia.

Patrzyłam, jak jej się układa, i gryzłam się w środku, myśląc, że jej zawsze było łatwo. Ale to wcale nie było tak. Męczyła się tak samo jak ja. Pieniądze jej uciekały i wszystko zacinało się w tym samym miejscu.

Pewnego dnia opowiedziała mi, że zrobiła test poprzednich wcieleń. I powiedziała coś, co nigdy nie wyszło mi z głowy: wtedy zrozumiała, że to, co się powtarzało, to nie była ona. To przyszło z wcześniej.

Dziś ona żyje lekko, a ja dalej stoję w miejscu. Wiesz, co zrobiłam? Przestałam patrzeć, jak ona żyje lekko, i postanowiłam zrobić to samo co ona.

Kliknij „Dowiedz się więcej”, tuż poniżej. To test poprzednich wcieleń, nic nie kosztuje. W niecałą minutę pokaże ci, kim byłaś w poprzednim wcieleniu.

Zrób to samo co ona, zanim minie kolejny rok z tym samym pytaniem. A potem powiesz mi, czy zrobił na tobie takie samo wrażenie jak na niej.""")
A['v5']=(A['v5'][0],A['v5'][1].replace("To przyszło z wcześniej.","To było w niej od dawna."))
T={};V={}
def partir(k,v,t,mx=92):
    cur=[];i=0
    for p in t.split("\n\n"):
        if cur and len(' '.join(cur+[p]).split())>mx: T[f'{k}_{i:02d}']='\n\n'.join(cur);V[f'{k}_{i:02d}']=v;i+=1;cur=[]
        cur.append(p)
    T[f'{k}_{i:02d}']='\n\n'.join(cur);V[f'{k}_{i:02d}']=v
for k,(v,t) in A.items():
    open(f'ads/voz/{k}.txt','w').write(t); partir(k,v,t)
json.dump(V3,open('ads/voz/v3_turnos.json','w'),ensure_ascii=False)
vsl=json.load(open('vsl/voz/tramos.json'))
Q=[[k,'Orus',t] for k,t in vsl.items()]+[[k,V[k],T[k]] for k in T if V[k]=='Orus']+[[k,V[k],T[k]] for k in T if V[k]!='Orus']
json.dump(Q,open('/private/tmp/claude-501/s/085182510203/scratchpad/cola.json','w'),ensure_ascii=False)
print(len(Q),[(q[0],q[1],len(q[2].split())) for q in Q[36:]])
