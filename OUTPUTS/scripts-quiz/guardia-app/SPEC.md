# Guardia app: content spec (English master, then translated to ~16 languages)

Product: "Emergency Medicine: No Guesswork". Paid quick reference for DOCTORS covering adult ED shifts alone.
Sales promise that the content must fulfil literally: "You already know what the patient has. Open the protocol and the
order is there: what to order first; which drug, what dose, by which route, in what dilution and at what rate; in what
sequence; the common mistakes in red; when to call or transfer; checklist before leaving the room. One page each."

## Hard rules
1. ADULT doses. Real, current, mainstream guideline values (AHA/ACC, ERC, ESC, GINA, GOLD, SSC, ADA, IDSA, ESO/AHA stroke, NICE, WHO,
   ACOG/RCOG, EAST/ATLS, standard toxicology). Never invent a number. If guidelines differ, give the mainstream
   range. If a value is not firmly established, or you are not certain, verify it with WebSearch or leave it out and say "per local protocol".
2. Every drug line has: drug + dose + unit + route. Add dilution and rate/duration when it is given IV by infusion or slowly.
   Check units twice: mg vs mcg (write "mcg", never µg), per min vs per h, per kg vs total, mmol vs mEq, 1 mg/ml vs 0.1 mg/ml epinephrine.
   Give maximum dose when weight-based and a cap exists.
3. Generic names available worldwide. Use US generic names ("Epinephrine", "Norepinephrine", "Albuterol", "Acetaminophen"); translations will use the INN.
   When first choice is not sold everywhere (labetalol, urapidil, diltiazem IV, 4F-PCC, idarucizumab, tenecteplase...) give an alternative.
4. Telegraphic, bedside style. One card = one phone screen or one printed page: about 130-210 words in total. No filler, no theory, no marketing.
5. Plain text only inside strings: no HTML, no markdown, no double braces. Use "·" to separate drug and dose, "→" for consequences, real symbols ≥ ≤ –.
   Decimal point in English. No em dashes.
6. Glucose in mg/dL with mmol/L in brackets; creatinine likewise if used. Potassium etc. in mEq/L (= mmol/L). Temperature °C.
7. Universal: no country-specific phone numbers, laws or billing.
8. Strings must be self-contained (they are translated one by one).

## CARD schema (one JSON array per file, valid JSON, UTF-8)
{"id":"047","sp":"electro","t":"Hyperkalemia","s":"Potassium ≥ 6 mEq/L or ECG changes","sev":"high",
 "k":[["≥ 6 mEq/L","serum potassium"],["Peaked T waves","first sign"],["Wide QRS","already urgent"]],
 "ask":["12-lead ECG, do not wait for the lab","Electrolytes and blood gas","Urea, creatinine, glucose"],
 "pearl":"Calcium does not lower potassium: it stabilizes the myocardium while the other drugs work.",
 "steps":[{"h":"Protect the heart","d":["Calcium gluconate 10% · 10-30 ml IV"],"n":"Over 5-10 min. Repeat after 5 min if ECG changes persist."},
          {"h":"Shift K⁺ into the cells","d":["Regular insulin · 10 units IV","Glucose · 25 g IV","Albuterol nebulized · 10-20 mg"],"n":"..."}],
 "warn":["Digoxin: ..."],"call":["ECG does not normalize, anuria or dialysis patient → ICU and nephrology"],
 "out":["Repeat ECG","K⁺ at 1-2 h","Hourly glucose for 6 h"],"kw":["high potassium","weakness","peaked T","dialysis"],
 "ref":"UKKA 2023, ERC 2021"}
- sev: "max" (minutes), "high", "mod". k: exactly 3 pairs [big short fact ≤ 16 chars, caption ≤ 32 chars].
- ask: 3-5. steps: 3-6 in the exact order they are given; h is an action or a condition ("Unstable?"); d 0-4 drug/intervention pills; n optional short.
- warn: 3-4 real, frequent, dangerous mistakes. call: 1-3 concrete criteria → who. out: 3-4 checks. kw: 3-8 symptoms/synonyms for search.
- ref: the guideline(s) it follows, name + year, only ones that really exist.
- "ecg" optional, cardiology and electrolytes only: array of up to 3 [label, type]; type in: normal, peakedT, wideQRS, af, flutter, svt, vt, vf, torsades, stemi, stdep, avb3, brady, wpw.

## BONUS 1 · drugs.json: 150 drugs (exactly 150, ids d001..d150)
{"id":"d001","n":"Epinephrine","alt":"Adrenaline","c":"resus","amp":"1 mg/1 ml (1 mg/ml) ampoule","use":"Cardiac arrest, anaphylaxis, shock",
 "dose":["Cardiac arrest: 1 mg IV every 3-5 min","Anaphylaxis: 0.5 mg IM, repeat every 5 min"],"dil":"Infusion: 4 mg in 250 ml glucose 5% (16 mcg/ml)","rate":"0.05-1 mcg/kg/min","max":"","warn":"..."}
c in: resus, cardio, airway (sedation/RSI/NMB), pain, neuro (incl. psychiatry), resp, infect, endo (incl. electrolytes/fluids), gi, antidote, blood (anticoag/lytics/hemostasis), ob.
dil: what to dilute in and final volume, or "Undiluted" / "Oral" / "Ready to use". rate: infusion speed or push duration, or "" if oral. max: max dose. Always fill dose, dil, amp, warn.
## INFUSIONS · infusions.json: about 24 pumps for the calculator (numbers, not strings)
{"id":"i01","n":"Norepinephrine","mg":8,"ml":250,"base":"mcg/kg/min","min":0.05,"max":1,"start":0.1,"step":0.01,"dil":"8 mg in 250 ml glucose 5%","note":"..."}
base in: mcg/kg/min, mcg/min, mg/kg/h, mg/h, mcg/kg/h, units/h, units/kg/h, units/min, g/h, mg/min. "mg" = total amount of drug in the bag expressed in the mass unit of base
(mg when base is in mcg or mg; units when base is in units; g when g/h) → add "amtUnit":"mg"|"units"|"g".
## BONUS 2 · scores.json: exactly 40, interactive
{"id":"s01","n":"CURB-65","cat":"pneumo","use":"Pneumonia: home or hospital","items":[{"t":"Confusion","o":[["No",0],["Yes",1]]},...],
 "res":[[0,1,"Low risk","Treat at home"],[2,2,"Intermediate","..."],[3,5,"High","..."]],"note":"","ref":"Lim 2003"}
All as sum of options (o: list of [label, points]); res covers every possible total [min,max,label,action] with no gaps. cat = one of the 14 sp keys.
If a tool is a rule not a sum (e.g. Ottawa ankle, Canadian CT head, PERC, NEXUS) code each criterion as Yes=1 and use res 0 / ≥1. Must include Glasgow, CURB-65, Wells PE, Wells DVT, PERC, HEART,
 CHA2DS2-VASc, HAS-BLED, NIHSS, qSOFA, SOFA, NEWS2, Glasgow-Blatchford, Canadian CT head, Canadian C-spine, NEXUS, Ottawa ankle, Ottawa knee, Alvarado, Ranson or BISAP, CIWA-Ar, ABCD2, Hunt-Hess, San Francisco/Canadian syncope, PESI simplified, TIMI, Killip, Child-Pugh, RASS, CAM-ICU or 4AT, Shock index band, LRINEC, STOP-type airway (LEMON), Centor, FOUR or AVPU, Revised trauma, Tokyo cholecystitis...
## BONUS 3 · sheets.json: exactly 30 order sheets + discharge letters, ready to copy
{"id":"h01","t":"Chest pain, low risk","sp":"cardio","orders":["Diet: ...","Monitoring: ...","IV access: ...","Drug 1 · dose · route · every ___","Labs: ...","Call me if: ..."],
 "discharge":["Diagnosis: ...","What was done: ...","Treatment at home: ...","Come back immediately if: ...","Follow-up: ... in ___ days"],"card":"001"}
orders 7-10 lines, complete with real doses; discharge 5-7 lines, the last ones in plain patient language. Use ___ for blanks.
## BONUS 4 · nosend.json: exactly 25 presentations that look mild and are not
{"id":"n01","t":"Epigastric pain in a diabetic","looks":"Gastritis","is":"Inferior myocardial infarction","ask":["..."],"req":["..."],"rule":["Do not discharge until: ..."],"card":"002"}
ask 3-5, req 3-4, rule 2-4. card = id of the related protocol in index.txt.
