# pasa las 8 TSL de Retrato del Amor AR a Lectura del Alma Gemela: otro producto y sin género (la compran mujeres y varones)
import os,re,html,shutil
D=os.path.dirname(os.path.abspath(__file__)); O='/Users/santiagoseara/PrepCourse-Henry/.subida/lag/paginas'; os.makedirs(O,exist_ok=True)
R=[l.split(' => ') for l in '''Retrato del Amor</b> => Lectura del Alma Gemela</b>
Retrato del amor &middot; => Lectura del Alma Gemela &middot;
Tu retrato ya es tuyo. => Tu lectura ya es tuya.
Ahora tenés su cara. Pero va a llegar un día en que dudes. => Ahora tenés sus iniciales. Pero va a llegar un día en que dudes.
Tu retrato y tus regalos ya son tuyos => Tu lectura y tus regalos ya son tuyos
Se lo doy solo a quien ya tiene su retrato. => Se lo doy solo a quien ya tiene su lectura.
Para cuando lo conozcas, cuando te escriba y cuando se aleje. => Para cuando se conozcan, cuando te escriba y cuando se aleje.
<b>Lo conocés</b> => <b>Se conocen</b>
conocés a alguien y no sabés si es él. => conocés a alguien y no sabés si es la persona.
La amiga te dice lo que querés escuchar => Tus amigos te dicen lo que querés escuchar
Una respuesta apurada, un mensaje de más, un silencio de menos, y el que era se va. => Una respuesta apurada, un mensaje de más, un silencio de menos, y quien era se va.
Las preguntas para vos, no para él. => Las preguntas para vos, no para la otra persona.
Adivinar sola te gasta el corazón. => Adivinar a ciegas te gasta el corazón.
te quedás despierta dándole vueltas, o le preguntás a la amiga que te dice lo que querés escuchar. => te quedás en vela dándole vueltas, o le preguntás a alguien que te dice lo que querés escuchar.
si seguís adivinando sola o si tenés a quién preguntarle => si seguís adivinando a ciegas o si tenés a quién preguntarle
Ya tenés su cara. Eso ya es un montón. => Ya tenés sus iniciales. Eso ya es un montón.
alguien que sigue apareciendo en tus pensamientos: mientras eso siga ahí, él está en camino pero da vueltas. => alguien que sigue apareciendo en tus pensamientos: mientras eso siga ahí, tu persona está en camino pero da vueltas.
la vela para que él te encuentre => la vela para que te encuentre
con tu retrato al lado => con tu lectura al lado
Ya tenés su cara. Pero la llama gemela casi nunca llega como te la imaginás. => Ya tenés sus iniciales. Pero la llama gemela casi nunca llega como te la imaginás.
Muchas mujeres lo dejan pasar sin darse cuenta => Mucha gente la deja pasar sin darse cuenta
Tener su cara no alcanza: hay que reconocerlo. => Tener sus iniciales no alcanza: hay que reconocer las señales.
el test para saber si es él. => el test para saber si es tu persona.
Tu primera semana con él => La primera semana
Sabés que es él => Sabés que es
A veces llega callado, medio frío, y parece uno más. Te lo cruzás en la fila del banco => A veces llega en silencio, con cierta distancia, y parece una persona más. Se cruzan en la fila del banco
lo tratás como a cualquiera y se va. => la tratás como a cualquiera y se va.
Saberlas es la diferencia entre reconocerlo y dejarlo pasar => Saberlas es la diferencia entre reconocer a tu persona y dejarla pasar
Las anoté como se las explico a las chicas que vienen a mi mesa => Las anoté como se las explico a quienes vienen a mi mesa
para no asustarlo y un test para cuando dudes si es él o es otro más. => para no apurar nada y un test para cuando dudes si es tu persona.
Qué hacer y qué no, para no asustarlo. => Qué hacer y qué no, para no apurar nada.
Para saber si es él o es otro más. => Para saber si es tu persona.
Tener su cara te dice quién es. => Las iniciales te dicen quién es.
Cuando aparezca, lo mirás a los ojos y lo sabés. Y sabés qué hacer la primera semana para no asustarlo. => Cuando aparezca, se miran a los ojos y lo sabés. Y sabés qué hacer la primera semana para no apurar nada.
Cuando aparezca, llega callado y medio frío, lo tratás como a cualquiera, y se va. => Cuando aparezca, llega en silencio, la tratás como a cualquiera, y se va.
si lo reconocés a tiempo o lo dejás pasar. => si la reconocés a tiempo o la dejás pasar.
La pregunta que más me hacen las mujeres que reciben su retrato es esta: => La pregunta que más me hacen quienes reciben su lectura es esta:
Lo que vivió tu mamá no tiene por qué ser tu historia. => Lo que vivió tu familia no tiene por qué ser tu historia.
El mapa amoroso de las mujeres de tu familia y el ritual => El mapa amoroso de tu familia y el ritual
las mujeres de tu familia</ => tu familia</
el hombre que se fue, el que nunca la eligió, quedarse sola, criar a los chicos, cargar con todo. => alguien que se fue, alguien que nunca eligió, criar a los hijos, cargar con todo.
baja por la sangre, de madre a hija. Así te llegó a vos. Tu retrato te muestra al hombre. => baja por la sangre, de generación en generación. Así te llegó a vos. Tu lectura te muestra a tu persona.
Cómo trazar el mapa amoroso de las mujeres de tu familia. => Cómo trazar el mapa amoroso de tu familia.
La carta para tu hija o tu sobrina. => La carta para quienes vienen después.
Pero sobre todo por las que vienen después. => Pero sobre todo por quienes vienen después.
Y cuando él aparezca, lo recibís sin repetir lo que vivió tu mamá. => Y cuando tu persona aparezca, la recibís sin repetir lo que vivió tu familia.
Entrás igual a tu retrato, pero la historia de las mujeres de tu familia sigue esperando su turno. => Entrás igual a tu lectura, pero la historia de tu familia sigue esperando su turno.
llevame a mi retrato => llevame a mi lectura
No adivines sola. => No adivines a ciegas.
para que el año que viene él te encuentre. => para que el año que viene tu persona te encuentre.
reconocerlo cuando aparezca</b>, y no dejarlo pasar => reconocer a tu persona cuando aparezca</b>, y no dejarla pasar
Es que lo que vivieron las mujeres de tu familia termine en vos => Es que lo que vivió tu familia termine en vos'''.split('\n')]
us=[0]*len(R)
flex=lambda a:re.compile(r'(?:</?(?:b|em|i|strong|span)[^>]*>)*'.join(re.escape(c) if c!=' ' else r'\s' for c in re.split(r'( )',a) if c))
for f in ['UP1','UP2','UP3','UP4','DS1','DS2','DS3','DS4']:
    s=open(D+'/../retrato-del-amor/'+f+'.html').read()
    for i,(a,b) in enumerate(R):
        if a in s: s=s.replace(a,b); us[i]+=1
        elif flex(a).search(s): s=flex(a).sub(lambda m:b,s); us[i]+=1
    open(D+'/'+f+'.html','w').write(s); shutil.copy(D+'/'+f+'.html',O)
    t=html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(style|script).*?</\1>','',s,flags=re.S))); print(f,len(s),[m for m in re.findall(r'.{25}(?:retrato|\bél\b|\bsola\b|mujer|su cara|\blo (?:conoc|mir|trat)|hombre|amiga|chicas|mamá).{25}',t,flags=re.I)])
print('sin usar:',[R[i][0] for i,u in enumerate(us) if not u])
