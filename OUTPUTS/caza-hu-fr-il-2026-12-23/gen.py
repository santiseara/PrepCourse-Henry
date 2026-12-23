HU="impultienda|azonnali hozzáférés|lelki társ|töltsd ki a tesztet|előző élet|kortizol|e-mailben|hasi zsír|mellékjövedelem|rituálé|ingyenes teszt|tobozmirigy|bőség|tarot|fogyás|harmadik szem|digitális útmutató|otthonról|kvíz|vágusz ideg|karma|visszaszerezni".split('|')
FR="impultienda|accès immédiat|faites le test|âme sœur|rituel|perdre du ventre|revenu complémentaire|glande pinéale|quiz gratuit|cortisol|abondance|récupérer votre ex|troisième œil|nerf vague|paiement unique|lignée|médium|prière|depuis chez vous|ménopause|guide pdf|vies antérieures".split('|')
IL="impultienda|גישה מיידית|הנשמה התאומה|מדריך דיגיטלי|עשו את המבחן|לרדת במשקל|הכנסה נוספת|גלגול קודם|שאלון קצר|תשלום חד פעמי|קורטיזול|טארוט|העין השלישית|ישירות למייל|ספר דיגיטלי|מניפסטציה|שפע|האקס|עצב הוואגוס|ענו על השאלון|בלוטת האצטרובל|מהבית".split('|')
with open('frases.tsv','w') as f:
  for i in range(22):
    for p,L in(('HU',HU),('FR',FR),('IL',IL)): f.write(f"{p}{i:02d}\t{p}\tvideo\te\t{L[i]}\n")
