import json,os
A={}
A['v1']=("Orus","""Würdest du dich trauen zu sehen, wer du vor diesem Leben warst? Ich habe mich getraut, und mir blieb die Spucke weg.

Ich spürte, dass sich in meinem Leben etwas ständig wiederholt, und lange wusste ich nicht, was. Immer dasselbe. Der Vertrag fast unterschrieben, der Kunde gab mir schon die Hand, und einen Tag vorher war er weg. Danach habe ich eine Woche lang überlegt, was ich falsch gemacht habe, und nie etwas gefunden.

Mein Schwiegersohn hat seinen Test gemacht und redete von nichts anderem mehr. Er hat so lange gedrängt, bis ich den Test der früheren Leben gemacht habe, nur damit er mich in Ruhe lässt.

Du gibst deinen Namen und dein Geburtsdatum ein, und der Test zeigt dir, wer du in einem anderen Leben warst. Da stand, wer ich war, und ich war sprachlos. Ich saß zehn Minuten mit dem Handy in der Hand da, ohne ein Wort. Ich habe es niemandem gezeigt.

Danach hat sich etwas in mir gelöst. Ich dachte immer, ich tauge nicht dazu, eine Firma zu führen, und dieser Gedanke ist langsam verschwunden. Ich wache nicht mehr um vier Uhr morgens auf und rechne im Kopf Rechnungen durch. Hätte ich das bloß mit dreißig gemacht. Mit dreißig.

Heute stelle ich mir eine Frage, über die ich früher gelacht habe. Wer warst du vor diesem Leben? Und was aus jenem Leben wiederholst du heute, ohne es überhaupt zu wissen?

Wenn du so misstrauisch bist wie ich damals, umso besser. Mach ihn und zieh deine eigenen Schlüsse. Er ist hinter dem Button „Mehr dazu“, gleich hier unten. Er heißt Test der früheren Leben, dauert eine Minute und kostet nichts. Am Ende erscheint die Person, die du vor diesem Leben warst.

Mach ihn heute, bevor die nächste Sache wieder im letzten Moment platzt. Und dann sagst du mir, ob er dich genauso beeindruckt hat wie mich.""")
A['v2']=("Leda","""Und wenn ich dir sage, dass man herausfinden kann, wer du vor diesem Leben warst?

Nachdem ich so viele Jahre dieselben Geschichten gehört habe, habe ich eines verstanden. Die Menschen kommen müde zu mir und verstehen nicht, warum ihr Leben immer an derselben Stelle stockt. Und sie suchen die Antwort überall, nur nicht dort, wo sie sein könnte.

Denn fast niemand hält inne und fragt sich: Und wer war ich vor diesem Leben?

Es gibt einen Weg, das herauszufinden. Dein Name und dein Geburtsdatum genügen. Tippe auf „Mehr dazu“, gleich hier unten. Das kostet nichts und dauert nicht einmal eine Minute. Er heißt Test der früheren Leben.

Schieb es nicht auf irgendwann.""")
V3=[("S","Wir alle kommen mit unserem Krafttier zur Welt: Wolf, Adler, Eule, Bär. Und dein ganzes Leben lang weißt du nicht, welches deins ist und was es tut."),
("S","Meine Freundin dachte, es liegt am Alter. Dann, es liegt am Arbeitsmarkt. Am Ende glaubte sie, es liegt an ihr selbst. Und es war nichts davon."),
("S","Jeder geht mit seinem Tier durchs Leben. Einer ist Eule, der andere Falke, der dritte Wolf. Und dieses Tier öffnet dir entweder den Weg, oder es versperrt ihn dir."),
("E","Und ihr Tier?"),
("S","Ihr hat es den Weg nie geöffnet. Sie ging in Rente, sie ging wieder arbeiten, und sie hat nie erfahren, welches es war."),
("E","Und die ganze Zeit hat sie sich selbst Vorwürfe gemacht. Völlig umsonst. Dabei verrät es schon das Geburtsdatum. Wer uns gerade zuhört, kann der seins nachsehen?"),
("S","Ja, du kannst es sofort herausfinden. Willst du wissen, welches deins ist und ob es dir den Weg öffnet oder versperrt? Tippe auf „Mehr dazu“, gleich hier unten, und mach den Krafttier-Test. Er kostet nichts und dauert nicht einmal eine Minute. Bevor noch ein Jahr vergeht und du dich das wieder fragst. Tippe hier.")]
A['v3s']=("Leda","\n\n".join(t for q,t in V3 if q=="S")); A['v3e']=("Orus","\n\n".join(t for q,t in V3 if q=="E"))
B="""Ein früheres Leben hat mir erklärt, warum eine bestimmte Person aus meiner Familie und ich uns nie verstehen.

Hör zu. Es gibt jemanden, der mir sehr nahesteht, ich sage nicht, wer, nur dass wir uns an allen Feiertagen sehen. So war es mein ganzes Leben lang. Auf der Fahrt habe ich mir vorgesagt, was ich sagen werde. Ich fuhr mit dem festen Vorsatz hin, freundlich zu sein, und nach zehn Minuten haben wir uns schon gestritten. Ich ging mit einem schweren Herzen und fuhr nach Hause und schwor mir, dass es das letzte Mal war.

Ich hatte schon alles versucht. Ich habe Briefe geschrieben, ich war in Therapie. Dann wurde ich müde und habe mich einfach zurückgezogen. {P} hat schon gar nicht mehr gefragt. {p} sah mein Gesicht an der Tür und wusste alles.

Meine Schwägerin fand mich im Bad, weinend, auf einem Geburtstag. Am nächsten Tag rief sie an und schickte mir den Test der früheren Leben. Er fragt nach deinem Namen und dem Tag, an dem du geboren bist, und zeigt dir, wer du in einem anderen Leben warst.

Ich habe ihn gemacht, und da stand etwas über mich, von dem ich dachte, dass nur ich es weiß. Ich kann nicht gut erklären, was sich verändert hat. Ich weiß, dass ich jetzt mit dieser Person in einem Raum sein kann, ohne die Minuten zu zählen.

Und jetzt die Frage an dich. Wer warst du vor diesem Leben? Und was aus jenem Leben wiederholt sich noch immer in deinem?

Ich tue für dich, was meine Schwägerin für mich getan hat. Tippe auf „Mehr dazu“, gleich hier unten. Der Test der früheren Leben kostet nichts und dauert höchstens eine Minute. Du erfährst, wer du in dem Leben vor diesem warst.

Mach ihn vor den nächsten Feiertagen, damit du schon mit dem Wissen hinfährst. Tippe hier und tu es für dich. Und sei es nur, damit du aufhörst zu denken, dass mit dir etwas nicht stimmt."""
A['v4']=("Leda",B.replace('{P}','Mein Mann').replace('{p}','Er')); A['v6']=("Orus",B.replace('{P}','Meine Frau').replace('{p}','Sie'))
A['v5']=("Leda","""Ich war krank vor Neid auf meine Nachbarin. Dieser Neid hat mich innerlich aufgefressen, bis ich erfuhr, dass sie sich genauso abmühte wie ich. Und was ihr geholfen hat, alles zu verstehen, kam aus einem früheren Leben.

Ich sah, wie gut es bei ihr lief, und es nagte an mir, weil ich dachte, dass sie es immer leicht hatte. Aber so war es überhaupt nicht. Sie mühte sich genauso ab wie ich. Das Geld lief ihr davon, und alles stockte an derselben Stelle.

Eines Tages erzählte sie mir, dass sie den Test der früheren Leben gemacht hat. Und sie sagte etwas, das mir nie mehr aus dem Kopf ging: Da habe sie verstanden, dass das, was sich wiederholte, nicht sie war. Sie trug es schon lange in sich.

Heute lebt sie unbeschwert, und ich stehe immer noch an derselben Stelle. Weißt du, was ich gemacht habe? Ich habe aufgehört zuzusehen, wie sie unbeschwert lebt, und beschlossen, dasselbe zu tun wie sie.

Tippe auf „Mehr dazu“, gleich hier unten. Das ist der Test der früheren Leben, er kostet nichts. In nicht einmal einer Minute zeigt er dir, wer du in einem früheren Leben warst.

Mach es wie sie, bevor noch ein Jahr mit derselben Frage vergeht. Und dann sagst du mir, ob er dich genauso beeindruckt hat wie sie.""")
if __name__=='__main__':
    os.makedirs('voz/web',exist_ok=True)
    for k,(v,t) in A.items(): open(f'voz/{k}.txt','w').write(t); print(k,v,len(t.split()))
    json.dump(V3,open('voz/v3_turnos.json','w'),ensure_ascii=False)
