# -*- coding: utf-8 -*-
"""PDF del OTO de US$97 de Emergency Medicine: No Guesswork — The Bulletproof Chart System (10/12/2026).
Lo que promete el VSL 4, uno a uno:
  1) 60 notas listas para los motivos de consulta que mas terminan en juicio: diferencial descartado,
     datos revisados, riesgo, pautas de alarma, y cada nota marca que sostiene un nivel 5
  2) The High-Risk Discharge Scripts: los 12 momentos de los que salen la mayoria de las demandas,
     que decir y que escribir, palabra por palabra
HTML + Chrome headless -> PDF (el contenido fluye con @page, sin alturas fijas).
Uso: python3 pp_em_pdf_chart.py salida.pdf
"""
import html, os, subprocess, sys, tempfile

e = html.escape

# (motivo, diferencial que hay que dejar escrito como considerado, datos/estudios a documentar,
#  linea de riesgo/MDM que sostiene el nivel 5 cuando aplica, pautas de alarma especificas)
N = [
 ('Cardiovascular', [
  ('Chest pain', 'ACS, aortic dissection, PE, pneumothorax, tamponade, esophageal rupture',
   'ECG at [time] (my interpretation: [x]); troponin [x] at [time] and [x] at [time]; CXR (my read: [x]); HEART score [x]',
   'Chest pain posing a threat to life considered; decision regarding hospitalization made after serial troponins',
   'pain that returns or lasts more than 5 minutes, shortness of breath, sweating, fainting, pain spreading to arm, jaw or back'),
  ('Syncope', 'arrhythmia, structural heart disease, PE, GI bleed, aortic dissection, ectopic pregnancy, SAH',
   'ECG (my interpretation: QTc [x], no Brugada/WPW/HCM pattern); orthostatics [x]; Hb [x]; glucose [x]; pregnancy test [x]; Canadian Syncope Risk Score [x]',
   'High-risk features reviewed and documented; decision regarding hospitalization/monitoring made',
   'fainting again, fainting during exercise or lying down, palpitations, chest pain, shortness of breath, black stools'),
  ('Palpitations', 'VT, AF with RVR, WPW, long QT, hyperthyroidism, PE, anemia, drug toxicity',
   'ECG and rhythm strip (my interpretation: [x]); K [x], Mg [x], TSH [x if ordered], Hb [x]; drugs reviewed: [list]',
   'Arrhythmia posing threat to life excluded on monitoring for [x] hours',
   'fainting, chest pain, shortness of breath, palpitations that do not stop'),
  ('Shortness of breath', 'PE, ACS, heart failure, pneumothorax, pneumonia, tamponade, anaphylaxis, DKA (Kussmaul)',
   'SpO2 [x] at rest and [x] on ambulation; ECG (my read: [x]); CXR (my read: [x]); BNP [x]; D-dimer/CTPA [x]; VBG [x]',
   'Acute illness posing threat to life; decision regarding hospitalization/escalation documented',
   'breathing worse, lips or fingers blue, chest pain, unable to speak in full sentences, confusion'),
  ('Suspected pulmonary embolism', 'PE, ACS, pneumothorax, aortic dissection, pneumonia',
   'Wells [x] / PERC [x]; D-dimer [x] (age-adjusted cutoff [x]); CTPA [result]; troponin/BNP [x] for risk; leg ultrasound [x]',
   'Anticoagulation decision (drug therapy requiring monitoring) and disposition by PESI/sPESI [x]',
   'new or worse shortness of breath, chest pain, coughing blood, fainting, bleeding while on blood thinners'),
  ('Leg swelling', 'DVT, cellulitis, compartment syndrome, ruptured Baker cyst, heart failure, arterial occlusion',
   'Wells DVT [x]; ultrasound [result/time]; pulses [x], cap refill [x], sensation/motor [x]',
   'DVT ruled in/out by ultrasound; anticoagulation decision documented',
   'leg colder, paler or numb, pain out of proportion, new shortness of breath or chest pain, spreading redness with fever'),
  ('Severe hypertension', 'hypertensive emergency: ACS, dissection, stroke/ICH, PRES, pulmonary edema, preeclampsia, AKI',
   'BP [x] repeated [x]; end-organ screen: ECG [x], creatinine [x], UA [x], troponin [x], neuro exam [x], fundi [x]; pregnancy [x]',
   'End-organ damage assessed and [present/absent]; avoided rapid lowering in asymptomatic patient',
   'headache, vision changes, chest pain, shortness of breath, weakness or numbness, confusion'),
  ('Back pain with vascular risk', 'ruptured/symptomatic AAA, aortic dissection, renal colic mimic, spinal epidural abscess',
   'Age [x], vascular risks [x]; bedside aorta ultrasound [diameter, my interpretation]; pulses symmetric [x]; CT angiogram [x]',
   'AAA/dissection considered and excluded by [study]',
   'sudden severe pain, fainting, pain spreading to abdomen or legs, cold or numb leg'),
 ]),
 ('Neurology', [
  ('Headache', 'SAH, meningitis, CVT, carotid/vertebral dissection, temporal arteritis, CO poisoning, preeclampsia, ICH',
   'Onset [time to peak]; worst ever [y/n]; neuro exam normal including gait and visual fields; neck stiffness [x]; Ottawa SAH rule [x]; CT [time from onset, result]; LP [x]',
   'Red flags documented as absent/present; imaging decision per Ottawa SAH rule',
   'sudden severe headache, fever with stiff neck, weakness or numbness, confusion, vision loss, fainting, vomiting that does not stop'),
  ('Thunderclap headache', 'SAH, RCVS, CVT, dissection, pituitary apoplexy, ICH',
   'Peak within [x] minutes; CT at [x] hours from onset (my review: [x]); LP/CTA [x]; BP [x]',
   'Life-threatening cause excluded with CT within 6 h of onset in a neurologically intact patient, or CTA/LP performed',
   'headache returns, neck stiffness, weakness, confusion, seizure'),
  ('Dizziness / vertigo', 'posterior circulation stroke, cerebellar hemorrhage, arrhythmia, hypoglycemia, anemia',
   'Continuous vs triggered; HINTS [head impulse / nystagmus / skew] (performed only if continuous vertigo with nystagmus); gait and truncal ataxia [x]; glucose [x]; ECG [x]',
   'Central cause considered; HINTS/gait documented; MRI/CTA decision [x]',
   'trouble walking, double vision, slurred speech, weakness, numbness, severe headache, fainting'),
  ('TIA', 'stroke in evolution, carotid stenosis, AF source, dissection, hypoglycemia, seizure (Todd)',
   'Symptoms and duration [x]; ABCD2 [x]; ECG/AF [x]; glucose [x]; CTA/carotid imaging [x]; neurology discussion [name, time]',
   'Discussion of management with external physician; decision regarding hospitalization vs rapid TIA clinic',
   'any new weakness, numbness, speech or vision problem: call 911 immediately, note the time'),
  ('Acute stroke symptoms', 'ischemic stroke, ICH, hypoglycemia, seizure, mimic',
   'Last known well [time]; NIHSS [x] at [time]; glucose [x]; CT/CTA at [time]; thrombolysis contraindications reviewed [list]; stroke team called [time]',
   'Decision regarding thrombolysis/thrombectomy (drug therapy requiring intensive monitoring / escalation)',
   'n/a: admitted/transferred. Document time stamps for every step'),
  ('First seizure', 'hypoglycemia, hyponatremia, ICH, mass, meningitis/encephalitis, alcohol withdrawal, toxins, eclampsia, syncope mimic',
   'Glucose [x]; Na/Ca/Mg [x]; pregnancy [x]; tox [x]; CT [x]; returned to baseline at [time]; driving counseling given',
   'Return to baseline documented; driving restriction counseled per local law',
   'another seizure, not waking up normally, headache, fever, weakness. Do not drive, swim alone or work at heights until cleared'),
  ('Altered mental status', 'hypoglycemia, hypoxia, sepsis/meningitis, stroke/ICH, toxic ingestion, withdrawal, Wernicke, hyponatremia, NCSE',
   'Baseline per [independent historian: name/relation]; glucose [x]; VBG/lactate [x]; Na [x]; tox [x]; CT [x]; LP [x]; meds reviewed',
   'Independent historian used; threat to life; decision regarding hospitalization',
   'n/a if admitted. If discharged: any confusion, drowsiness, fever, new weakness'),
  ('Head injury (adult)', 'intracranial hemorrhage, skull fracture, C-spine injury, abuse',
   'Mechanism [x]; LOC [x]; amnesia [x]; GCS [x]; Canadian CT Head Rule [x]; anticoagulants/antiplatelets [none]; CT [x]',
   'Imaging decision per Canadian CT Head Rule documented',
   'worsening headache, repeated vomiting, confusion, drowsiness, seizure, weakness, unequal pupils. Someone should stay with you tonight'),
  ('Head injury on anticoagulants', 'delayed intracranial hemorrhage, subdural, C-spine injury',
   'Drug [x], last dose [time]; INR [x]; CT at [time] (result [x]); repeat CT/observation plan [x]; reversal [x]',
   'Decision regarding reversal (drug therapy with intensive monitoring) and observation',
   'any headache, vomiting, confusion, drowsiness, weakness, even days later'),
  ('Generalized weakness', 'hyperkalemia, sepsis, ACS (atypical), stroke, GBS, hypoglycemia, adrenal crisis, anemia, rhabdo',
   'Focal vs global [x]; K [x], Na [x], glucose [x], CK [x], Hb [x], troponin [x], UA [x]; ambulation trial [passed/failed]',
   'Safe discharge confirmed by independent ambulation; social support documented',
   'unable to walk, fainting, confusion, chest pain, shortness of breath, fever, new numbness'),
  ('Back pain with red flags', 'cauda equina, spinal epidural abscess, vertebral osteomyelitis, metastasis, fracture, AAA',
   'Saddle sensation [x]; bladder: post-void residual [x]; rectal tone [x if indicated]; strength L2-S1 [x]; fever/IVDU/cancer [x]; MRI [x]',
   'Neurological emergency considered and excluded by exam/imaging',
   'numbness between the legs, trouble urinating or holding urine or stool, leg weakness, fever'),
  ('Neck injury', 'C-spine fracture, ligamentous injury, vertebral/carotid dissection, cord injury',
   'Canadian C-spine Rule / NEXUS [x]; range of motion [x]; neuro exam [x]; CT [x]',
   'Imaging decision per validated rule',
   'numbness, tingling or weakness in arms or legs, worse pain, trouble walking'),
 ]),
 ('Abdomen and pelvis', [
  ('Abdominal pain (undifferentiated)', 'appendicitis, obstruction, perforation, ischemia, AAA, ectopic, torsion, cholecystitis, pancreatitis, DKA, MI',
   'Serial abdominal exams at [time] and [time]; lipase [x], LFT [x], UA [x], pregnancy [x], lactate [x]; imaging [x]',
   '"No emergency found today" documented; specific re-evaluation plan in 12-24 h',
   'pain that gets worse or moves to the lower right, fever, vomiting, blood in vomit or stool, fainting, swollen hard belly'),
  ('Right lower quadrant pain', 'appendicitis, ovarian torsion, ectopic, TOA, Meckel, ileitis, ureteral stone',
   'Alvarado [x]; WBC/CRP [x]; pregnancy [x]; pelvic exam/US [x]; CT [x]',
   'Surgical diagnosis considered; decision regarding emergency surgery consult',
   'pain worse, fever, vomiting, unable to walk upright'),
  ('Abdominal pain in the elderly', 'mesenteric ischemia, AAA, perforation, obstruction, MI, sepsis',
   'Pain out of proportion [x]; lactate [x]; ECG [x]; AF [x]; CT angiogram [x]',
   'Low threshold for CT documented because of age; threat to life considered',
   'any worse pain, vomiting, blood in stool, fainting, confusion'),
  ('Epigastric pain', 'ACS, pancreatitis, perforated ulcer, AAA, cholecystitis, DKA',
   'ECG (my read: [x]); troponin [x]; lipase [x]; LFT [x]; upright CXR [x]',
   'Cardiac cause excluded before GI diagnosis',
   'chest pain, sweating, shortness of breath, vomiting blood, black stools, worse pain'),
  ('Pelvic pain (female)', 'ectopic pregnancy, ovarian torsion, TOA, PID, appendicitis, ruptured cyst',
   'Pregnancy test [x]; beta-hCG [x]; pelvic US with Doppler [x]; pelvic exam [x]; Rh [x]',
   'Ectopic and torsion excluded/considered; anti-D addressed',
   'sudden severe pain, fainting, shoulder-tip pain, heavy bleeding, fever'),
  ('Testicular pain', 'testicular torsion, torsion of appendix testis, epididymitis, incarcerated hernia, Fournier',
   'Onset [time]; cremasteric reflex [x]; TWIST score [x]; Doppler US [result/time]; urology called [time]',
   'Torsion excluded by Doppler or urology discussed (time-critical)',
   'pain returns suddenly, swelling, fever, nausea and vomiting with pain'),
  ('Upper GI bleed', 'variceal bleed, peptic ulcer, Boerhaave, aortoenteric fistula',
   'Hb [x] (baseline [x]); Glasgow-Blatchford [x]; anticoagulants [x]; transfusion threshold [x]; GI discussion [name/time]',
   'Decision regarding hospitalization or outpatient management per GBS',
   'vomiting blood, black or bloody stools, dizziness, fainting'),
  ('Rectal bleeding', 'upper GI source, ischemic colitis, diverticular bleed, malignancy, AV malformation',
   'Hemodynamics [x]; Hb [x]; BUN/creatinine ratio [x]; anticoagulants [x]; rectal exam [x]; Oakland score [x]',
   'Risk score documented for disposition',
   'more bleeding, dizziness, fainting, black stools'),
  ('Vomiting and diarrhea', 'DKA, bowel obstruction, appendicitis, MI, pregnancy, C. difficile, toxins, adrenal crisis',
   'Hydration [x]; tolerated PO [x mL at time]; glucose/ketones [x]; electrolytes [x]; abdominal exam benign [x]',
   'Oral challenge passed before discharge',
   'unable to keep fluids down, no urine in 8 hours, blood in stool, severe belly pain, confusion'),
  ('Flank pain', 'AAA (mimicking colic), infected obstructed stone, pyelonephritis, renal infarct, dissection',
   'Age >50 and first episode [x]: aorta assessed [x]; UA [x]; creatinine [x]; CT/US [x]; fever [x]',
   'Infected obstructed stone excluded (urologic emergency); AAA considered in older patient',
   'fever or chills with pain, vomiting, unable to urinate, fainting'),
  ('Bowel obstruction concern', 'SBO, volvulus, incarcerated hernia, ischemia, perforation',
   'Prior surgery [x]; hernia exam [x]; lactate [x]; CT [x]; surgery discussion [x]',
   'Decision regarding emergency surgery consult/hospitalization',
   'n/a if admitted. If discharged: vomiting, no gas or stool, swollen belly'),
 ]),
 ('Infection and fever', [
  ('Fever in an adult', 'sepsis, meningitis, endocarditis (IVDU), necrotizing infection, neutropenic fever',
   'qSOFA/SIRS [x]; lactate [x]; source [x]; immune status [x]; cultures [x]',
   'Sepsis screen documented negative/positive; source identified',
   'confusion, fast breathing, low urine, rash that does not fade, stiff neck, fever not better in 48 h'),
  ('Sepsis', 'septic shock, meningitis, necrotizing fasciitis, toxic shock, endocarditis',
   'Time zero [x]; lactate [x] and repeat [x]; cultures before antibiotics [time]; antibiotics [time]; fluids [x mL/kg, time]; reassessment [time]',
   'Threat to life; decision regarding hospitalization/ICU escalation; time stamps documented',
   'n/a: admitted'),
  ('Fever in a child', 'serious bacterial infection, meningitis, UTI, pneumonia, Kawasaki, sepsis',
   'Age [x]; appearance [well/ill]; vaccination [x]; hydration [x]; UA [x]; validated tool [x]',
   'Well-appearing child documented with specific findings; follow-up within 24-48 h arranged',
   'child hard to wake, not drinking, fewer wet diapers, rash that does not fade, breathing fast, fever over 5 days'),
  ('Meningitis concern', 'bacterial meningitis, encephalitis (HSV), SAH, brain abscess',
   'Meningismus [x]; mental status [x]; rash [x]; LP [x] or reason not done; antibiotics/acyclovir [time]',
   'Antibiotics not delayed for imaging/LP when suspected; decision regarding hospitalization',
   'n/a if admitted'),
  ('Cellulitis', 'necrotizing fasciitis, abscess, DVT, septic arthritis, compartment syndrome',
   'Margins marked [time]; pain out of proportion [x]; crepitus [x]; vitals [x]; LRINEC labs [x if done]; US for abscess [x]',
   'Necrotizing infection considered; margin marked for re-check',
   'redness spreading past the line, pain much worse, blisters or dark skin, fever, confusion'),
  ('Pneumonia', 'sepsis, PE, empyema, TB, ACS',
   'CURB-65/PSI [x]; SpO2 on ambulation [x]; CXR (my read: [x])',
   'Disposition by validated score documented',
   'breathing harder, lips blue, confusion, chest pain, fever not better in 48-72 h'),
  ('Urinary infection / pyelonephritis', 'infected obstructed stone, sepsis, prostatitis, pregnancy',
   'UA [x]; culture sent [x]; pregnancy [x]; creatinine [x]; imaging if obstruction suspected [x]',
   'Obstruction considered in febrile flank pain',
   'vomiting and unable to take pills, fever after 48 h of antibiotics, flank pain worse, confusion'),
  ('Sore throat', 'epiglottitis, peritonsillar abscess, retropharyngeal abscess, Ludwig angina, Lemierre, ACS',
   'Trismus [x]; voice [x]; drooling [x]; stridor [x]; neck swelling [x]; uvula [x]; Centor/McIsaac [x]',
   'Deep neck infection considered and excluded on exam',
   'trouble breathing or swallowing saliva, drooling, muffled voice, neck swelling, unable to open mouth'),
  ('Hot swollen joint', 'septic arthritis, gout/pseudogout, Lyme, gonococcal arthritis, cellulitis over joint, fracture',
   'Range of motion [x]; fever [x]; WBC/CRP/ESR [x]; arthrocentesis: cell count, Gram stain, crystals, culture [x]; X-ray [x]',
   'Septic arthritis excluded by arthrocentesis or orthopedics discussed',
   'fever, pain much worse, unable to move the joint, redness spreading'),
 ]),
 ('Trauma and orthopedics', [
  ('Fall in the elderly', 'syncope cause, ICH, hip fracture, rib fractures, rhabdo, elder abuse',
   'Why they fell [x]; anticoagulants [x]; head CT [x]; ambulation [x]; CK [x if long lie]; home safety [x]',
   'Cause of fall assessed (not only injuries); safe ambulation documented',
   'headache, confusion, vomiting, unable to walk, new pain, another fall'),
  ('Wrist injury', 'scaphoid fracture, perilunate dislocation, distal radius fracture, median nerve injury',
   'Snuffbox/scaphoid tubercle tenderness [x]; X-ray with scaphoid views (my read: [x]); thumb spica if tender',
   'Occult scaphoid fracture addressed: immobilized + repeat imaging in 10-14 days',
   'numbness, pain worse, fingers pale or cold. Keep the splint until re-checked'),
  ('Hand laceration', 'tendon injury, nerve injury, foreign body, joint violation, fight bite',
   'Tendon function tested against resistance [x]; two-point discrimination [x]; X-ray for FB [x]; wound explored through full ROM [x]',
   'Tendon/nerve exam documented before anesthesia; fight bite considered',
   'redness, pus, fever, numbness, inability to bend or straighten a finger'),
  ('Laceration', 'retained foreign body, tendon/nerve/vessel injury, tetanus',
   'Explored [x]; FB imaging [x]; neurovascular [x]; tetanus [x]; closure [x]',
   'Foreign body excluded; tetanus addressed',
   'redness, pus, red streaks, fever, wound opening'),
  ('Ankle injury', 'Maisonneuve fracture, syndesmotic injury, Achilles rupture, Lisfranc',
   'Ottawa ankle/foot rules [x]; proximal fibula palpated [x]; Thompson test [x]; X-ray [x]',
   'Imaging decision per Ottawa rules; proximal fibula and Achilles documented',
   'unable to bear weight after 3-5 days, numbness, toes cold or pale, calf pain'),
  ('Hip pain in the elderly', 'occult hip fracture, septic arthritis, pelvic fracture',
   'Unable to bear weight [x]; X-ray [x]; CT/MRI if X-ray negative and unable to walk [x]',
   'Occult fracture considered when X-ray negative and patient unable to bear weight',
   'unable to walk, pain worse, fever'),
  ('Extremity pain after trauma or tight cast', 'compartment syndrome, vascular injury, DVT',
   'Pain out of proportion [x]; pain on passive stretch [x]; compartments [x]; pulses [x]; pressures [x if measured]',
   'Compartment syndrome considered; serial exam documented',
   'pain worse, pain with moving fingers or toes, numbness, cast too tight: return immediately'),
  ('Motor vehicle crash', 'occult abdominal/thoracic injury, C-spine, aortic injury, seat-belt sign',
   'Mechanism [x]; seat-belt sign [x]; FAST [x]; C-spine rule [x]; imaging [x]',
   'Mechanism-based workup documented',
   'belly pain, chest pain, shortness of breath, dizziness, new pain over next 24-48 h'),
  ('Rib fractures in the elderly', 'pneumothorax, hemothorax, pulmonary contusion, splenic/liver injury, pneumonia',
   'Number of fractures [x]; incentive spirometry [x]; SpO2 [x]; analgesia plan [x]',
   'Decision regarding hospitalization for age and number of fractures',
   'shortness of breath, fever, cough with yellow mucus, pain preventing deep breaths'),
  ('Eye injury / red eye', 'globe rupture, acute angle-closure glaucoma, keratitis, chemical burn, retinal detachment',
   'Visual acuity both eyes [x]; pupils [x]; IOP [x]; fluorescein [x]; Seidel [x]; pH if chemical [x]',
   'Visual acuity documented; sight-threatening cause excluded',
   'vision worse, severe pain, flashes or curtain in vision, light sensitivity'),
 ]),
 ('Other high-risk presentations', [
  ('Allergic reaction', 'anaphylaxis, angioedema (ACE-inhibitor), biphasic reaction',
   'Airway [x]; BP [x]; epinephrine [time/dose]; observation [hours]; epinephrine autoinjector prescribed [x]',
   'Biphasic risk addressed; observation period documented',
   'throat tightness, trouble breathing, swelling, fainting: use the autoinjector and call 911'),
  ('Asthma exacerbation', 'pneumothorax, near-fatal asthma, anaphylaxis, foreign body',
   'PEF/FEV1 before and after [x]; SpO2 [x]; work of breathing [x]; prior ICU/intubation [x]; steroids given [x]',
   'Response to treatment documented; decision regarding hospitalization',
   'inhaler needed more than every 4 hours, trouble speaking, lips blue'),
  ('COPD exacerbation', 'pneumothorax, PE, ACS, pneumonia, hypercapnic failure',
   'VBG pH/pCO2 [x]; SpO2 target 88-92%; CXR [x]; ECG [x]',
   'NIV decision documented when indicated',
   'more breathless, drowsy, confused, lips blue'),
  ('Hyperglycemia', 'DKA, HHS, infection trigger, MI, pregnancy',
   'Glucose [x]; ketones [x]; pH/bicarb [x]; anion gap [x]; K [x]; trigger [x]',
   'DKA/HHS excluded or treated; insulin plan explained',
   'vomiting, belly pain, fast breathing, confusion, glucose over [x]'),
  ('Hypoglycemia', 'sulfonylurea overdose, sepsis, adrenal insufficiency, alcohol, insulinoma',
   'Cause [x]; drug [x] (sulfonylurea: observation [x h]); meal tolerated [x]; repeat glucose [x]',
   'Long-acting cause excluded before discharge',
   'shakiness, sweating, confusion: eat sugar and call; someone should stay with you tonight'),
  ('Suicidal ideation / psychiatric', 'medical cause, ingestion, intoxication, delirium',
   'Medical screen [x]; acetaminophen/salicylate levels if ingestion possible [x]; risk assessment [tool]; means [x]; collateral [x]',
   'Capacity and risk documented; safety plan and disposition',
   'thoughts of harming yourself: call or text 988, or return immediately'),
  ('Intoxicated patient', 'head injury, hypoglycemia, co-ingestion, withdrawal, aspiration',
   'Clinically sober at [time]: gait, speech, orientation [x]; glucose [x]; head exam [x]; ride/responsible adult [x]',
   'Clinical sobriety and capacity documented before discharge (not a level alone)',
   'n/a. Discharged to [name] with instructions'),
  ('Overdose / ingestion', 'co-ingestion, acetaminophen, salicylate, TCA, delayed release',
   'Substance/time/amount [x]; poison center [name/time]; levels [x]; ECG QRS/QTc [x]; observation [x h]',
   'Discussion with poison center (external); observation per their advice',
   'n/a if admitted; mental health follow-up arranged'),
  ('Bleeding in early pregnancy', 'ectopic, miscarriage, molar pregnancy, Rh sensitization',
   'beta-hCG [x]; transvaginal US [x]; Rh [x] and anti-D [x]; hemodynamics [x]; OB contact [x]',
   'Ectopic excluded or follow-up hCG in 48 h arranged',
   'heavy bleeding (a pad an hour), severe pain, shoulder pain, fainting'),
  ('Return visit within 72 hours', 'missed diagnosis from first visit, progression, complication',
   'Prior visit reviewed [date, findings]; what changed [x]; repeat exam/tests [x]',
   'Review of prior external notes; "Fresh look" documented as if first visit',
   'as for the specific complaint above'),
 ]),
]

# Los 12 momentos: (titulo, que decir, que escribir, que entregar)
S = [
 ('Discharging chest pain',
  '"Your tests today, the heart tracing and two blood tests for heart damage, did not show a heart attack. Tests can\'t rule out everything, so I want you to see [your doctor / cardiology] within [x] days. If the pain comes back, lasts more than five minutes, or comes with sweating or shortness of breath, call 911. Don\'t drive yourself."',
  'Patient discharged after serial troponins [x/x] and ECG [x]. HEART score [x]. Discussed that ED testing does not exclude all cardiac disease. Follow-up with [x] in [x] days arranged. Return precautions given verbally and in writing; patient verbalized understanding using teach-back.',
  'Written return precautions + follow-up date and name'),
 ('Discharging a headache',
  '"Your exam is normal and [the scan] shows no bleeding. Most headaches like this get better. Come back right away if it becomes the worst of your life, if you get a stiff neck, fever, weakness, confusion or trouble seeing."',
  'Neuro exam normal including gait. Red flags absent: [list]. Imaging per Ottawa SAH rule: [x]. Return precautions discussed and understood.',
  'Written return precautions'),
 ('Abdominal pain without a diagnosis',
  '"We didn\'t find an emergency today, but some problems, like appendicitis, show up later. That\'s why I want you to be checked again in 12 to 24 hours, here or with your doctor, even if you feel better."',
  'Serial exams at [times]. Diagnosis: abdominal pain, no emergent cause identified. Specific re-evaluation in 12-24 h arranged with [x]. Patient understands that early appendicitis may not be detectable.',
  'Re-check time in writing'),
 ('Fever in a child',
  '"Your child looks well, is drinking, and I didn\'t find a dangerous infection. Fever itself is not dangerous. Bring them back right away if they are hard to wake, stop drinking, have fewer wet diapers, a rash that doesn\'t fade when you press it, or breathe fast."',
  'Well-appearing, interactive, hydrated (findings: [x]). Source [x]. Caregiver demonstrated understanding of return precautions. Follow-up with pediatrician in 24-48 h.',
  'Glass-test rash card + follow-up'),
 ('Discharging syncope',
  '"Your heart tracing and blood tests are reassuring. Until your follow-up, don\'t drive and avoid heights. If you faint again, faint while exercising or lying down, or feel your heart racing, come back."',
  'High-risk features absent: [list]. Canadian Syncope Risk Score [x]. Driving counseled. Follow-up [x].',
  'Driving restriction in writing'),
 ('Head injury on a blood thinner',
  '"The scan today is clear, but bleeding can show up later because of your blood thinner. Someone should stay with you tonight. Any headache, vomiting, confusion or sleepiness means coming back immediately, even days from now."',
  'Anticoagulant [x]; CT negative at [time]. Observation/repeat imaging per [x]. Responsible adult [name] present and instructed.',
  'Instructions given to the companion too'),
 ('Back pain',
  '"Your nerves and strength are working normally today. Come back right away if you get numbness between your legs, trouble urinating or controlling your bowels, or weakness in your legs. These need an emergency scan."',
  'Saddle sensation intact, no urinary retention (PVR [x]), strength 5/5 L2-S1. Cauda equina precautions given and understood.',
  'Cauda equina warning in writing'),
 ('Leaving against medical advice',
  '"I recommend you stay because I\'m worried about [specific risk, e.g. a heart attack that tests haven\'t ruled out yet]. If you leave, the worst case is [specific risk, including death or disability]. The alternative is [x]. You can come back at any time, and we will take care of you, no judgment. Can you tell me in your words what could happen if you go?"',
  'Patient has capacity: understands, appreciates, reasons and communicates a choice. Risks discussed specifically: [x], including death/disability. Alternatives offered: [x]. Patient repeated back risks: "[quote]". Prescriptions and follow-up provided despite AMA. Encouraged to return at any time. Witness: [name].',
  'AMA form + prescriptions + follow-up anyway'),
 ('Refusing a test or transfer',
  '"I understand you don\'t want [the CT / transfer]. Without it, we might miss [specific condition]. Here is what we can do instead: [x]. If you change your mind, it\'s available."',
  'Informed refusal of [x]. Specific risk explained: [x]. Capacity confirmed. Alternative plan: [x]. Patient verbalized understanding.',
  'Refusal documented with alternative'),
 ('Intoxicated patient who wants to leave',
  '"I can\'t let you leave yet because right now alcohol is affecting your judgment and you could get hurt. As soon as you can walk steadily and talk clearly, you can go with someone."',
  'Lacks capacity due to intoxication at [time]: [findings]. Held for safety. Re-evaluated at [time]: clinically sober (steady gait, clear speech, oriented). Discharged with [name].',
  'Time-stamped re-evaluations'),
 ('The 72-hour return',
  '"Thanks for coming back. You did the right thing. I\'m going to look at this fresh, as if it were your first visit today."',
  'Prior visit [date] reviewed: [findings]. Interval change: [x]. Full re-evaluation performed: [x]. Plan: [x].',
  'Fresh-look note'),
 ('Pending results or incidental findings',
  '"One result, [the culture / the radiology final read], is still pending. If it changes your treatment, we will call you at [number]. Your scan also showed [incidental finding], which isn\'t an emergency but needs follow-up with your doctor within [x]."',
  'Pending: [x]. Callback number confirmed [x]. Incidental finding [x] disclosed to patient; follow-up with [x] in [x] recommended and documented in discharge papers.',
  'Incidental finding written on the discharge papers'),
]

def build():
    secs, n = [], 0
    for titulo, items in N:
        cards = []
        for (t, ddx, data, risk, ret) in items:
            n += 1
            note = (f'<b>Chief complaint:</b> {e(t.lower())}. <b>HPI:</b> [age] [sex] with [onset, character, timing, associated symptoms]. Pertinent negatives: [x].<br>'
                    f'<b>Differential considered:</b> {e(ddx)}. Each addressed as follows: [why ruled out / workup].<br>'
                    f'<b>Data reviewed / interpreted:</b> {e(data)}. Prior records reviewed: [source]. History from [independent historian, if used].<br>'
                    f'<b>Reassessment:</b> at [time], [improved / unchanged], vitals [x].<br>'
                    f'<b>Medical decision making:</b> {e(risk)}. Discussed with [consultant / PCP, name, time] if applicable.<br>'
                    f'<b>Disposition:</b> [admit / observe / discharge]. Shared decision with patient: [x].<br>'
                    f'<b>Return precautions given verbally and in writing:</b> {e(ret)}. Patient verbalized understanding (teach-back).')
            cards.append(f'<div class="card"><div class="num">{n:02d}</div><h3>{e(t)}</h3><div class="tpl">{note}</div>'
                         f'<p class="l5"><b>Supports level 5 when:</b> {e(risk)}.</p></div>')
        secs.append(f'<section class="grp"><h2>{e(titulo)}</h2>{"".join(cards)}</section>')
    assert n == 60, n
    scr = []
    for q, (t, say, write, give) in enumerate(S, 1):
        scr.append(f'<div class="card"><div class="num">{q:02d}</div><h3>{e(t)}</h3>'
                   f'<p class="lab">SAY</p><div class="say">{e(say)}</div>'
                   f'<p class="lab">WRITE</p><div class="tpl">{e(write)}</div>'
                   f'<p class="look"><b>Hand over:</b> {e(give)}</p></div>')
    assert len(scr) == 12
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:16mm 15mm}}
body{{font-family:Poppins,sans-serif;color:#13252b;font-size:10.2pt;line-height:1.5;margin:0}}
.cover{{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(160deg,#174047,#0d1d22);color:#fff;border-radius:14px;padding:22mm;break-after:page}}
.cover .b{{font-weight:700;letter-spacing:.12em;font-size:9pt;color:#9ff0de}}
.cover h1{{font-size:34pt;line-height:1.1;margin:10mm 0 6mm}}
.cover p{{color:#b9d4d0;font-size:12pt;max-width:130mm}}
h2{{font-size:17pt;margin:0 0 4mm;color:#0b5f63}}
.page{{break-after:page}}
.box{{background:#f4f8f7;border:1px solid #bfe9df;border-radius:10px;padding:5mm 6mm;margin:4mm 0}}
table{{border-collapse:collapse;width:100%;font-size:9pt}} td,th{{border:1px solid #d5ebe7;padding:2mm;vertical-align:top;text-align:left}} th{{background:#e9f6f3}}
.grp{{break-before:page}}
.card{{border:1px solid #d5ebe7;border-radius:10px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid;position:relative}}
.card .num{{position:absolute;right:5mm;top:3.5mm;font-weight:800;color:#5fe3c8;font-size:13pt}}
.card h3{{margin:0 0 1.5mm;font-size:11.5pt;padding-right:12mm}}
.tpl{{background:#f4f8f7;border-left:3px solid #5fe3c8;padding:2.5mm 3.5mm;margin:2mm 0;font-size:9.2pt}}
.say{{background:#fff8ec;border-left:3px solid #f2a33a;padding:2.5mm 3.5mm;margin:2mm 0;font-size:9.4pt}}
.lab{{margin:2mm 0 0;font-size:8pt;font-weight:700;letter-spacing:.1em;color:#5a6a70}}
.l5{{margin:1mm 0 0;font-size:8.8pt;color:#0b5f63}}
.look{{margin:1mm 0;font-size:9.2pt;color:#3c5257}}
.warn{{color:#c2412a;font-weight:600}}
</style></head><body>
<div class="cover"><div class="b">EMERGENCY MEDICINE: NO GUESSWORK</div><h1>The Bulletproof<br>Chart System</h1>
<p>60 ready-made notes for the complaints that end up in court the most, and the 12 High-Risk Discharge Scripts. Make your chart show the work you actually did.</p></div>

<div class="page"><h2>How to use it on shift</h2>
<ol><li>Treat the patient with your guide.</li><li>Open the matching note here. Copy it into your EHR.</li><li>Replace every <b>[bracket]</b> with your patient's facts. Delete what doesn't apply. Never leave a bracket in the chart.</li><li>If you discharge a high-risk patient, use the matching script in Part 2: say it, then write it.</li></ol>
<div class="box"><b>The 4 sentences that defend a chart</b><br>1. The dangerous diagnoses you considered, by name.<br>2. Why each one is unlikely: the finding or test that argues against it.<br>3. That you reassessed, with a time.<br>4. Specific return precautions, and that the patient understood them.</div>
<h2>Level 5 in one page (AMA 2023 ED E/M, codes 99281-99285)</h2>
<p>The ED level is set by medical decision making (MDM). Level 5 (99285) needs <b>high complexity: 2 of these 3</b>.</p>
<table><tr><th>Problems</th><th>Data (2 of 3 categories)</th><th>Risk</th></tr>
<tr><td>1 or more chronic illnesses with severe exacerbation, or an acute illness/injury that poses a threat to life or bodily function</td>
<td>Cat. 1: any 3 of: review of external notes (each source), review of each unique test result, ordering each unique test, independent historian<br>Cat. 2: independent interpretation of a test performed by another physician (e.g. your own ECG or X-ray read)<br>Cat. 3: discussion of management with an external physician/QHP</td>
<td>Drug therapy requiring intensive monitoring for toxicity; decision regarding hospitalization or escalation of care; decision regarding emergency major surgery; parenteral controlled substances; decision not to resuscitate or to de-escalate</td></tr></table>
<p>Each note marks the line that supports level 5 <b>when it truly applies</b>. Document what you did, never what you didn't. Rules change: check your payer and your coding department.</p>
<p class="warn">This is a documentation aid for licensed clinicians, not legal advice and not a coding guarantee. It does not replace your institution's policies or your judgment. Never paste anything that identifies a patient into a non-approved tool.</p></div>

<div class="page"><h2>Part 1 &middot; 60 ready-made notes</h2>
<p>Grouped by system: cardiovascular, neurology, abdomen and pelvis, infection and fever, trauma and orthopedics, other high-risk presentations.</p></div>
{''.join(secs)}
<section class="grp"><h2>Part 2 &middot; The High-Risk Discharge Scripts</h2>
<p>The 12 moments most emergency lawsuits come from. <b>Say</b> it in plain words, then <b>write</b> it.</p>
{''.join(scr)}</section>
<p style="margin-top:8mm;font-size:9pt;color:#5a6a70">Emergency Medicine: No Guesswork is a reference for healthcare professionals. Not legal advice. Laws, payer rules and hospital policies vary.</p>
</body></html>"""

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1])
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/299712169885/scratchpad')
    h = os.path.join(tmp, 'a.html'); open(h, 'w').write(build())
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))
