# -*- coding: utf-8 -*-
"""Las 60 cards del Pediatric Emergency Dose System. Dosis segun PALS / APLS / NICE / ERC publicadas.
Cada card: t, vol, rec, first, give, no, pearl, call."""
CARDS = []
def C(vol, t, rec, first, give, no, pearl, call):
    CARDS.append(dict(vol=vol, t=t, rec=rec, first=first, give=give, no=no, pearl=pearl, call=call))

A = 'Vol. 1 · Airway and breathing'
C(A, 'Croup', ['Barking cough, hoarse voice, inspiratory stridor', 'Usually 6 months to 3 years, after a cold, worse at night'],
  ['Severity: stridor at rest? recessions? agitation or lethargy? SpO2', 'Keep the child on the parent\'s lap, calm'],
  ['Dexamethasone 0.15 mg/kg PO (mild) up to 0.6 mg/kg (max 16 mg) if moderate-severe', 'Stridor at rest or distress: nebulized adrenaline 1:1000, 0.5 ml/kg (max 5 ml)', 'Oxygen if SpO2 < 92%', 'Observe at least 2-4 h after nebulized adrenaline (rebound)'],
  ['Do not examine the throat with a tongue depressor if the child looks toxic', 'Do not upset the child (blood tests, cannula) unless needed'],
  'Steroid for every croup, even mild: it cuts return visits. Adrenaline buys time, it does not cure.',
  ['Stridor at rest after 2 doses of adrenaline', 'Lethargy, cyanosis, or SpO2 < 92% on oxygen', 'Toxic look or high fever: think bacterial tracheitis'])
C(A, 'Bronchiolitis', ['Under 2 years (peak under 6 months), coryza then cough, crackles and/or wheeze', 'Poor feeding, apneas in the very young'],
  ['SpO2, respiratory rate, recessions, feeding (under 50-75% of usual = significant)', 'Risk factors: < 6 weeks, preterm, heart or lung disease'],
  ['Nasal suction if congestion blocks feeding', 'Oxygen if SpO2 persistently < 90-92%', 'Fluids by NG tube (or IV) at maintenance if feeding poorly', 'High-flow or CPAP if worsening work of breathing'],
  ['Do not give salbutamol, adrenaline, steroids or antibiotics routinely', 'Do not do chest X-ray or blood tests routinely'],
  'It is supportive care. Day 3-5 is the worst: warn the parents and give clear return advice.',
  ['Apneas', 'SpO2 < 90% in oxygen, rising pCO2, exhaustion', 'Severe recessions or grunting, or feeding < 50%'])
C(A, 'Acute asthma', ['Wheeze, cough, breathlessness; known asthma or atopy', 'Severe: cannot complete sentences, SpO2 < 92%, RR high; life-threatening: silent chest, cyanosis, confusion'],
  ['SpO2, RR, HR, ability to talk, peak flow if > 5 years', 'Life-threatening signs?'],
  ['Salbutamol: 2-10 puffs via spacer every 20 min, or neb 2.5 mg (< 5 y) / 5 mg (>= 5 y)', 'Add ipratropium 250 mcg neb with the first 3 salbutamol doses if severe', 'Prednisolone 1-2 mg/kg PO (max 40 mg) or dexamethasone 0.3-0.6 mg/kg', 'No response: magnesium sulfate 40 mg/kg IV over 20 min (max 2 g)', 'Oxygen to SpO2 94-98%'],
  ['Do not sedate', 'Do not rely on a normal pCO2 in a tiring child: it is a bad sign'],
  'A silent chest is not better. A falling heart rate and quiet chest mean exhaustion.',
  ['Life-threatening features at any point', 'No improvement after 3 back-to-back salbutamol doses', 'Need for IV magnesium or IV salbutamol'])
C(A, 'Foreign body aspiration', ['Sudden choking or coughing episode while eating or playing', 'Unilateral wheeze or reduced air entry, sometimes days later'],
  ['Can the child cough, cry and speak? (effective vs ineffective cough)', 'Chest X-ray inspiratory/expiratory if stable'],
  ['Effective cough: encourage coughing, do not intervene, monitor', 'Ineffective cough, conscious: 5 back blows then 5 chest thrusts (infant) or abdominal thrusts (child over 1)', 'Unconscious: open airway, 5 rescue breaths, start CPR, look in the mouth before breaths', 'Stable with suspected aspiration: keep calm, oxygen, call for rigid bronchoscopy'],
  ['Do not do blind finger sweeps', 'Do not exclude it with a normal X-ray: most objects are radiolucent'],
  'A good history of a choking episode is enough to refer for bronchoscopy.',
  ['Any history of choking with persistent symptoms', 'Stridor or distress', 'Unilateral signs on examination'])
C(A, 'Epiglottitis / bacterial tracheitis', ['Toxic, febrile child, drooling, tripod position, muffled voice, soft stridor', 'Unvaccinated child or tracheitis after croup'],
  ['Do not lie the child down; keep with parent', 'Call senior anesthetist and ENT now'],
  ['Oxygen held by the parent, no distress', 'Airway secured in theatre by the most experienced operator', 'After airway: ceftriaxone 80 mg/kg IV (max 4 g)'],
  ['Do not examine the throat', 'Do not cannulate or take bloods before the airway is secured', 'Do not send to X-ray'],
  'Everything that makes the child cry can close the airway.',
  ['Suspicion alone: call anesthesia, ENT and PICU immediately'])
C(A, 'Anaphylaxis', ['Sudden skin or mucosal signs plus airway, breathing or circulation problem after a trigger', 'Can be respiratory or circulatory without skin signs'],
  ['Remove trigger, call for help, lie flat (sitting if breathing difficulty)', 'Airway, breathing, circulation'],
  ['Adrenaline IM 0.01 mg/kg of 1 mg/ml into the thigh (max 0.5 mg). Age guide: < 6 y 0.15 mg, 6-12 y 0.3 mg, > 12 y 0.5 mg', 'Repeat IM adrenaline after 5 min if no improvement', 'Fluid bolus 10 ml/kg crystalloid if shocked', 'Oxygen high-flow; salbutamol for persistent wheeze', 'Two IM doses without response: adrenaline infusion with expert help'],
  ['Do not give antihistamine or steroid instead of adrenaline', 'Do not stand the child up'],
  'Adrenaline first, fast, in the thigh. Antihistamines treat the itch, not the shock.',
  ['Refractory after 2 doses of IM adrenaline', 'Airway swelling', 'Observe at least 6-12 h after a severe reaction; discharge with 2 auto-injectors'])
C(A, 'Community-acquired pneumonia', ['Fever, cough, fast breathing, recessions, focal crackles or reduced breath sounds'],
  ['SpO2, RR, hydration, chest X-ray only if severe or not improving'],
  ['Oral amoxicillin 40-90 mg/kg/day in 2-3 doses for 5 days (mild-moderate)', 'Severe or not tolerating oral: IV amoxicillin or ceftriaxone 50-80 mg/kg once daily', 'Oxygen if SpO2 < 92%', 'Add macrolide if atypical suspected (over 5 years)'],
  ['Do not give antibiotics for a clearly viral wheezy illness', 'Do not miss an empyema in a child still febrile after 48 h'],
  'Fast breathing is the most sensitive sign of pneumonia in a small child.',
  ['SpO2 < 92% in air', 'Grunting, apneas, severe recessions', 'Effusion or empyema on imaging'])
C(A, 'Pertussis', ['Paroxysms of cough, whoop, post-tussive vomiting; infants: apneas, cyanosis', 'Cough over 2 weeks'],
  ['Watch a coughing spell, SpO2, apneas; nasopharyngeal PCR'],
  ['Azithromycin 10 mg/kg once daily for 3 days (infants under 1 month: 10 mg/kg for 5 days)', 'Oxygen and suction for spells', 'Prophylaxis for household contacts'],
  ['Do not send home an infant under 6 months with paroxysms or apneas'],
  'In infants the whoop is often missing: apnea or cyanosis may be the only sign.',
  ['Infant under 6 months', 'Apneas, cyanosis, feeding difficulty', 'Very high white count (risk of severe disease)'])
C(A, 'Spontaneous pneumothorax', ['Sudden chest pain and breathlessness, tall teenager or asthma/CF'],
  ['SpO2, chest X-ray, signs of tension (shock, tracheal shift)'],
  ['Tension: needle decompression immediately, then chest drain', 'Small and well: oxygen, observe, repeat X-ray', 'Large or symptomatic: aspiration or small-bore drain'],
  ['Do not wait for an X-ray if signs of tension'],
  'Tension is a clinical diagnosis.',
  ['Tension or bilateral', 'Underlying lung disease', 'Failed aspiration'])
C(A, 'Stridor in infants (not croup)', ['Noisy breathing from birth or early months, worse with feeding or crying (laryngomalacia)', 'Sudden stridor: foreign body, anaphylaxis'],
  ['Feeding, weight gain, SpO2, cyanotic spells'],
  ['Stable, feeding well, thriving: reassure and refer to ENT clinic', 'Distress or desaturation: oxygen, keep upright, senior review'],
  ['Do not label all stridor as croup in an infant under 6 months'],
  'Stridor under 6 months, recurrent or with poor growth needs an airway look.',
  ['Apneas, cyanosis, failure to thrive', 'Sudden onset'])
C(A, 'Hyperventilation and panic (adolescent)', ['Tingling, carpopedal spasm, chest tightness, normal SpO2'],
  ['Exclude asthma, DKA (Kussmaul), poisoning (salicylates), pneumothorax'],
  ['Calm environment, explain, coach slow breathing', 'Check glucose and SpO2', 'Review for anxiety, self-harm and safeguarding'],
  ['Do not use paper-bag rebreathing', 'Do not label as panic before checking glucose'],
  'Fast deep breathing can be DKA. Check a glucose and ketones.',
  ['Abnormal glucose, ketones or gas', 'Disclosure of self-harm'])
C(A, 'Tracheostomy emergency', ['Child with a tracheostomy, distressed, desaturating'],
  ['Oxygen to face and stoma, call for help'],
  ['Suction the tube (pre-measured depth)', 'Not clearing: change the tube (same size, then one size smaller)', 'Cannot change: oxygenate via stoma or mouth, call airway team'],
  ['Do not delay changing a blocked tube'],
  'Most trach emergencies are a blocked tube: suction, then change.',
  ['Any failed change', 'Bleeding from the stoma'])

B = 'Vol. 2 · Circulation and resuscitation'
C(B, 'Cardiac arrest', ['Unresponsive, not breathing normally, no signs of life'],
  ['Start CPR: 15 compressions to 2 breaths, 100-120/min, depth 1/3 of the chest', 'Attach monitor, IV/IO access'],
  ['Non-shockable: adrenaline 0.01 mg/kg IV/IO (max 1 mg) as soon as possible, then every 3-5 min', 'Shockable: shock 4 J/kg (AHA: 2 J/kg first), CPR 2 min, repeat', 'After 3rd shock: adrenaline 0.01 mg/kg and amiodarone 5 mg/kg (max 300 mg); repeat amiodarone after 5th shock', 'Treat the 4 H and 4 T: hypoxia, hypovolemia, hypo/hyperkalemia, hypothermia; tension, tamponade, toxins, thrombosis'],
  ['Do not interrupt compressions more than 10 s', 'Do not forget glucose in a prolonged arrest'],
  'In children arrest is usually respiratory: oxygenation and ventilation come first.',
  ['Call PICU and pediatric team at the start'])
C(B, 'Bradycardia with poor perfusion', ['HR < 60 with signs of shock in an infant or child'],
  ['Oxygen and ventilation first: most pediatric bradycardia is hypoxic'],
  ['HR < 60 and poor perfusion despite oxygenation: start CPR', 'Adrenaline 0.01 mg/kg IV/IO every 3-5 min', 'Vagal cause or AV block: atropine 0.02 mg/kg (max 0.5 mg)', 'Consider pacing for complete heart block'],
  ['Do not give atropine before oxygenating'],
  'Fix the oxygen and the heart rate usually follows.',
  ['Persistent bradycardia', 'Heart block'])
C(B, 'Supraventricular tachycardia', ['HR usually > 220 in infants, > 180 in children, narrow QRS, no beat-to-beat variation, abrupt onset'],
  ['12-lead ECG, check perfusion and blood pressure'],
  ['Stable: vagal maneuvers (ice to face in infants; modified Valsalva in older children)', 'Adenosine 0.1 mg/kg rapid IV push (max 6 mg) with fast flush; then 0.2 mg/kg (max 12 mg)', 'Unstable: synchronized cardioversion 1 J/kg, then 2 J/kg'],
  ['Do not give verapamil to infants', 'Do not delay cardioversion in an unstable child'],
  'Record the rhythm strip during adenosine: it helps the cardiologist.',
  ['Failure of adenosine', 'First episode in an infant', 'Wide-complex tachycardia'])
C(B, 'Septic shock', ['Fever or hypothermia with tachycardia, prolonged capillary refill, altered state, cold or flushed skin, hypotension late'],
  ['IV/IO access within 5 min, blood culture, lactate, glucose, gas'],
  ['Fluid bolus 10 ml/kg crystalloid; reassess after each (liver, crackles, perfusion), up to 40-60 ml/kg', 'Antibiotics within 1 hour: ceftriaxone 80 mg/kg IV (max 4 g); under 1 month: cefotaxime + amoxicillin', 'Still shocked after 40 ml/kg: adrenaline or noradrenaline infusion (peripheral is fine)', 'Correct glucose and calcium'],
  ['Do not wait for blood results to give antibiotics', 'Do not push fluids blindly: stop if crackles or liver grows'],
  'Hypotension is a late sign in children: tachycardia and slow refill come first.',
  ['Shock after 40 ml/kg', 'Need for inotropes', 'Purpuric rash'])
C(B, 'Hypovolemic shock (dehydration, bleeding)', ['History of losses or bleeding, tachycardia, cool peripheries, prolonged refill'],
  ['IV/IO access, glucose, gas, crossmatch if bleeding'],
  ['Crystalloid bolus 10-20 ml/kg, reassess', 'Bleeding: blood 10-20 ml/kg early, activate major hemorrhage protocol', 'Tranexamic acid 15 mg/kg IV (max 1 g) in trauma within 3 h'],
  ['Do not give large crystalloid volumes in a bleeding child'],
  'A child keeps the blood pressure until about 30% of the volume is lost.',
  ['Ongoing bleeding', 'Shock after 40 ml/kg'])
C(B, 'Febrile infant under 3 months', ['Temperature >= 38 C in an infant under 3 months'],
  ['Full set: blood culture, CBC, CRP, procalcitonin, urine (catheter), lumbar puncture if under 1 month or unwell'],
  ['Under 1 month: IV cefotaxime 50 mg/kg + amoxicillin 50 mg/kg (Listeria); consider aciclovir 20 mg/kg', '1-3 months and unwell or high-risk results: ceftriaxone 80 mg/kg IV', 'Fluids and glucose as needed'],
  ['Do not send home a febrile neonate', 'Do not rely on how well the infant looks'],
  'Under 1 month, every fever is a full septic screen and admission.',
  ['All febrile infants under 1 month', '1-3 months with any abnormal test or unwell'])
C(B, 'Meningococcal disease / purpura', ['Fever with a non-blanching rash, rapidly spreading', 'Leg pain, cold hands and feet, toxic look'],
  ['ABC, IV/IO access, blood culture, PCR, glucose, gas'],
  ['Ceftriaxone 80 mg/kg IV (max 4 g) immediately', 'Fluid bolus 10 ml/kg, reassess', 'Inotropes early if shock persists'],
  ['Do not delay antibiotics for lumbar puncture', 'Do not do LP in a shocked child or with a spreading rash'],
  'Fever plus a non-blanching rash is meningococcal disease until proven otherwise.',
  ['Every case: PICU and notification'])
C(B, 'Bacterial meningitis', ['Fever, headache, neck stiffness, photophobia, altered consciousness; infants: bulging fontanelle, irritability'],
  ['Blood culture, glucose, LP if no contraindication (raised ICP signs, shock, coagulopathy, seizures)'],
  ['Ceftriaxone 80 mg/kg IV (max 4 g); under 1 month: cefotaxime + amoxicillin', 'Dexamethasone 0.15 mg/kg IV (max 10 mg) with or before the first antibiotic dose (over 3 months)', 'Treat seizures and raised ICP'],
  ['Do not delay antibiotics more than 1 hour for any test'],
  'Give the antibiotic first; the LP can wait, the child cannot.',
  ['Reduced consciousness, seizures, shock'])
C(B, 'Kawasaki disease', ['Fever >= 5 days plus: conjunctivitis, red lips/tongue, rash, swollen hands/feet, cervical node'],
  ['CBC, CRP, ESR, albumin, ALT, urine, echocardiogram'],
  ['IVIG 2 g/kg over 10-12 h', 'Aspirin as per cardiology protocol'],
  ['Do not wait for all criteria in an infant with long fever (incomplete Kawasaki)'],
  'Think of it in any child with unexplained fever for 5 days.',
  ['All suspected cases: pediatrics and cardiology'])
C(B, 'Heart failure in infants', ['Breathlessness and sweating with feeds, poor weight gain, tachycardia, hepatomegaly'],
  ['SpO2 four limbs, ECG, chest X-ray, echocardiogram'],
  ['Oxygen with care (may worsen duct-dependent lesions)', 'Furosemide 1 mg/kg IV', 'Shocked neonate in the first weeks: think duct-dependent lesion, prostaglandin with cardiology'],
  ['Do not give large fluid boluses'],
  'A shocked neonate in the first 2 weeks with no fever may be a closing duct.',
  ['All cases: cardiology'])
C(B, 'Myocarditis', ['Viral illness then tachycardia out of proportion, chest pain, breathlessness, arrhythmia'],
  ['ECG, troponin, chest X-ray, echo'],
  ['Supportive care, careful fluids (5-10 ml/kg boluses)', 'Treat arrhythmias'],
  ['Do not give large fluid volumes'],
  'Tachycardia out of proportion to fever: think of the heart.',
  ['All suspected cases: cardiology and PICU'])
C(B, 'Syncope in a child', ['Brief loss of consciousness, rapid recovery'],
  ['ECG in every case (QT, pre-excitation, Brugada, HCM)', 'Glucose, pregnancy test in adolescents'],
  ['Typical vasovagal with normal ECG: reassure, fluids and salt advice', 'Red flags: refer to cardiology'],
  ['Do not miss syncope during exercise'],
  'Syncope on exertion or with a family history of sudden death is cardiac until proven otherwise.',
  ['Exertional syncope, abnormal ECG, family history of sudden death'])

N = 'Vol. 3 · Neuro'
C(N, 'Febrile seizure', ['6 months to 5 years, generalized seizure with fever, under 15 min, full recovery'],
  ['Glucose if still seizing; find the fever source'],
  ['Seizing over 5 min: treat as status epilepticus (card 26)', 'Antipyretic for comfort (does not prevent recurrence)', 'Look for source: ears, throat, urine'],
  ['Do not do routine EEG or bloods in a simple febrile seizure', 'Do not miss meningitis in a child who is not back to normal'],
  'Simple febrile seizures are benign; a child who is not back to normal within 1 hour needs more thought.',
  ['Complex seizure (focal, > 15 min, repeated)', 'Meningism or not recovering', 'Under 12 months with possible meningitis'])
C(N, 'Status epilepticus', ['Seizure lasting 5 min or more, or repeated seizures without recovery'],
  ['ABC, oxygen, glucose (treat if < 3 mmol/L with glucose 10% 2 ml/kg)'],
  ['5 min: midazolam buccal 0.3 mg/kg (max 10 mg) or IN 0.2 mg/kg, or lorazepam 0.1 mg/kg IV (max 4 mg)', '10 min: repeat benzodiazepine once', '15-20 min: levetiracetam 40 mg/kg IV over 5 min (max 3 g) or phenytoin 20 mg/kg over 20 min', 'Still seizing: RSI with anesthesia'],
  ['Do not give more than 2 doses of benzodiazepine', 'Do not forget glucose'],
  'Time it from the start; the clock starts before arrival.',
  ['Any established status (second-line drug needed)', 'Need for intubation'])
C(N, 'Head injury (PECARN)', ['Mechanism, loss of consciousness, vomiting, headache, behavior change'],
  ['GCS, pupils, scalp hematoma, signs of basal skull fracture'],
  ['CT if GCS < 15 at 2 h, suspected skull fracture, focal signs, or (under 2 years) palpable fracture or abnormal behavior per PECARN', 'Analgesia: paracetamol 15 mg/kg', 'Observe 4-6 h if intermediate risk'],
  ['Do not give sedation that masks neurology', 'Do not miss non-accidental injury in infants'],
  'A large boggy scalp swelling in an infant under 1 year needs imaging.',
  ['GCS < 15 or deteriorating', 'Abnormal CT', 'Concern for abuse'])
C(N, 'Raised intracranial pressure', ['Headache, vomiting, reduced consciousness, bradycardia and hypertension (late), unequal pupils'],
  ['Head up 30 degrees, normal oxygen and CO2, glucose'],
  ['Hypertonic saline 3% 3 ml/kg IV or mannitol 0.5 g/kg', 'Secure airway if GCS <= 8', 'Neurosurgery and PICU'],
  ['Do not do a lumbar puncture', 'Do not hyperventilate except as a bridge to surgery'],
  'Bradycardia with hypertension is a late sign of impending herniation.',
  ['Immediately: neurosurgery and PICU'])
C(N, 'Altered consciousness', ['Reduced response, confusion or drowsiness'],
  ['ABC, glucose, temperature, pupils, signs of injury, smell of toxins'],
  ['Glucose < 3: glucose 10% 2 ml/kg', 'Suspected opioid: naloxone 0.1 mg/kg (max 2 mg)', 'Suspected infection: ceftriaxone 80 mg/kg and aciclovir 20 mg/kg', 'CT if trauma or focal signs'],
  ['Do not assume intoxication without checking glucose'],
  'Check the glucose before anything else.',
  ['GCS <= 8', 'No clear cause'])
C(N, 'VP shunt problem', ['Child with a shunt: headache, vomiting, drowsiness, fever'],
  ['Shunt series X-ray and CT, check the reservoir'],
  ['Discuss with neurosurgery early', 'Antibiotics if infection suspected (after neurosurgery advice)'],
  ['Do not attribute vomiting to gastroenteritis in a shunted child without thinking of the shunt'],
  'Parents usually know when the shunt is failing.',
  ['Any suspected shunt failure'])
C(N, 'Acute ataxia', ['Unsteady gait, sudden onset, often after viral illness'],
  ['Exclude intoxication, head injury, posterior fossa lesion, Guillain-Barre'],
  ['Neurological exam, toxicology screen', 'Imaging if focal signs or raised ICP signs'],
  ['Do not miss ingestion'],
  'Post-viral cerebellitis is common, but ingestion is the commonest cause in toddlers.',
  ['Focal signs, headache with vomiting'])
C(N, 'Acute flaccid weakness', ['Ascending weakness, reduced reflexes (Guillain-Barre); asymmetric (polio, transverse myelitis)'],
  ['Vital capacity, swallow, autonomic signs'],
  ['Admit, monitor breathing and swallowing', 'IVIG as per neurology'],
  ['Do not discharge a child who cannot walk'],
  'Pain in the legs can be the first symptom of Guillain-Barre in small children.',
  ['Falling vital capacity, bulbar weakness'])
C(N, 'Stroke in children', ['Sudden focal deficit; sickle cell, cardiac disease are risk factors'],
  ['Glucose, urgent imaging (MRI preferred)'],
  ['Sickle cell: urgent exchange transfusion', 'Discuss thrombolysis with pediatric stroke team'],
  ['Do not attribute focal signs to migraine without imaging'],
  'Children have strokes too; time matters.',
  ['Every suspected case'])
C(N, 'Acute agitation in an adolescent', ['Aggression, psychosis or intoxication'],
  ['Safety first, glucose, toxicology, de-escalation'],
  ['Verbal de-escalation and oral options first', 'If needed: midazolam 0.1-0.2 mg/kg IM (max 10 mg) or as per local protocol', 'Monitor SpO2 and airway after sedation'],
  ['Do not restrain without a plan and monitoring'],
  'Look for the medical cause behind the behavior.',
  ['Need for parenteral sedation', 'Self-harm risk'])

F = 'Vol. 4 · Fluids, metabolic and GI'
C(F, 'Dehydration and gastroenteritis', ['Diarrhea and vomiting, dry mucosa, reduced urine, sunken eyes'],
  ['Weight, severity (none, some, severe), glucose if lethargic'],
  ['Mild-moderate: oral rehydration 50 ml/kg over 4 h, small frequent sips or NG', 'Ondansetron 0.15 mg/kg (max 4 mg) from 6 months if vomiting', 'Severe or shock: bolus 10-20 ml/kg then replace deficit over 24 h'],
  ['Do not give antidiarrheals or antiemetics other than ondansetron', 'Do not use hypotonic fluids'],
  'Most children rehydrate orally if you give small volumes often.',
  ['Shock, severe dehydration', 'Failure of oral rehydration', 'Bloody diarrhea with low urine output (HUS)'])
C(F, 'Hypoglycemia', ['Glucose < 3 mmol/L (54 mg/dL), sweating, drowsiness, seizure'],
  ['Check ketones, save blood and urine before treatment if no known cause'],
  ['Glucose 10% 2 ml/kg IV, recheck in 15 min', 'Then glucose infusion at maintenance', 'No IV: glucagon 0.5 mg (< 25 kg) or 1 mg IM'],
  ['Do not use 50% glucose in children'],
  'An unexplained hypoglycemia needs the critical sample before you correct it.',
  ['Unexplained or recurrent hypoglycemia', 'Ingestion'])
C(F, 'Diabetic ketoacidosis', ['Glucose > 11, pH < 7.3 or bicarb < 15, ketones; vomiting, abdominal pain, Kussmaul breathing'],
  ['Weight, gas, electrolytes, ketones, GCS, ECG'],
  ['Shock only: bolus 10 ml/kg 0.9% saline', 'Fluids: deficit (5-10%) plus maintenance over 48 h with 0.9% saline + 40 mmol/L KCl', 'Insulin 0.05-0.1 units/kg/h, 1-2 h after fluids started; no bolus', 'Check potassium before insulin; add glucose when glucose < 14'],
  ['Do not give insulin bolus or bicarbonate', 'Do not give large fluid boluses'],
  'Watch for cerebral edema: headache, bradycardia, falling GCS. Treat with hypertonic saline 3 ml/kg.',
  ['pH < 7.1, under 2 years, reduced GCS', 'Any sign of cerebral edema'])
C(F, 'Hyponatremia', ['Na < 130; seizures or reduced consciousness if severe or rapid'],
  ['Volume status, urine sodium and osmolality'],
  ['Seizures or coma: hypertonic saline 3% 2-3 ml/kg over 10-15 min', 'Then correct slowly: no more than 8-10 mmol/L in 24 h', 'Use isotonic fluids'],
  ['Do not use hypotonic maintenance fluids'],
  'Symptomatic: treat fast for a few mmol, then slow.',
  ['Na < 125 or symptomatic'])
C(F, 'Hyperkalemia', ['K > 6, peaked T waves, wide QRS'],
  ['ECG, repeat sample (hemolysis), renal function'],
  ['ECG changes: calcium gluconate 10% 0.5 ml/kg IV over 5-10 min (max 20 ml)', 'Salbutamol neb 2.5-5 mg', 'Insulin 0.1 units/kg with glucose 10% 5 ml/kg', 'Stop potassium sources'],
  ['Do not wait for a repeat sample if ECG changes'],
  'Protect the heart first with calcium.',
  ['K > 7 or ECG changes', 'Renal failure'])
C(F, 'Intussusception', ['6 months to 2 years, episodic crying with drawing up legs, pallor, vomiting, red-currant stool (late)'],
  ['Ultrasound'],
  ['IV access, fluids, analgesia', 'Air or contrast enema reduction by radiology', 'Surgery if failed or peritonitis'],
  ['Do not wait for blood in the stool to suspect it'],
  'A lethargic infant between episodes can be the only sign.',
  ['All suspected cases: surgery and radiology'])
C(F, 'Acute appendicitis', ['Periumbilical pain moving to right lower quadrant, anorexia, fever, vomiting'],
  ['Pediatric appendicitis score, ultrasound, CBC, CRP'],
  ['Analgesia: morphine 0.1 mg/kg IV or fentanyl IN 1.5 mcg/kg', 'Nil by mouth, IV fluids', 'Antibiotics as per surgical team'],
  ['Do not withhold analgesia'],
  'Under 5 years it often presents as perforation.',
  ['Surgical review for all suspected cases'])
C(F, 'Pyloric stenosis', ['2-8 weeks old, projectile non-bilious vomiting, hungry baby'],
  ['Gas (hypochloremic metabolic alkalosis), ultrasound'],
  ['Correct fluids and electrolytes before surgery', '0.9% saline + glucose 5% with KCl as per surgery'],
  ['Do not rush to theatre with alkalosis'],
  'Fix the chloride and the alkalosis first.',
  ['All cases: pediatric surgery'])
C(F, 'Bilious vomiting in a neonate', ['Green vomiting in the first weeks'],
  ['Urgent upper GI contrast'],
  ['Nil by mouth, NG tube, IV fluids', 'Call pediatric surgery immediately'],
  ['Do not label as reflux'],
  'Green vomit is malrotation with volvulus until proven otherwise.',
  ['Every case, immediately'])
C(F, 'Upper GI bleeding', ['Hematemesis or melena'],
  ['HR, perfusion, Hb, crossmatch'],
  ['Fluids then blood 10-20 ml/kg if shocked', 'Omeprazole 1 mg/kg IV (max 40 mg)', 'Varices suspected: octreotide as per gastro'],
  ['Do not overtransfuse in variceal bleeding'],
  'Swallowed blood (nosebleed, breastfeeding) is common: look first.',
  ['Shock, ongoing bleeding'])
C(F, 'Urinary tract infection', ['Fever without source, vomiting, poor feeding in infants; dysuria, frequency in older children'],
  ['Clean urine sample, dipstick and culture'],
  ['Under 3 months: IV antibiotics (see febrile infant)', 'Over 3 months, well: oral antibiotic as per local guide (e.g. cefalexin) for 7-10 days', 'Unwell: ceftriaxone 80 mg/kg IV'],
  ['Do not use bag samples for culture'],
  'Test the urine of every febrile infant without a clear source.',
  ['Under 3 months, unwell, recurrent'])
C(F, 'Adrenal crisis', ['Child on steroids or with adrenal insufficiency: vomiting, shock, hypoglycemia, hyponatremia'],
  ['Glucose, electrolytes, cortisol sample'],
  ['Hydrocortisone IV/IM: 25 mg (< 1 y), 50 mg (1-5 y), 100 mg (> 5 y)', 'Fluid bolus 10-20 ml/kg', 'Treat hypoglycemia'],
  ['Do not delay hydrocortisone for tests'],
  'A child on long-term steroids with shock needs hydrocortisone.',
  ['All cases'])
C(F, 'Hemolytic uremic syndrome', ['Bloody diarrhea then pallor, low urine output, petechiae'],
  ['CBC with film, renal function, urine output'],
  ['Careful fluids, avoid nephrotoxins', 'Refer to nephrology'],
  ['Do not give antibiotics or antimotility drugs for E. coli O157'],
  'Bloody diarrhea plus low urine output: check renal function and platelets.',
  ['All suspected cases'])

T = 'Vol. 5 · Toxicology and injuries'
C(T, 'Ingestion of medicines', ['Toddler found with tablets, or adolescent overdose'],
  ['What, how much, when; weight; glucose, ECG; paracetamol level at 4 h'],
  ['Call poison center', 'Activated charcoal 1 g/kg (max 50 g) within 1 h if airway protected and agent binds', 'Specific antidote as indicated'],
  ['Do not induce vomiting'],
  'One pill can kill a toddler: calcium channel blockers, beta-blockers, opioids, sulfonylureas, tricyclics.',
  ['Any high-risk drug', 'Deliberate overdose: mental health assessment'])
C(T, 'Button battery ingestion', ['Witnessed or suspected swallowing of a coin-like battery'],
  ['X-ray neck to abdomen immediately (halo sign)'],
  ['In the esophagus: endoscopic removal immediately', 'Honey 10 ml every 10 min (max 6 doses) if over 1 year and within 12 h, on the way to endoscopy', 'Beyond the esophagus: as per surgical advice'],
  ['Do not wait for symptoms'],
  'A battery in the esophagus burns through tissue in 2 hours.',
  ['Every suspected case, immediately'])
C(T, 'Caustic ingestion', ['Drooling, oral burns, refusing to swallow, stridor'],
  ['Airway assessment'],
  ['Nil by mouth, analgesia', 'Endoscopy within 12-24 h if symptomatic'],
  ['Do not induce vomiting or give neutralizing agents', 'Do not give charcoal'],
  'No oral burns does not mean no esophageal burns.',
  ['Stridor, drooling, symptoms'])
C(T, 'Paracetamol overdose', ['Ingestion of over 150 mg/kg or unknown amount'],
  ['Paracetamol level at 4 h (or on arrival if > 4 h), LFT, INR'],
  ['Acetylcysteine IV if level above the treatment line or > 150 mg/kg staggered/unknown', 'Use local acetylcysteine regimen, dose by weight'],
  ['Do not wait for the level if more than 8 h since ingestion'],
  'Early acetylcysteine almost always prevents liver failure.',
  ['Abnormal liver function, adolescent deliberate overdose'])
C(T, 'Iron ingestion', ['Vomiting, diarrhea, abdominal pain after iron tablets'],
  ['Calculate elemental iron mg/kg, serum iron at 4 h, X-ray'],
  ['> 60 mg/kg elemental: admit', 'Desferrioxamine IV if severe toxicity'],
  ['Do not give charcoal (does not bind iron)'],
  'A quiet phase after vomiting can be followed by shock.',
  ['Elemental iron > 60 mg/kg or symptoms'])
C(T, 'Opioid toxicity', ['Pinpoint pupils, reduced consciousness, slow breathing'],
  ['Airway, ventilation'],
  ['Naloxone 0.1 mg/kg IV/IM/IN (max 2 mg), repeat as needed', 'Infusion if long-acting opioid'],
  ['Do not discharge early: naloxone wears off before many opioids'],
  'Ventilate first; naloxone second.',
  ['Need for repeated doses or infusion'])
C(T, 'Burns', ['Thermal, scald, chemical or electrical injury'],
  ['Airway (soot, stridor), % body surface area (Lund-Browder), depth'],
  ['Cool with running water 20 min within 3 h', 'Analgesia: fentanyl IN 1.5 mcg/kg', 'Burns > 10% BSA: fluids 3 ml/kg/%BSA over 24 h (half in first 8 h) plus maintenance', 'Cover with cling film'],
  ['Do not use ice', 'Do not miss non-accidental burns (glove pattern, cigarette marks)'],
  'Do not count simple redness in the burn %.',
  ['> 10% BSA, face, hands, feet, genitals, inhalation, circumferential, electrical'])
C(T, 'Fractures and analgesia', ['Pain, swelling, deformity after injury'],
  ['Neurovascular status, X-ray'],
  ['Analgesia early: fentanyl IN 1.5 mcg/kg (max 100 mcg) or morphine 0.1 mg/kg IV, plus paracetamol and ibuprofen', 'Splint', 'Femur: fascia iliaca block'],
  ['Do not leave a child in pain while waiting for X-ray'],
  'Intranasal fentanyl works within minutes without a cannula.',
  ['Neurovascular compromise, open fracture, supracondylar with deformity'])
C(T, 'Non-accidental injury red flags', ['Injury not matching history or development, delay in presentation, changing story'],
  ['Full examination, document carefully, skeletal survey under 2 years'],
  ['Bruises in a non-mobile infant: always investigate', 'Follow local safeguarding protocol', 'Treat injuries'],
  ['Do not confront the family accusingly', 'Do not discharge until safeguarding plan exists'],
  'Those who do not cruise rarely bruise.',
  ['Every suspicion: senior pediatrician and safeguarding'])
C(T, 'Drowning', ['Submersion event'],
  ['ABC, cervical spine only if trauma suspected, temperature'],
  ['5 rescue breaths, then CPR if needed', 'Oxygen, CPAP if hypoxic', 'Observe at least 6-8 h if symptomatic'],
  ['Do not attempt to drain water from the lungs'],
  'Hypoxia is the problem; ventilation is the treatment.',
  ['Any symptoms after submersion'])
C(T, 'Dog bites and wounds', ['Bite or laceration'],
  ['Depth, location, tetanus status, rabies risk'],
  ['Irrigate copiously', 'Amoxicillin-clavulanate for high-risk bites', 'Tetanus as indicated'],
  ['Do not close puncture wounds or old bites tightly'],
  'Bites to the face and hands deserve a lower threshold for antibiotics and review.',
  ['Facial, hand, deep or infected wounds'])
C(T, 'Hypothermia and cold injury', ['Low core temperature, shivering or none, drowsiness'],
  ['Core temperature, glucose, ECG'],
  ['Remove wet clothing, active external rewarming', 'Warm IV fluids', 'Cardiac arrest: continue CPR; nobody is dead until warm and dead'],
  ['Do not rub frostbitten tissue'],
  'Children cool fast because of a large surface area.',
  ['Core temperature < 32 C'])
C(T, 'Electrical injury', ['Contact with domestic or high voltage'],
  ['ECG, entry and exit burns, myoglobin'],
  ['Monitor if high voltage, abnormal ECG or loss of consciousness', 'Fluids for rhabdomyolysis'],
  ['Do not underestimate internal injury from small skin burns'],
  'Small skin burns, big internal damage.',
  ['High voltage, abnormal ECG, loss of consciousness'])
