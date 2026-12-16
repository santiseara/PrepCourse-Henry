// 16/12/2026 — 4.º upsell (El Corte de Linaje) para Retrato FR / IT / PL / NL.
// UP4 y DS4 se arman sobre el HTML en vivo de UP3 y DS3 de cada tienda. Textos: clon de RA_EN[3] (tsl_textos.py).
// up3pd: frase que se saca del P. D. de UP3 ("es la última pantalla"); no3/ds3h1: textos de UP3/DS3 que ahora siguen a UP4.
window.UP4 = {
'le-portrait-de-l-amour': {
  titulo: 'La Coupure de Lignée ✂️✨', corto: 'La Coupure de Lignée',
  desc: 'Un guide pratique et chaleureux, écrit par Martine, tarologue, pour les femmes qui répètent en amour la même histoire que leur mère et leur grand-mère. Il contient quatre parties : 1) Ce qui est descendu jusqu’à toi : comment tracer la carte amoureuse des femmes de ta famille (mère, grand-mères, tantes) et reconnaître le schéma qui se répète. 2) Comment ça se voit aujourd’hui dans ta vie amoureuse : les signes concrets, avec un questionnaire. 3) Le point exact de la coupure : comment trouver l’endroit où l’histoire se répète et la phrase qui la ferme. 4) Le rituel de coupure à faire à la maison, pas à pas, avec une bougie, un fil rouge et une lettre, puis quoi faire les 21 jours suivants. Tutoiement, ton doux et symbolique, sans promesse de résultat garanti ni conseil médical.',
  up3pd: 'C’est le dernier écran, promis. ', no3: 'Non merci, je continue sans les signes', ds3h1: 'Avant de continuer : encore un tour.',
  carga: 'Enregistrement de ta commande…',
  relato: ['Regarde ta mère. Regarde ta grand-mère.', 'Vois si elles n’ont pas vécu la même chose que toi en amour.', 'Ce n’est pas pareil : <em>c’est la même histoire</em>.'],
  bajada: 'C’est ce qui fait que cette histoire s’arrête avec toi.',
  icono: '✂️', small: 'Ce qui est descendu par ton sang',
  linea: [['Derrière toi', 'Ce qui n’a jamais été fermé'], ['Aujourd’hui', 'Comment ça se voit en amour'], ['La coupure', 'Ça s’arrête avec toi']],
  campos: [['Ce qui est descendu jusqu’à toi', 'du côté de {ta mère} : {l’homme qui s’en va}'], ['Où ça se coupe', 'au {point exact}, avec {un rituel à la maison}']],
  frases: ['Ta carte de lignée t’attend…', 'Avec le point exact de la coupure…', 'Il ne reste qu’à l’ajouter.'],
  arg: ['L’homme qui est parti. Celui qui ne l’a jamais choisie. Rester seule, élever les enfants, tout porter. En amour, ce qui n’est pas fermé passe par le sang, de mère en fille. C’est comme ça que c’est arrivé jusqu’à toi.', 'Ton portrait te montre l’homme. <b>Mais ce qui est déjà dans ton sang continue quand même son chemin</b>, si personne ne le coupe.'],
  si: 'Oui, je veux que ça s’arrête avec moi',
  inc: [['Ce qui est descendu jusqu’à toi', 'Comment tracer la carte amoureuse des femmes de ta famille.'], ['Comment ça se voit aujourd’hui', 'Les signes dans ta vie amoureuse, maintenant.'], ['Le point exact de la coupure', 'Où l’histoire se répète, pour la fermer là.'], ['Le rituel à faire à la maison', 'Pour la fermer de tes propres mains, pas à pas.']],
  remate: 'Tu le reçois en PDF par e-mail, avec ton portrait.',
  cita: 'Fais-le pour toi.<br>Mais surtout pour celles qui viendront après toi.', mark: 'que ça s’arrête avec toi',
  pd: 'Cette fois, c’est vraiment le dernier écran. Il s’ajoute à ton portrait dans le même e-mail, sans ressaisir ta carte.',
  no: 'Non merci, aller à mon portrait',
  dsh1: 'Le dernier tour, promis.', dslead: 'La Coupure de Lignée : ce qui est descendu des femmes de ta famille, comment ça se voit en amour aujourd’hui, et le rituel pour que ça s’arrête avec toi. Fais tourner la roue une fois.'
},
'il-ritratto-dell-amore': {
  titulo: 'Il Taglio del Lignaggio', corto: 'Il Taglio del Lignaggio',
  desc: 'Una guida pratica e affettuosa, scritta da Marta, cartomante, per le donne che in amore ripetono la stessa storia della madre e della nonna. Contiene quattro parti: 1) Ciò che è arrivato fino a te: come tracciare la mappa amorosa delle donne della tua famiglia (madre, nonne, zie) e riconoscere lo schema che si ripete. 2) Come si vede oggi nella tua vita amorosa: i segnali concreti, con un questionario. 3) Il punto esatto del taglio: come trovare dove la storia si ripete e la frase che la chiude. 4) Il rituale del taglio da fare in casa, passo dopo passo, con una candela, un filo rosso e una lettera, e cosa fare nei 21 giorni successivi. Dare del tu, tono dolce e simbolico, senza promesse di risultati garantiti né consigli medici.',
  up3pd: 'È l’ultima schermata, promesso. ', no3: 'No grazie, continuo senza i segnali', ds3h1: 'Prima di continuare: ancora un giro.',
  carga: 'Sto salvando il tuo ordine…',
  relato: ['Guarda tua madre. Guarda tua nonna.', 'Guarda se in amore non hanno vissuto la stessa cosa che hai vissuto tu.', 'Non è simile: <em>è la stessa storia</em>.'],
  bajada: 'È ciò che fa finire questa storia con te.',
  icono: '✂️', small: 'Ciò che è arrivato dal tuo sangue',
  linea: [['Dietro di te', 'Ciò che non si è mai chiuso'], ['Oggi', 'Come si vede in amore'], ['Il taglio', 'Finisce con te']],
  campos: [['Ciò che è arrivato fino a te', 'dal lato di {tua madre}: {l’uomo che se ne va}'], ['Dove si taglia', 'nel {punto esatto}, con {un rituale in casa}']],
  frases: ['La mappa del tuo lignaggio ti aspetta…', 'Con il punto esatto del taglio…', 'Manca solo aggiungerla.'],
  arg: ['L’uomo che se n’è andato. Quello che non l’ha mai scelta. Restare sola, crescere i figli, reggere tutto. In amore, ciò che non si chiude passa dal sangue, di madre in figlia. Così è arrivato fino a te.', 'Il tuo ritratto ti mostra l’uomo. <b>Ma ciò che è già nel tuo sangue va avanti lo stesso</b>, se nessuno lo taglia.'],
  si: 'Sì, voglio che finisca con me',
  inc: [['Ciò che è arrivato fino a te', 'Come tracciare la mappa amorosa delle donne della tua famiglia.'], ['Come si vede oggi', 'I segnali nella tua vita amorosa, adesso.'], ['Il punto esatto del taglio', 'Dove la storia si ripete, per chiuderla lì.'], ['Il rituale da fare in casa', 'Per chiuderla con le tue mani, passo dopo passo.']],
  remate: 'Lo ricevi in PDF per e-mail, insieme al tuo ritratto.',
  cita: 'Fallo per te.<br>Ma soprattutto per quelle che verranno dopo di te.', mark: 'far finire tutto questo con te',
  pd: 'Questa volta è davvero l’ultima schermata. Si aggiunge al tuo ritratto nella stessa e-mail, senza reinserire la carta.',
  no: 'No grazie, vai al mio ritratto',
  dsh1: 'L’ultimo giro, promesso.', dslead: 'Il Taglio del Lignaggio: ciò che è arrivato dalle donne della tua famiglia, come si vede oggi in amore e il rituale perché finisca con te. Gira la ruota una volta.'
},
'portret-milosci': {
  titulo: 'Odcięcie Rodowego Wzorca', corto: 'Odcięcie Rodowego Wzorca',
  desc: 'Praktyczny i ciepły przewodnik napisany przez Martę, tarocistkę, dla kobiet, które w miłości powtarzają tę samą historię co ich matka i babcia. Zawiera cztery części: 1) Co przeszło na ciebie: jak narysować miłosną mapę kobiet w rodzinie (matka, babcie, ciotki) i rozpoznać wzorzec, który się powtarza. 2) Jak widać to dziś w twoim życiu uczuciowym: konkretne znaki i kwestionariusz. 3) Dokładne miejsce odcięcia: jak znaleźć punkt, w którym historia się powtarza, i zdanie, które ją zamyka. 4) Rytuał odcięcia do zrobienia w domu, krok po kroku, ze świecą, czerwoną nitką i listem, oraz co robić przez kolejne 21 dni. Zwracaj się na „ty”, ton łagodny i symboliczny, bez obietnic gwarantowanych rezultatów i bez porad medycznych.',
  up3pd: 'To już ostatni ekran, obiecuję. ', no3: 'Nie, dziękuję, idę dalej bez znaków', ds3h1: 'Zanim pójdziesz dalej: jeszcze jeden obrót.',
  carga: 'Zapisujemy twoje zamówienie…',
  relato: ['Spójrz na swoją mamę. Spójrz na babcię.', 'Zobacz, czy w miłości nie przeżyły tego samego co ty.', 'To nie jest podobne: <em>to ta sama historia</em>.'],
  bajada: 'Dzięki temu ta historia skończy się na tobie.',
  icono: '✂️', small: 'Co przeszło z krwią',
  linea: [['Za tobą', 'To, czego nikt nie zamknął'], ['Dziś', 'Jak widać to w miłości'], ['Odcięcie', 'Kończy się na tobie']],
  campos: [['Co przeszło na ciebie', 'ze strony {twojej mamy}: {mężczyzna, który odchodzi}'], ['Gdzie się to odcina', 'w {dokładnym miejscu}, z {domowym rytuałem}']],
  frases: ['Mapa twojego rodu już czeka…', 'Z dokładnym miejscem odcięcia…', 'Wystarczy ją dodać.'],
  arg: ['Mężczyzna, który odszedł. Ten, który nigdy jej nie wybrał. Zostać samą, wychować dzieci, wszystko unieść. W miłości to, co niezamknięte, przechodzi z krwią, z matki na córkę. Tak dotarło i do ciebie.', 'Twój portret pokazuje ci mężczyznę. <b>Ale to, co już masz we krwi, i tak idzie dalej</b>, jeśli nikt tego nie odetnie.'],
  si: 'Tak, chcę, żeby to skończyło się na mnie',
  inc: [['Co przeszło na ciebie', 'Jak narysować miłosną mapę kobiet w twojej rodzinie.'], ['Jak widać to dziś', 'Znaki w twoim życiu uczuciowym, teraz.'], ['Dokładne miejsce odcięcia', 'Gdzie historia się powtarza, żeby zamknąć ją właśnie tam.'], ['Rytuał do zrobienia w domu', 'Żeby zamknąć ją własnymi rękami, krok po kroku.']],
  remate: 'Dostajesz PDF na e-mail, razem ze swoim portretem.',
  cita: 'Zrób to dla siebie.<br>Ale przede wszystkim dla tych, które przyjdą po tobie.', mark: 'zakończyć to na tobie',
  pd: 'Tym razem to naprawdę ostatni ekran. Dodajemy to do twojego portretu w tym samym e-mailu, bez ponownego podawania karty.',
  no: 'Nie, dziękuję, przejdź do mojego portretu',
  dsh1: 'Ostatni obrót, obiecuję.', dslead: 'Odcięcie Rodowego Wzorca: co przeszło na ciebie od kobiet w rodzinie, jak widać to dziś w miłości i rytuał, żeby skończyło się na tobie. Zakręć kołem jeden raz.'
},
'liefdesportret': {
  titulo: 'De Breuk in de Bloedlijn ✂️✨', corto: 'De Breuk in de Bloedlijn',
  desc: 'Een praktische en warme gids, geschreven door Marta, kaartlegster, voor vrouwen die in de liefde hetzelfde verhaal herhalen als hun moeder en grootmoeder. De gids heeft vier delen: 1) Wat bij jou terechtkwam: hoe je de liefdeskaart van de vrouwen in je familie tekent (moeder, oma’s, tantes) en het patroon herkent dat zich herhaalt. 2) Hoe je het vandaag ziet in je liefdesleven: de concrete tekenen, met een vragenlijst. 3) Het precieze punt van de breuk: hoe je vindt waar het verhaal zich herhaalt, en de zin die het afsluit. 4) Het ritueel van de breuk om thuis te doen, stap voor stap, met een kaars, een rode draad en een brief, en wat je de 21 dagen daarna doet. Spreek de lezer aan met je, zachte en symbolische toon, zonder garanties op resultaat en zonder medisch advies.',
  up3pd: 'Dit is het laatste scherm, beloofd. ', no3: 'Nee bedankt, ik ga verder zonder de tekenen', ds3h1: 'Voor je verdergaat: nog één draai.',
  carga: 'Je bestelling wordt opgeslagen…',
  relato: ['Kijk naar je moeder. Kijk naar je oma.', 'Kijk of zij in de liefde niet hetzelfde hebben meegemaakt als jij.', 'Het lijkt er niet op: <em>het is hetzelfde verhaal</em>.'],
  bajada: 'Dit is wat dat verhaal bij jou laat eindigen.',
  icono: '✂️', small: 'Wat via je bloed is doorgegeven',
  linea: [['Achter je', 'Wat nooit is afgesloten'], ['Vandaag', 'Hoe je het ziet in de liefde'], ['De breuk', 'Het eindigt bij jou']],
  campos: [['Wat bij jou terechtkwam', 'van de kant van {je moeder}: {de man die vertrekt}'], ['Waar het breekt', 'op {het precieze punt}, met {een ritueel thuis}']],
  frases: ['De kaart van je bloedlijn ligt klaar…', 'Met het precieze punt van de breuk…', 'Je hoeft het alleen nog toe te voegen.'],
  arg: ['De man die vertrok. De man die nooit voor haar koos. Alleen achterblijven, de kinderen opvoeden, alles dragen. In de liefde gaat wat niet is afgesloten door via het bloed, van moeder op dochter. Zo kwam het bij jou terecht.', 'Je portret laat je de man zien. <b>Maar wat al in je bloed zit, gaat gewoon door</b>, als niemand het doorbreekt.'],
  si: 'Ja, ik wil dat het bij mij eindigt',
  inc: [['Wat bij jou terechtkwam', 'Hoe je de liefdeskaart van de vrouwen in je familie tekent.'], ['Hoe je het vandaag ziet', 'De tekenen in je liefdesleven, nu.'], ['Het precieze punt van de breuk', 'Waar het verhaal zich herhaalt, om het daar af te sluiten.'], ['Het ritueel om thuis te doen', 'Om het met je eigen handen af te sluiten, stap voor stap.']],
  remate: 'Je ontvangt het als pdf per e-mail, samen met je portret.',
  cita: 'Doe het voor jezelf.<br>Maar vooral voor de vrouwen die na je komen.', mark: 'het bij jou laten eindigen',
  pd: 'Deze keer is het echt het laatste scherm. Het komt bij je portret in dezelfde e-mail, zonder je kaartgegevens opnieuw in te vullen.',
  no: 'Nee bedankt, ga naar mijn portret',
  dsh1: 'De laatste draai, beloofd.', dslead: 'De Breuk in de Bloedlijn: wat je meekreeg van de vrouwen in je familie, hoe je het vandaag ziet in de liefde, en het ritueel om het bij jou te laten eindigen. Draai één keer aan het rad.'
}};
(function () {
  const una = (h, re, fn) => { const m = h.match(re); if (!m) throw 'no encontré ' + re; return h.replace(re, (...a) => fn(a)); };
  const O = t => t.replace(/\{(.*?)\}/g, '<span class="oculto">$1</span>');
  window.upNuevo = (h, d) => {           // h = UP3 en vivo -> UP4
    h = una(h, /(<div class="carga"><\/div><p>)[\s\S]*?(<\/p>)/, a => a[1] + d.carga + a[2]);
    h = una(h, /(id="tsl-relato">)[\s\S]*?(<\/div>)/, a => a[1] + d.relato.map(x => `<p>${x}</p>`).join('') + a[2]);
    h = una(h, /(<p class="bajada fade">)[\s\S]*?(<\/p>)/, a => a[1] + d.bajada + a[2]);
    h = una(h, /(<span class="icono"[^>]*>)[\s\S]*?(<\/span><div><small>)[\s\S]*?(<\/small><b>)[\s\S]*?(<\/b>)/, a => a[1] + d.icono + a[2] + d.small + a[3] + d.corto + a[4]);
    h = una(h, /(<div class="linea">)[\s\S]*?(<\/div>\s*)(?=<div class="campo">)/, a => a[1] + d.linea.map(x => `<div><i></i>${x[0]}<small>${x[1]}</small></div>`).join('') + a[2]);
    h = una(h, /<div class="campo">[\s\S]*?(<p class="candado">)/, a => d.campos.map(x => `<div class="campo"><small>${x[0]}</small><span>${O(x[1])}</span></div>`).join('\n') + '\n' + a[1]);
    h = una(h, /(<section class="texto fade">)<p>(?!<)[\s\S]*?(<\/section>)/, a => a[1] + d.arg.map(x => `<p>${x}</p>`).join('') + a[2]);
    h = h.replace(/(<button type="button" class="btn" data-pp-accept[^>]*>)[\s\S]*?(<\/button>)/g, (m, a, b) => a + d.si + b);
    h = una(h, /(<div class="abre">)[\s\S]*?(<div class="todo">)[\s\S]*?(<\/div>)/, a => a[1] + d.inc.map(x => `<div><h3>${x[0]}</h3><p>${x[1]}</p></div>`).join('') + a[2] + d.remate + a[3]);
    h = una(h, /(<p class="cita">)[\s\S]*?(<\/p>)/, a => a[1] + d.cita + a[2]);
    h = una(h, /(<span class="mark">)[\s\S]*?(<\/span>)/, a => a[1] + d.mark + a[2]);
    h = una(h, /(<div class="pd fade"><b>[^<]*<\/b> — )[\s\S]*?(<\/div>)/, a => a[1] + d.pd + a[2]);
    h = una(h, /(<button type="button" class="no"[^>]*>)[\s\S]*?(<\/button>)/, a => a[1] + d.no + a[2]);
    h = una(h, /var frases=\[[\s\S]*?\], el=/, () => 'var frases=' + JSON.stringify(d.frases) + ', el=');
    return h;
  };
  window.dsNuevo = (h, d) => {           // h = DS3 en vivo -> DS4
    h = h.replace(/emp-(w|spin|res|cta)3\b/g, 'emp-$14').replace('var N = 3', 'var N = 4').replace(/__empDs3/g, '__empDs4');
    h = una(h, /<h1>[\s\S]*?<\/h1>/, () => `<h1>${d.dsh1}</h1>`);
    h = una(h, /<p class="lead">[\s\S]*?<\/p>/, () => `<p class="lead">${d.dslead}</p>`);
    h = una(h, /(<button class="no"[^>]*>)[\s\S]*?(<\/button>)/, a => a[1] + d.no + a[2]);
    return h;
  };
  window.up3Fix = (h, d) => { if (!h.includes(d.up3pd)) throw 'P.D. UP3'; h = h.replace(d.up3pd, ''); return una(h, /(<button type="button" class="no"[^>]*>)[\s\S]*?(<\/button>)/, a => a[1] + d.no3 + a[2]); };
  window.ds3Fix = (h, d) => { h = una(h, /<h1>[\s\S]*?<\/h1>/, () => `<h1>${d.ds3h1}</h1>`); return una(h, /(<button class="no"[^>]*>)[\s\S]*?(<\/button>)/, a => a[1] + d.no3 + a[2]); };
})();
