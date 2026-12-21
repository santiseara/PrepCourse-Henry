# -*- coding: utf-8 -*-
"""TSL noruegos (nb-NO, «du», kvinnelig leser) de Kjærlighetens portrett (Retrato del Amor NO, 21/12/2026): clon de RA_CS.
Precios: tabla internacional fija 59,90/39,90/20,90/59,90 US$, tachado al doble. Experta: Marta Elvestad."""
from tsl_textos import P, linea, campos, incluye, O

PRECIOS_RA_NO = {1: (59.90, 119.80), 2: (39.90, 79.80), 3: (20.90, 41.80), 4: (59.90, 119.80)}

UI_NO = dict(eyebrow='Vent &middot; ikke lukk ennå', cierre='Hvis du tar med én ting til, la det være',
             pd='P. S.', h1='Hvis du tar med noe mer,<br>la det være <em>dette</em>.',
             legal='Pris: {price} (ordinær pris: %%TACHADO%%). Engangsbetaling, trukket fra det samme kortet som du betalte bestillingen din med.<br>Ved å trykke på knappen godtar du salgsvilkårene, inkludert trekk av beløpet som vises på denne siden for dette tilleggstilbudet.')

RA_NO = {
 1: dict(
  carga='Lagrer portrettet ditt…',
  relato=P('Portrettet ditt er allerede tegnet.', 'Men kortene viste meg én ting til.', 'Noe fra året som går mot slutten, <em>henger fortsatt ved deg</em>.'),
  bajada='Det er nettopp dette som åpner veien hans til deg.',
  icono='🥂', ficha_small='Din nyttårsaften', producto='Nyttårsritualet for kjærlighet',
  linea=linea(('I dag', 'Du har ansiktet hans'), ('31. desember', 'Du gjør ritualet'), ('2027', '12 nymåner leder ham')),
  campos=campos(('Lyset som leder ham', '%s lys tent klokken %s ved siden av portrettet ditt' % (O('Et rosa'), O('23:47'))),
                ('Det du gir slipp på 30. desember', 'et bad med %s og %s, med ordene jeg gir deg' % (O('roser'), O('grovt salt'))),
                ('Din første nymåne', '%s, med et ritual på %s' % (O('7. januar'), O('5 minutter')))),
  frases=['Ritualet ditt er allerede skrevet…', 'Steg for steg, med klokkeslett…', 'Det gjenstår bare å legge det til.'],
  argumento=P('Møtet deres er nær, men veien er ikke helt fri ennå. Et forhold du ikke har avsluttet, en skuffelse som fortsatt gjør vondt: så lenge du bærer på dette, går han mot deg, men han går i ring.',
              'Og det finnes én natt i året som er annerledes: <b>midnatt på nyttårsaften er som en dør</b>. Det du gjør i de få minuttene, setter tonen for alle de tolv månedene som kommer.'),
  si='Ja, jeg vil ha nyttårsritualet mitt',
  incluye=incluye(('Renselsen 30. desember', 'Et bad med roser og grovt salt, for å vaske av deg det det gamle året har lagt igjen.'),
                  ('Midnattsritualet', 'Hva du skal ha på deg, 12 ønsker med 12 druer, et ark du brenner og et lys, så han finner deg.'),
                  ('Brevet til universet', 'Hvordan du beskriver kjærligheten du vil leve, og hvor du gjemmer brevet gjennom året.'),
                  ('Nymånene i 2027', 'Datoer og et ritual på fem minutter for hver måned, så veien ikke lukker seg.')),
  remate='Alt med enkle ting. Du får det som PDF sammen med portrettet ditt.',
  cita='Bestemoren min gjorde dette hver nyttårsaften.<br>Mens alle andre skålte, åpnet hun døren.',
  mark='en åpen vei for ham',
  pd='Nyttårsaften står for døren. Neste natt som denne kommer først om et år. Vi legger ritualet til portrettet ditt i den samme e-posten, uten at du må skrive inn kortet på nytt.',
  no='Nei takk, jeg feirer nyttår som jeg alltid gjør'),
 2: dict(
  carga='Lagrer bestillingen din…',
  relato=P('Portrettet ditt er allerede ferdig.', 'Men en dag kommer tvilen.', 'Og klokken to om natten <em>har du ingen å spørre</em>.'),
  bajada='Med henne har du meg for hånden hver gang hjertet ditt begynner å slå fortere.',
  icono='🔮', ficha_small='Din kortlesning klokken to om natten', producto='Martas personlige assistent',
  linea=linea(('Du møter noen', 'Noe rører seg i deg'), ('Du skriver', 'Med dine egne ord'), ('Rett etterpå', 'Tre kort og hva du skal gjøre')),
  campos=campos(('Det du skriver til henne', '«Han er %s, han ser ofte på meg, men %s»' % (O('Jomfru'), O('sier ingenting'))),
                ('Det hun svarer', '%s, %s og hva du skal gjøre denne uken' % (O('Eremitten'), O('To begre')))),
  frases=['Assistenten din er allerede klar…', 'Hun legger kortene slik jeg gjør…', 'Det gjenstår bare å legge henne til.'],
  argumento=P('Det kommer til å skje: du møter noen og vet ikke om det er ham. Han skriver til deg, og du vet ikke om du skal svare med en gang. Han er stille i to dager, og du grubler. En venninne sier det du vil høre.',
              'Derfor laget jeg henne: <b>min måte å lese kort på, i telefonen din, når som helst</b>. Med varme, men uten å bare si det du vil høre.'),
  si='Ja, jeg vil ha deg i telefonen',
  incluye=incluye(('En assistent for alltid', 'Du limer inn teksten min én gang i gratisversjonen av ChatGPT eller Gemini. Ingen abonnement.'),
                  ('40 spørsmål fra Marta', 'De som fungerer best når du spør kortene om kjærlighet.'),
                  ('Min lesning av møtet', 'Den jeg bruker ved bordet mitt for å se når to mennesker møtes.')),
  remate='En halvtimes konsultasjon kan koste mer enn dette.',
  cita='Et godt spørsmål sparer deg for uker.<br>Å gjette alene sliter på hjertet.',
  mark='visshet om hva du skal gjøre når du tviler',
  pd='Vi legger henne til portrettet ditt i den samme e-posten, uten at du må skrive inn kortet på nytt. Du har henne i lomma hele året.',
  no='Nei takk, jeg klarer meg selv'),
 3: dict(
  carga='Lagrer bestillingen din…',
  relato=P('Du har allerede ansiktet hans.', 'Men en tvillingflamme dukker nesten aldri opp slik du forestiller deg.', 'Mange kvinner <em>møter ham uten engang å legge merke til det</em>.'),
  bajada='Med dette kjenner du ham igjen når han dukker opp.',
  icono='💞', ficha_small='Når han dukker opp', producto='De 7 tegnene på tvillingflammen din',
  linea=linea(('I dag', 'Du har ansiktet hans'), ('Møtet', 'Tegnene dukker opp'), ('Uke 1', 'Du vet at det er ham')),
  campos=campos(('Tegnet i øynene', 'hva som skjer %s når %s' % (O('i blikket hans'), O('han snakker til deg første gang'))),
                ('Tallet som gjentar seg', 'du begynner å se %s %s' % (O('11:11'), O('absolutt overalt'))),
                ('Det sterkeste', 'det du kjenner %s' % O('i brystet før han sier navnet ditt'))),
  frases=['De 7 tegnene er allerede skrevet…', 'Med en test på om det virkelig er ham…', 'Det gjenstår bare å legge dem til.'],
  argumento=P('Noen ganger kommer han stille, litt kjølig, og ser ut som en hvilken som helst annen mann. Hvis du ikke vet hvor du skal se, behandler du ham som alle andre, og han går.',
              'Men det finnes sju tegn som går igjen hver gang. <b>Den som kjenner dem, kjenner ham igjen. Den som ikke kjenner dem, går forbi ham på gaten</b>.'),
  si='Ja, jeg vil kjenne ham igjen',
  incluye=incluye(('De 7 tegnene', 'Blant dem tegnet i øynene, tallet, drømmen før møtet og det du kjenner i brystet.'),
                  ('De første ukene', 'Hva du skal gjøre og hva du bør unngå, så du ikke skremmer ham bort.'),
                  ('Testen', 'Så du vet om det er ham eller noen andre.')),
  remate='Du får det som PDF på e-post sammen med portrettet ditt.',
  cita='Ansiktet hans forteller deg hvem han er.<br>Tegnene forteller deg at det er nå.',
  mark='muligheten til å kjenne ham igjen i tide',
  pd='Vi legger dem til portrettet ditt i den samme e-posten, uten at du må skrive inn kortet på nytt.',
  no='Nei takk, jeg går videre uten tegnene'),
 4: dict(
  carga='Lagrer bestillingen din…',
  relato=P('Se på moren din og bestemoren din.', 'Spør deg selv om de ikke opplevde det samme i kjærligheten som du.', 'Det ligner ikke bare: <em>det er den samme historien</em>.'),
  bajada='Det er nettopp dette som gjør at historien slutter med deg.',
  icono='✂️', ficha_small='Det som ligger i blodet ditt', producto='Å kutte slektslinjen',
  linea=linea(('Bak deg', 'Det som aldri ble avsluttet'), ('I dag', 'Hvordan det viser seg i kjærligheten'), ('Kuttet', 'Det slutter med deg')),
  campos=campos(('Det du har arvet', 'fra %s: %s' % (O('mors side'), O('en mann som går'))),
                ('Der det kuttes', 'i %s, %s' % (O('det nøyaktige punktet'), O('med et ritual hjemme')))),
  frases=['Kartet over slektslinjen din venter på deg…', 'Med det nøyaktige punktet der den kuttes…', 'Det gjenstår bare å legge det til.'],
  argumento=P('Mannen som gikk. Han som aldri valgte henne. Å bli alene, oppdra barna, bære alt. I kjærligheten går det som ikke blir avsluttet, i arv i blodet, fra mor til datter. Slik har det kommet helt til deg.',
              'Portrettet ditt viser deg mannen. <b>Men det du allerede har i blodet, fortsetter sin egen vei</b>, hvis ingen kutter det.'),
  si='Ja, jeg vil at det skal slutte med meg',
  incluye=incluye(('Det du har arvet', 'Hvordan du tegner kjærlighetskartet til kvinnene i familien din.'),
                  ('Hvordan det viser seg i dag', 'Tegnene i kjærlighetslivet ditt, akkurat nå.'),
                  ('Det nøyaktige kuttpunktet', 'Der historien gjentar seg, så du kan avslutte den akkurat der.'),
                  ('Et ritual du gjør hjemme', 'Så du kan avslutte det med dine egne hender, steg for steg.')),
  remate='Du får det som PDF på e-post sammen med portrettet ditt.',
  cita='Gjør det for deg selv.<br>Men aller mest for dem som kommer etter deg.',
  mark='slutten på denne historien',
  pd='Denne gangen er det virkelig den siste siden, jeg lover. Vi legger det til portrettet ditt i den samme e-posten, uten at du må skrive inn kortet på nytt.',
  no='Nei takk, jeg vil gå til portrettet mitt'),
}

DS_RA_NO = {
 1: ('Vent. Ikke la pengene bestemme dette.', 'Renselsen 30. desember, midnattsritualet, brevet ditt til universet og nymånene i 2027. Snurr hjulet bare én gang og få det med rabatt.', 'Nei takk, jeg går videre uten ritualet'),
 2: ('Én sjanse til, vennen min.', 'Min måte å lese kort på, i telefonen din, når som helst, med 40 spørsmål fra Marta og lesningen av møtet. Snurr hjulet bare én gang.', 'Nei takk, jeg går videre uten assistenten'),
 3: ('Før du går videre: én snurr til.', 'De sju tegnene som viser seg når tvillingflammen din nærmer seg, og en test så du vet om det er ham. Snurr hjulet bare én gang.', 'Nei takk, jeg går videre uten tegnene'),
 4: ('Siste snurr, jeg lover.', 'Å kutte slektslinjen: det du har arvet fra kvinnene i familien din, hvordan det viser seg i kjærligheten i dag, og ritualet som gjør at det slutter med deg. Snurr hjulet bare én gang.', 'Nei takk, jeg vil gå til portrettet mitt'),
}

# Descripción para la IA de Impul (UP4: el PDF lo escribe la IA como en FR/IT/PL/PT/CS)
UP4_DESC = ('En praktisk og varm veiledning skrevet av Marta, tarotleser, for kvinner som gjentar den samme historien i kjærligheten som moren og bestemoren sin. '
            'Den har fire deler: 1) Det du har arvet: hvordan du tegner kjærlighetskartet til kvinnene i familien din (mor, bestemødre, tanter) og kjenner igjen mønsteret som gjentar seg. '
            '2) Hvordan det viser seg i kjærlighetslivet ditt i dag: konkrete tegn med et spørreskjema. 3) Det nøyaktige kuttpunktet: hvordan du finner stedet der historien gjentar seg, og setningen som avslutter den. '
            '4) Et ritual for å kutte slektslinjen hjemme, steg for steg, med et lys, en rød tråd og et brev, og hva du gjør de neste 21 dagene. '
            'Norsk bokmål, «du», kvinnelig leser, varm og symbolsk tone, uten løfter om garanterte resultater og uten medisinske råd.')
