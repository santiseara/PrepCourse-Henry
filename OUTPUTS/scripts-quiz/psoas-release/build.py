import base64,os,re,sys
B=os.path.expanduser('~/Desktop/psoas-release/'); S=os.path.dirname(os.path.abspath(__file__))
src=open(S+'/src.html',encoding='utf8').read()
css=src[src.index('<style>'):src.index('</style>')+8]
fonts=re.search(r'<link href="https://fonts.*?</noscript>',src,re.S).group(0)
def img(n): return 'data:image/webp;base64,'+base64.b64encode(open(B+f'imagenes/{n}.webp','rb').read()).decode()
css=css.replace('</style>','''.pr-lp .ico{flex:0 0 40px;width:40px;height:40px;border-radius:50%;background:#fde9df;display:flex;align-items:center;justify-content:center;font-size:20px}
.pr-lp .bono-txt{min-width:0}
.pr-lp .oscuro .tarjeta .lista li{border-color:var(--linea)}
.pr-lp .leccion span{min-width:80px}
</style>''')
li=lambda a:'\n'.join(f'   <li>{x}</li>' for x in a)
cards=[("🪑","The desk day","You stand up after hours at your desk and your lower back grabs. You walk it off, sit back down, and it starts all over again."),
("🌅","The slow morning","Your hips feel locked the second you get out of bed. The first ten minutes are stiff little steps to the bathroom, and you tell yourself it's just age."),
("🧘‍♀️","The endless stretcher","Lunges, foam roller, YouTube routines. It loosens up for an hour, then it's tight again, and nobody has explained why."),
("🤱","After the baby","One side feels heavy and your glute seems asleep. You got used to it because everyone told you that was normal."),
("🌙","The night waker","You turn over and the ache wakes you up. You move the pillow, switch sides, and look at the clock again."),
("🚗","The long sitter","Car rides, dinners, movies. You spend the whole time shifting in your seat, looking for a position that doesn't bother you.")]
pains=["A deep ache in your lower back that never fully goes away","Hips that feel locked and heavy every morning","Standing up after sitting pulls on your back","Glutes that feel “asleep” no matter how much you train","Thighs and pelvis that stay tight no matter how much you stretch","A deep pull in your hip you can't quite pinpoint","Discomfort that travels down your leg after sitting too long","A dull ache in your hip and glute that makes sitting unbearable","Posture that collapses no matter how often you fix it","Waking up stiff, as if your body aged overnight"]
bens=["Ease the tension that pulls toward your leg, right where it starts","Free your pelvis and work toward your full range of motion","Wake up your glutes and feel them working again","Decompress your lower back with targeted myofascial release","Release the piriformis, the glute muscle that tugs on your leg","Work on your fascia and the mobility stretching never reached","Improve your posture from the inside: spine, pelvis and hips aligned","Break the cycle of tension your body has been stuck in","Get through your day without bracing for the next twinge","Walk, sit and train with confidence again"]
steps=[("First, you map your tension","You start with simple self-checks to see where your psoas is tight and how it pulls on your hips, pelvis and lower back. No guessing: just clarity on what your body needs."),
("You release and decompress","You learn to let go of the deep tension in your hip flexors, with myofascial pressure points and gentle movements that break the cycle of tension."),
("You get your fascia moving","You work on the mobility stretching never reached, with fascial release techniques for the tissue that keeps your psoas locked. No pain, no forcing."),
("You unlock your pelvis and glutes","You retrain your pelvis and glutes with specific activations. Less compression, better alignment, and hips that feel free again."),
("You decompress your lower back and piriformis","You release the muscles that tug on your lower back and leg. You work the piriformis, iliacus and psoas together: the complete chain, not just one piece."),
("You bring it into your life","You walk, sit, work and train without bracing. You carry your new mobility through your whole day, and you keep it.")]
why=["<b>Built for practice</b>, not theory. Every technique is there for the moments when stretching and the foam roller weren't enough.","<b>It works the whole chain, not just your back</b>: hip flexors, fascia, pelvis, glutes and piriformis in one complete method.","<b>Myofascial release points</b>: a precise self-massage tool most people were never taught.","<b>Just 15 minutes a day</b>: realistic, gentle and designed for women who are tired of living with the ache.","<b>No clinic, no appointments, no hourly fees</b>: just you, your floor and 15 minutes.","<b>Your body isn't broken</b>: this guide doesn't teach you to put up with the tension. It teaches you to release the muscle behind it."]
les=[("INTRO","The muscle nobody told you about.","What the psoas is, why stretching isn't enough, and your 3 starting tests."),
("LESSON 1","Diaphragm and psoas.","How shallow breathing and a tight diaphragm keep your psoas locked."),
("LESSON 2","Sacrum mobility.","The bone that makes your psoas overwork when it stops moving."),
("LESSON 3","Releasing the hip extensors.","Glute bridges that take the load off your psoas."),
("LESSON 4","Your hips as your foundation.","The Mermaid exercise to get your rotation back."),
("LESSON 5","Pelvis and hips in full motion.","Strength, flexibility and mobility in balance."),
("LESSON 6","Relax and activate your pelvic floor.","First you let go, then you activate."),
("LESSON 7","Releasing the piriformis.","The glute muscle that tugs on your leg."),
("LESSON 8","Lower back relief.","Giving your lower back some space."),
("LESSON 9","Advanced hips I.","The therapeutic squat."),
("LESSON 10","Advanced hips II.","Lunge with rotation and supported pigeon."),
("LESSON 11","Stretch and open your hips.","The 12-minute sequence to hold on to your progress."),
("WRAP-UP","Bring it into your life.","How to sit, walk, sleep and maintain your results.")]
bon=[("21-Day Psoas Release Plan","What to do each day: week 1 you open your hips, week 2 you decompress your back, week 3 you move like yourself again."),
("Release Point Map","The 8 self-massage points with a ball and foam roller, area by area, plus 4 ready-made circuits."),
("Express Routines for Office &amp; Car","5 routines of 3 to 5 minutes, sitting or standing, to break up the tension of long hours in a chair."),
("Morning &amp; Night Routine","7 minutes in bed to wake up without stiffness, and 8 to fall asleep with looser hips."),
("Complete PDF Guide (13 Lessons)","All 13 lessons in one PDF, so you can keep it handy, print it or read it offline.")]
inc=["Psoas Release: the 13-lesson guide"]+[b[0] for b in bon]+["Lifetime access","30-day guarantee"]
faq=[("Who is it for?","Any adult woman who wants to work on her hip and lower back mobility at home. If you have an injury, recent surgery or severe pain, or if you're pregnant, check with your doctor or physical therapist first."),
("How long do I have access?","For life. Do it whenever you want, at your own pace."),
("When can I start?","Right away. As soon as you pay, you get an email with access to the guide and the bonuses."),
("How do I get the guide?","By email: you receive access to the app with guided videos and the PDF guide. Open them on your phone or computer, or print the guide."),
("How do I pay?","By credit or debit card, or any of the payment methods shown at checkout. It's a one-time payment of US$17.90, with no monthly fees."),
("Can I give it as a gift?","Yes. At checkout, enter the email address of the person who will receive it, and the access goes straight to them."),
("What if I don't like it?","You have a 30-day guarantee. If it isn't what you expected, reply to your access email and we'll refund you in full, no questions asked."),
("Do I need any equipment?","A mat or blanket, a firm cushion and a tennis ball. A resistance band or a Pilates ball is nice to have, but not necessary.")]
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Psoas Release · Release your psoas and hips at home</title>
{fonts}
{css}
</head>
<body style="margin:0">
<div class="pr-lp">

<!-- 1. PROMISE -->
<section class="hero">
 <div class="wrap">
  <div class="marca">PSOAS <span>RELEASE</span></div>
  <h1 class="promesa">You tried physical therapy. You stretched for years. And the ache keeps coming back. It's not your fault: <b>in just 15 minutes a day</b>, on your living room floor, you can ease the tension in your hips, free your pelvis and move freely again.</h1>
  <div class="hero-img"><img src="{img('hero')}" fetchpriority="high" decoding="async" width="780" height="438" alt="Woman seated in butterfly pose with the psoas muscle highlighted"></div>
  <p>Psoas Release is a step-by-step myofascial release method that targets your psoas right where it gets stuck: lower back, hips, glutes and thighs.</p>
 </div>
</section>

<!-- 2. PAINS -->
<section>
 <div class="wrap">
  <div class="centro"><span class="etq">Your ache isn't "normal"</span></div>
  <h2>Maybe nobody ever looked in the right place.</h2>
  <p class="centro"><b>Does any of this sound familiar?</b></p>
  <ul class="lista x">
{li(pains)}
  </ul>
  <p>Your body isn't broken. When your psoas is tight and shortened, it locks your hips and pelvis, and regular stretching often isn't enough. Psoas Release goes right there.</p>
 </div>
</section>

<!-- 3. WHAT'S INCLUDED -->
<section class="blanco">
 <div class="wrap">
  <div class="centro"><span class="etq">What's inside</span></div>
  <h2>13 step-by-step lessons, yours for life</h2>
  <ul class="lista">
   <li><b>App with guided videos</b> for every exercise, so you can follow along on your phone</li>
   <li><b>13 lessons</b> with every exercise explained step by step: reps, common mistakes and what you should feel</li>
   <li><b>Lifetime access</b>: on your phone, on your computer or printed</li>
   <li><b>5 free bonuses</b> with the 21-day plan, the release point map, express routines and the complete PDF guide</li>
  </ul>
 </div>
</section>

<!-- 4. BENEFITS -->
<section class="oscuro">
 <div class="wrap">
  <h2>Finally feel what it's like to move <span class="acento">without the ache running your life</span></h2>
  <p class="centro">In just 15 minutes a day, Psoas Release helps you:</p>
  <ul class="lista">
{li(bens)}
  </ul>
  <p class="centro">Your body isn't the enemy. A locked psoas is. And now you have a method to work on all of it.</p>
 </div>
</section>

<!-- 5. HOW IT WORKS -->
<section>
 <div class="wrap">
  <div class="centro"><span class="etq">The method</span></div>
  <h2>How will Psoas Release work for you?</h2>
{chr(10).join(f'  <div class="caja"><div class="num">{i}</div><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(steps,1))}
 </div>
</section>

<!-- 6. WHY THIS METHOD -->
<section class="blanco">
 <div class="wrap">
  <h2>Other programs stretch the muscle. <span class="acento">This one releases it.</span></h2>
  <ul class="lista">
{li(why)}
  </ul>
 </div>
</section>

<!-- 7. LESSONS -->
<section>
 <div class="wrap">
  <div class="centro"><span class="etq">Lesson plan</span></div>
  <h2>The 13 lessons</h2>
{chr(10).join(f'  <div class="leccion"><span>{a}</span><p><b>{b}</b> {c}</p></div>' for a,b,c in les)}
 </div>
</section>

<!-- 8. BONUSES -->
<section class="blanco">
 <div class="wrap">
  <div class="centro"><span class="etq">Included with your order today</span></div>
  <h2>Get 5 free bonuses</h2>
  <div class="bonos">
{chr(10).join(f'   <div class="bono"><img class="tapa-img" src="{img(f"bonus{i}")}" loading="lazy" decoding="async" width="104" height="130" alt="Bonus {i}: {a}"><div class="bono-txt"><span class="n">BONUS {i}</span><span class="gratis">FREE</span><b>{a}</b><p>{b}</p></div></div>' for i,(a,b) in enumerate(bon,1))}
  </div>
  <p class="centro" style="margin-top:16px"><b>All 5 are included with your guide.</b></p>
 </div>
</section>

<!-- 9. OFFER -->
<section class="oscuro" id="oferta">
 <div class="wrap">
  <h2>Start releasing your psoas today</h2>
  <div class="mock"><img src="{img('bundle')}" loading="lazy" decoding="async" width="1600" height="900" alt="Psoas Release: the app with videos, the 13-lesson guide and 5 bonuses"></div>
  <div class="tarjeta">
   <div class="lanz">Special launch offer</div>
   <div class="unico">One-time payment · No monthly fees · Yours for life</div>
   <div><span class="antes">US$179.00</span><span class="off">-90%</span></div>
   <div class="precio">US$17.90</div>
   <div class="tiempo">⏳ For a limited time</div>
   <div class="ahorro">You save US$161.10</div>
   <ul class="lista">
{li(inc)}
   </ul>
   <a class="btn" href="/checkout">Get my access</a>
   <div class="sellos"><span>🔒 Secure payment</span><span>📩 Instant access by email</span><span>🛡️ 30-day guarantee</span></div>
  </div>
 </div>
</section>

<!-- 10. GUARANTEE -->
<section class="blanco">
 <div class="wrap">
  <div class="garantia"><div class="escudo">30<small>DAYS</small></div><div><h3>Your money back</h3><p>If the guide isn't what you expected, write to us within 30 days of your purchase and we'll refund 100%, no questions asked.</p></div></div>
 </div>
</section>

<!-- 11. CAROUSEL. Same slot and design as the original testimonials.
     To use REAL reviews, replace each card with:
     <div class="testi"><div class="testi-top"><img src="PHOTO" width="46" height="46" alt="NAME"><div><b>NAME</b><span class="estrellas">★★★★★</span></div></div><p>REVIEW</p></div> -->
<section id="testimonios" class="testis-sec">
 <div class="wrap">
  <div class="centro"><span class="etq">Made for real days</span></div>
  <h2>Which one sounds like you?</h2>
  <div class="testis">
{chr(10).join(f'   <div class="testi"><div class="testi-top"><div class="ico">{e}</div><div><b>{a}</b></div></div><p>{b}</p></div>' for e,a,b in cards)}
  </div>
  <div class="desliza">← Swipe to see more →</div>
 </div>
</section>

<!-- 12. ACCESS -->
<section>
 <div class="wrap">
  <h2>Pay once and start right away</h2>
  <div class="caja"><div class="num">1</div><p>Tap "Get my access", enter your email and go to a secure payment page.</p></div>
  <div class="caja"><div class="num">2</div><p>Complete your payment and instantly get an email with access to the guide and the 5 bonuses.</p></div>
  <div class="caja"><div class="num">3</div><p>Open it on your phone or computer, or print it, and start with the intro lesson today.</p></div>
 </div>
</section>

<!-- 13. FAQ -->
<section class="blanco">
 <div class="wrap">
  <h2>Frequently asked questions</h2>
{chr(10).join(f'  <details><summary>{a}</summary><p>{b}</p></details>' for a,b in faq)}
 </div>
</section>

<!-- 14. CLOSE -->
<section class="oscuro">
 <div class="wrap centro">
  <h2>Your body isn't the enemy. <span class="acento">A locked psoas is.</span></h2>
  <p>15 minutes a day, at home, with a step-by-step method. Start today.</p>
  <a class="btn" href="#oferta">I want to start today</a>
 </div>
</section>

<div class="pie">Psoas Release · This content is educational and for general wellness. It does not replace advice from a healthcare professional. Results vary from person to person.</div>
</div>
</body>
</html>
'''
open(B+'landing/psoas-release-en.html','w',encoding='utf8').write(html)
print(len(html.encode())//1024,'KB')
