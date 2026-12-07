# -*- coding: utf-8 -*-
"""PDF del OTO1 de Emergency Medicine: No Guesswork — Personalized 1-on-1 Assistant.
Lo que promete el VSL 1, uno a uno:
  1) el asistente privado 24/7: texto de activacion que se pega UNA vez en ChatGPT o Gemini (gratis)
  2) The 3 AM Case Prompts: 50 formatos de caso listos para completar
HTML + Chrome headless -> PDF (el contenido fluye con @page, sin alturas fijas).
Uso: python3 pp_em_pdf_asistente.py salida.pdf
"""
import html, os, subprocess, sys, tempfile

ACT = open('/Users/santiagoseara/Desktop/emergency-medicine/.pospagos-trabajo/operator/asistente-instrucciones.txt').read().strip()
ACT = ACT + "\n\nReply now only with: \"Ready. Tell me the case: age, sex, vitals, key labs, current drugs, and your question.\""

P = [
 ('The elderly patient on anticoagulants', [
  ('Fall and head injury on an anticoagulant', 'any fall in a patient on apixaban, rivaroxaban, dabigatran or warfarin', '[age], [sex], fell [how / when]. On [anticoagulant + dose], last dose [time]. GCS [x], vomiting [y/n], headache [y/n], amnesia [y/n]. INR [x if on warfarin]. Creatinine [x]. Do I need a CT, when, and do I reverse?', 'CT criteria, reversal agent and dose, and the observation plan.'),
  ('GI bleed on anticoagulation', 'melena or hematemesis on any anticoagulant or antiplatelet', '[age], [sex], [melena/hematemesis] since [time]. HR [x], BP [x], Hb [x] (baseline [x]). On [drugs]. Glasgow-Blatchford items: urea [x]. What first, transfuse when, reverse or not?', 'Transfusion threshold, reversal, PPI timing, when to call endoscopy.'),
  ('New AF in an elderly patient already anticoagulated', 'rapid AF in a patient who is already on an anticoagulant', '[age], [sex], AF at [rate], BP [x]. On [anticoagulant], adherence [y/n]. Onset [time]. Heart failure [y/n], EF [x]. Rate or rhythm, and which drug at which dose?', 'Stability check first, then rate control drug and dose.'),
  ('Warfarin with a high INR', 'INR above range, with or without bleeding', '[age], INR [x], bleeding [none/minor/major: where]. Indication for warfarin [x]. What dose of vitamin K, and do I need prothrombin complex?', 'Dose by INR band and bleeding severity.'),
  ('Starting anticoagulation for a new clot in the ED', 'new DVT or PE with normal or reduced kidney function', '[age], [weight] kg, [DVT/PE], creatinine clearance [x], platelets [x], bleeding risk [x]. Which anticoagulant and dose, and can they go home?', 'Drug and dose adjusted to kidney and weight, discharge criteria.'),
  ('Reversal before an urgent procedure', 'a patient on an anticoagulant who needs urgent surgery or a procedure', '[age], on [drug], last dose [time], creatinine [x]. Procedure [x] needed in [hours]. How do I reverse, and how long do I wait?', 'Specific reversal agent, dose and timing.'),
  ('Antiplatelet and head trauma', 'head injury on aspirin or clopidogrel', '[age], on [antiplatelet], head injury [mechanism], GCS [x]. CT [result]. Platelet transfusion or not, and observation time?', 'Evidence on platelets, observation and repeat CT criteria.'),
 ]),
 ('The renal patient', [
  ('Hyperkalemia with kidney failure', 'any potassium above 6 in a patient with CKD or AKI', '[age], K [x], ECG [changes], creatinine [x] (baseline [x]), urine output [x]. On [drugs, include digoxin, ACEi, spironolactone]. What first and what changes for this patient?', 'Calcium first if ECG changes, shift, removal, and dialysis criteria.'),
  ('Dialysis patient who missed a session', 'a patient on hemodialysis who skipped one or more sessions', '[age], last dialysis [date]. K [x], fluid overload [signs], SpO2 [x], BP [x]. What do I do until dialysis, and how urgent is it?', 'Temporizing measures and who to call now.'),
  ('Dose adjustment for kidney function', 'any drug you need to give in reduced kidney function', '[drug] for [indication], patient [age], [weight] kg, creatinine [x], eGFR [x]. Usual dose and adjusted dose, and anything to avoid?', 'Adjusted dose and the drugs to avoid in this eGFR band.'),
  ('Fluids in CKD and heart failure', 'a dehydrated or septic patient with kidney and heart disease', '[age], CKD stage [x], EF [x]. BP [x], lactate [x], lungs [x]. How much fluid, which fluid, at what rate, and when do I stop?', 'Small boluses with reassessment, the stop signals.'),
  ('Acute kidney injury: first hour', 'creatinine up from baseline', '[age], creatinine [x] from [baseline], urine [x], K [x], drugs [list, include NSAIDs, ACEi, metformin]. What do I check and stop first?', 'Pre/renal/post approach, nephrotoxins to stop, urgent dialysis criteria.'),
  ('Metformin and lactic acidosis', 'a patient on metformin with high lactate and kidney failure', '[age], on metformin [dose], lactate [x], pH [x], creatinine [x]. What is the plan and when is dialysis needed?', 'Supportive care and dialysis indications.'),
  ('Contrast in reduced kidney function', 'you need a contrast CT and the eGFR is low', '[age], eGFR [x], indication for CT [x]. Can I give contrast, and what precautions?', 'Risk versus benefit and the precautions that matter.'),
 ]),
 ('The pregnant patient', [
  ('Chest pain or breathlessness in pregnancy', 'any pregnant patient with chest pain or dyspnea', '[weeks] weeks pregnant, [symptoms], HR [x], SpO2 [x], BP [x], leg swelling [y/n]. What do I rule out first and which tests are safe?', 'PE and dissection first, safe imaging choices.'),
  ('Seizure in pregnancy', 'a seizure after 20 weeks or postpartum', '[weeks] weeks, seizure [duration], BP [x], proteinuria [x]. Magnesium dose and what else, in what order?', 'Magnesium loading and maintenance, BP control, delivery call.'),
  ('Abdominal pain in early pregnancy', 'pain or bleeding with a positive test', 'LMP [x], beta-hCG [x], pain [where], bleeding [amount], BP [x], HR [x]. Ultrasound [result if any]. Ectopic until proven otherwise?', 'Unstable ectopic actions, who to call, anti-D.'),
  ('Is this drug safe in pregnancy?', 'before you give any drug to a pregnant patient', '[weeks] weeks pregnant. I want to give [drug] for [indication]. Is it safe, and what is the alternative?', 'Safety by trimester and the safer alternative.'),
  ('Severe hypertension in pregnancy', 'BP 160/110 or higher in pregnancy or postpartum', '[weeks] weeks, BP [x] on two readings, symptoms [headache/vision/RUQ pain]. Which drug, dose and target?', 'First-line drug and dose, target, magnesium if indicated.'),
  ('Trauma in pregnancy', 'any injured pregnant patient', '[weeks] weeks, mechanism [x], vitals [x], abdominal pain [y/n], bleeding [y/n]. What is different in the primary survey?', 'Left tilt, fetal monitoring threshold, anti-D, who to call.'),
  ('Sepsis in pregnancy or postpartum', 'fever and signs of infection in pregnancy or after birth', '[weeks / days postpartum], temp [x], HR [x], BP [x], lactate [x], source [suspected]. Antibiotic and fluids?', 'Antibiotic choice safe in pregnancy and the escalation criteria.'),
 ]),
 ('Polypharmacy', [
  ('The patient on ten medications', 'an elderly patient with a long drug list and a new problem', '[age], presenting with [problem]. Drug list: [paste the list]. Could any drug be the cause, and what should I avoid giving?', 'Drug-caused presentations and dangerous interactions.'),
  ('Digoxin and something else', 'a patient on digoxin with arrhythmia, nausea, or kidney changes', '[age], on digoxin [dose], level [x if available], K [x], creatinine [x], ECG [x]. Toxicity? What do I do and what do I avoid?', 'Toxicity signs, potassium handling, digoxin antibody criteria.'),
  ('Lithium and a new problem', 'a patient on lithium with confusion, tremor or vomiting', '[age], lithium [dose], level [x], creatinine [x], symptoms [x]. Toxic? What now?', 'Fluids, stopping drugs, dialysis criteria.'),
  ('QT and the drug I want to give', 'before giving ondansetron, haloperidol, azithromycin and similar', 'QTc [x], K [x], Mg [x], drugs [list]. Can I give [drug], and what is the alternative?', 'QT risk, correction of electrolytes, safer options.'),
  ('Serotonin syndrome or something else', 'agitation, fever and clonus on serotonergic drugs', '[age], drugs [list], temp [x], clonus [y/n], rigidity [y/n]. Serotonin syndrome or NMS, and what do I give?', 'Distinguishing features and first treatment.'),
  ('Delirium caused by drugs', 'new confusion in an older patient', '[age], new confusion since [time]. Drugs [list]. Vitals [x], glucose [x], sodium [x]. What do I check, stop and give?', 'Reversible causes first, drugs to stop, safe sedation if needed.'),
  ('Insulin and steroids together', 'a diabetic patient who now needs steroids', '[age], type [1/2], on [regimen], starting [steroid + dose]. How do I adjust and monitor glucose?', 'Adjustment rule and monitoring schedule.'),
 ]),
 ('Two problems at once', [
  ('Sepsis with heart failure', 'septic shock in a patient with low ejection fraction', '[age], EF [x], BP [x], lactate [x], lungs [x], source [x]. How much fluid, when vasopressors, which antibiotic?', 'Smaller boluses, early norepinephrine, antibiotic in the first hour.'),
  ('DKA with kidney injury', 'ketoacidosis plus a rising creatinine', 'Glucose [x], pH [x], bicarbonate [x], K [x], creatinine [x], weight [x] kg. Fluids and insulin, what changes because of the kidneys?', 'Potassium before insulin, fluid rate adjusted, monitoring.'),
  ('COPD with pneumonia', 'an exacerbation with a new infiltrate', '[age], SpO2 [x] on [O2], pH [x], pCO2 [x], CURB-65 items [x]. Oxygen target, antibiotic, steroids, NIV?', 'Target 88-92, NIV criteria, antibiotic choice.'),
  ('Chest pain and anemia', 'chest pain with a low hemoglobin', '[age], Hb [x], troponin [x], ECG [x], bleeding source [suspected]. Antiplatelets or not? Transfuse?', 'Type 2 MI thinking, transfusion threshold, no reflex antiplatelets.'),
  ('Stroke on an anticoagulant', 'stroke symptoms in a patient on an anticoagulant', 'Onset [time], NIHSS [x], on [drug], last dose [time], glucose [x], BP [x]. Thrombolysis possible? What do I tell the stroke team?', 'Contraindication check and the call script.'),
  ('Hyponatremia in a patient with heart failure', 'low sodium with fluid overload', 'Na [x], symptoms [x], volume status [x], drugs [diuretics etc]. How fast can I correct and with what?', 'Correction ceiling of 8-10 in 24 h and fluid restriction.'),
  ('Alcohol withdrawal with a seizure', 'withdrawal in a patient who also seized', 'Last drink [time], seizure [type/duration], CIWA [x], glucose [x], sodium [x]. Benzodiazepine dose and thiamine?', 'Benzodiazepine dosing, thiamine before glucose, observation.'),
 ]),
 ('Calls and handoffs', [
  ('SBAR call to the attending', 'any time you need to call your senior', 'Write a 30-second SBAR for this patient: [age, sex, problem, vitals, what I did, what I need from the attending].', 'Short, ordered, ending with a clear ask.'),
  ('ICU referral', 'a patient who may need intensive care', 'Write the ICU referral call: [age], [problem], vitals [x], what I gave [x], response [x]. Why ICU now?', 'The criteria stated in numbers.'),
  ('Transfer to another hospital', 'you need to send a patient elsewhere', 'Write the transfer call and the checklist before the ambulance leaves for: [patient summary].', 'Stabilization checklist and documentation.'),
  ('Handoff at 7 AM', 'end of a night shift', 'Turn my notes into a handoff list ordered by priority: [paste patients, problems, pending results].', 'Sickest first, pending items and the if-then plan.'),
  ('Calling the surgeon', 'acute abdomen or trauma that needs surgery', 'Write the call to surgery: [age], [findings], labs [x], imaging [x], what I gave [x].', 'Findings first, the ask at the end.'),
  ('Talking to the family', 'bad news or a sudden deterioration', 'Help me say, in plain words, what is happening to [patient summary] and what comes next.', 'Plain, honest, short sentences.'),
  ('Documenting a difficult decision', 'discharge against advice or a high-risk discharge', 'Write the note for: [situation, what was explained, patient capacity, safety-net advice].', 'What to record so the note protects the patient and you.'),
 ]),
 ('Doubts about doses', [
  ('Dilution and infusion rate', 'any infusion you need to set up', '[drug], dose [x] for a patient of [weight] kg. Which dilution, in what volume, and at how many ml/h?', 'Dilution, volume and the ml/h, checked step by step.'),
  ('Loading dose by weight', 'a drug with a weight-based loading dose', '[drug], patient [weight] kg, kidney [eGFR], indication [x]. Loading dose and maintenance?', 'Dose by weight with the maximum dose.'),
  ('Converting mg/kg/min to ml/h', 'vasopressors and continuous infusions', '[drug], concentration [x] mg in [y] ml, target dose [x] mcg/kg/min, weight [x] kg. What ml/h?', 'The calculation shown, so you can check it.'),
  ('Analgesia in the frail elderly', 'pain control in an older or frail patient', '[age], [weight] kg, eGFR [x], pain [where, score]. Which analgesic, dose and what to avoid?', 'Start low, avoid the risky drugs in kidney failure.'),
  ('Sedation for a procedure', 'procedural sedation in the ED', '[age], [weight] kg, ASA [x], procedure [x], airway [concerns]. Which drug and dose, and what do I prepare?', 'Drug choice, dose and the safety checklist.'),
  ('Antibiotic by source', 'first antibiotic dose in the ED', 'Suspected source [x], allergies [x], eGFR [x], recent hospital stay [y/n]. Which empirical antibiotic and dose?', 'Empirical choice and dose adjusted for kidney.'),
  ('Electrolyte replacement', 'low potassium, magnesium or phosphate', '[electrolyte] [value], ECG [x], kidney [eGFR], IV or oral? Dose and rate?', 'Safe maximum rates and monitoring.'),
  ('Is this dose right?', 'any time you want a second check before giving a drug', 'I am about to give [drug] [dose] [route] to a patient of [age], [weight] kg, eGFR [x], for [indication]. Is anything wrong?', 'A clear yes or no, and why.'),
 ]),
]

def e(s): return html.escape(s)

def build():
    n = 0; secs = []
    for titulo, items in P:
        cards = []
        for (t, cuando, tpl, mirar) in items:
            n += 1
            cards.append(f'<div class="card"><div class="num">{n:02d}</div><h3>{e(t)}</h3><p class="when"><b>Use it when:</b> {e(cuando)}</p><div class="tpl">{e(tpl)}</div><p class="look"><b>Look for:</b> {e(mirar)}</p></div>')
        secs.append(f'<section class="grp"><h2>{e(titulo)}</h2>{"".join(cards)}</section>')
    assert n == 50, n
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:16mm 15mm}}
body{{font-family:Poppins,sans-serif;color:#13252b;font-size:10.5pt;line-height:1.55;margin:0}}
.cover{{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(160deg,#174047,#0d1d22);color:#fff;border-radius:14px;padding:22mm;break-after:page}}
.cover .b{{font-weight:700;letter-spacing:.12em;font-size:9pt;color:#9ff0de}}
.cover h1{{font-size:34pt;line-height:1.1;margin:10mm 0 6mm}}
.cover p{{color:#b9d4d0;font-size:12pt;max-width:130mm}}
h2{{font-size:17pt;margin:0 0 4mm;color:#0b5f63}}
.page{{break-after:page}}
.box{{background:#f4f8f7;border:1px solid #bfe9df;border-radius:10px;padding:5mm 6mm;margin:4mm 0}}
.act{{font-family:Menlo,monospace;font-size:8.2pt;line-height:1.45;white-space:pre-wrap;background:#0d1d22;color:#e3f4f0;border-radius:10px;padding:6mm;margin:3mm 0}}
ol li{{margin-bottom:2mm}}
.grp{{break-before:page}}
.card{{border:1px solid #d5ebe7;border-radius:10px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid;position:relative}}
.card .num{{position:absolute;right:5mm;top:3.5mm;font-weight:800;color:#5fe3c8;font-size:13pt}}
.card h3{{margin:0 0 1.5mm;font-size:11.5pt;padding-right:12mm}}
.when,.look{{margin:1mm 0;font-size:9.5pt;color:#3c5257}}
.tpl{{background:#f4f8f7;border-left:3px solid #5fe3c8;padding:2.5mm 3.5mm;margin:2mm 0;font-size:9.8pt}}
.warn{{color:#c2412a;font-weight:600}}
</style></head><body>
<div class="cover"><div class="b">EMERGENCY MEDICINE: NO GUESSWORK</div><h1>Personalized<br>1-on-1 Assistant</h1>
<p>Your senior on call, 24/7, on your phone. Plus The 3 AM Case Prompts: 50 ready-made case formats for the patients the cards can't cover alone.</p></div>

<div class="page"><h2>Part 1 &middot; Activate your assistant (2 minutes, once)</h2>
<ol>
<li>Open <b>ChatGPT</b> (chatgpt.com) or <b>Gemini</b> (gemini.google.com) on your phone. The free versions work.</li>
<li>Start a new chat and paste the full activation text from the next page. Send it.</li>
<li>It replies <i>"Ready. Tell me the case..."</i>. That chat is now your assistant.</li>
<li>Rename the chat "Senior on call" and pin it, or add it to your home screen, so it's one tap away on shift.</li>
<li>From then on, write the case the way you'd say it to your attending. If you ever open a new chat, paste the activation text again first.</li>
</ol>
<div class="box"><b>What it answers, every time, in this order:</b>
<ol><li>What to do first, and why.</li><li>What changes for this patient: kidneys, weight, pregnancy, anticoagulants, allergies, current drugs.</li><li>What not to do.</li><li>When it stops being yours: the exact criteria to call.</li><li>The call: a 30-second SBAR, ready to read.</li></ol></div>
<div class="box"><b>Worked example.</b> You write: <i>"72, female, potassium 6.4, on digoxin and apixaban, creatinine doubled since last month. ECG: peaked T waves. What first?"</i><br>
A good answer starts with protecting the heart, explains what the digoxin changes, adjusts for the kidneys, says what not to do, gives you the threshold to call nephrology or the ICU, and writes the call.</div>
<div class="box"><b>The 5 data points that change the answer.</b> Always include, if you have them: weight, kidney function (creatinine/eGFR), pregnancy, anticoagulation, allergies.</div>
<p class="warn">It does not replace your judgment or your hospital protocol, and it does not sign anything. Check every dose against your local formulary. Never paste names, record numbers or anything that identifies the patient.</p>
</div>

<div class="page"><h2>Your activation text</h2><p>Copy everything inside the dark box, exactly as it is.</p>
<div class="act">{e(ACT)}</div></div>

<div class="page"><h2>Part 2 &middot; The 3 AM Case Prompts</h2>
<p>Fifty case formats for the patients who mix several cards at once. Copy the template, replace every <b>[bracket]</b> with your numbers, and paste it into your assistant chat.</p>
<div class="box"><b>Before you ask</b><br>&#9744; Age, sex, weight &nbsp; &#9744; Vitals &nbsp; &#9744; Key labs with baseline &nbsp; &#9744; Kidney function &nbsp; &#9744; Current drugs and doses &nbsp; &#9744; Allergies &nbsp; &#9744; Pregnancy &nbsp; &#9744; What you already gave &nbsp; &#9744; Your exact question</div>
<p>Groups: the elderly patient on anticoagulants &middot; the renal patient &middot; the pregnant patient &middot; polypharmacy &middot; two problems at once &middot; calls and handoffs &middot; doubts about doses.</p></div>
{''.join(secs)}
<p style="margin-top:8mm;font-size:9pt;color:#5a6a70">Emergency Medicine: No Guesswork is a reference for healthcare professionals. It does not replace clinical judgment or your institution's protocols.</p>
</body></html>"""

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1])
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/908233039757/scratchpad')
    h = os.path.join(tmp, 'a.html'); open(h, 'w').write(build())
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))
