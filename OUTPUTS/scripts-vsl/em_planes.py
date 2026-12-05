# -*- coding: utf-8 -*-
# Plan de overlays de los 10 ads. Los tiempos se anclan a PALABRAS del guion
# (regla del 27/11: nunca a un numero, que el alineador escribe distinto).
import json, os
P = {}

P[1] = {  # formato A - nota de voz del attending
 'acentos': ['dissection,','Stop.','kill','first,','180','Twenty-seven'],
 'overlays': [
  {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'00:06','y':250,'desde':'Chest','hasta':'phone.'},
  {'tipo':'triage','rotulo':'BED 3','items':['Male, 68','Tearing chest pain','Radiating to the back'],'y':300,'desde':'Nobody','hasta':'left.'},
  {'tipo':'orden','titulo':'IN THIS ORDER','filas':[['Rate first','Rate'],['Then pressure','pressure'],['CT angio now','CT angio']],'y':420,'desde':'Rate','hasta':'now.'},
  {'tipo':'placa','numero':'180','bajada':'protocols, one page each','y':640,'desde':'protocols','hasta':'call.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[2] = {  # formato C - triage
 'acentos': ['Nobody','anaphylaxis.','first.','now.','shock.','Twenty-seven'],
 'overlays': [
  {'tipo':'triage','rotulo':'BED 4 - TRIAGE','items':['Hives everywhere','Lips swelling','Starting to wheeze'],'y':330,'desde':'Hives','hasta':'anaphylaxis.'},
  {'tipo':'orden','titulo':'THE ORDER','filas':[['Epi IM in the thigh','Epi IM'],['Repeat in 5 to 15 min','Repeat'],['Observe 6 hours','6 hours']],'y':430,'desde':'Epi','hasta':'minimum.'},
  {'tipo':'placa','numero':'180','bajada':'adult protocols, in order','y':640,'desde':'hundred','hasta':'there.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[3] = {  # formato B - la tarjeta ORDERS que se completa
 'acentos': ['seizing.','order.','page.','red.','underdosing','Twenty-seven'],
 'overlays': [
  {'tipo':'orden','titulo':'ORDERS','filas':[['Loading dose','Loading'],['Diluted in ? mL','?'],['Over ? minutes','?']],'y':420,'desde':'textbook','hasta':'work.'},
  {'tipo':'mito','mito':'You need more information','realidad':'You need the order','y':420,'desde':'You','hasta':'order.'},
  {'tipo':'orden','titulo':'ONE PAGE PER PROTOCOL','filas':[['How you recognize it','recognize'],['What you order first','order first'],['What you give, and when','give'],['What not to do, in red','not to do']],'y':380,'desde':'recognize','hasta':'help.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'180 protocols - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[4] = {  # formato D - 30 segundos contra 20 minutos
 'acentos': ['minutes.','seconds.','order','red.','Twenty-seven'],
 'overlays': [
  {'tipo':'nota','valor':'20','etiqueta':'minutes in the textbook','y':380,'desde':'Index,','hasta':'minutes.'},
  {'tipo':'nota','valor':'30','etiqueta':'seconds on one page','y':380,'desde':'opens','hasta':'seconds.'},
  {'tipo':'pagina','titulo':'Chest pain','reconoces':['4 AM, tearing pain','Radiating to the back'],'gravedad':['Pressure in both arms','EKG before anything'],'orden':['Rate first','Then pressure','CT angio now'],'nunca':['Do not thrombolyze a dissection'],'antes':['Second troponin','The call made'],'y':180,'desde':'This','hasta':'room.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'180 protocols - one payment','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[5] = {  # formato A - las tres perlas
 'acentos': ['first.','potassium,','92.','Calcium.','red.','Twenty-seven'],
 'overlays': [
  {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'00:08','y':230,'desde':'Three','hasta':'wrong'},
  {'tipo':'orden','titulo':'1 - DKA','filas':[['Potassium before insulin','before insulin'],['The potassium kills, not the sugar','kills']],'y':420,'desde':'DKA.','hasta':'sugar.'},
  {'tipo':'orden','titulo':'2 - COPD','filas':[['Target 88 to 92','88 to 92'],['Not a hundred','Not']],'y':420,'desde':'COPD','hasta':'him.'},
  {'tipo':'orden','titulo':'3 - POTASSIUM OF 7','filas':[['Calcium first','Calcium'],['Then into the cell','cell'],['Out of the body last','last']],'y':420,'desde':'Potassium','hasta':'last.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'180 protocols - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[6] = {  # formato C - mito vs realidad
 'acentos':['risk.','worse,','kills','wrong.','Twenty-seven'],
 'overlays': [
  {'tipo':'mito','mito':'A COPD patient at 100 percent is a win','realidad':'It is a risk. Target 88 to 92','y':400,'desde':'Myth:','hasta':'92.'},
  {'tipo':'mito','mito':'He stopped wheezing, so he is better','realidad':'A silent chest is worse, not better','y':400,'desde':'asthmatic','hasta':'better.'},
  {'tipo':'mito','mito':'Low sodium gets corrected fast','realidad':'Ceiling of 8 to 10 in 24 hours','y':400,'desde':'sodium','hasta':'hours.'},
  {'tipo':'placa','numero':'180','bajada':'adult protocols, one per page','y':640,'desde':'page','hasta':'trouble.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[7] = {  # formato D - mira como es por dentro
 'acentos':['Hyperkalemia.','labs.','Calcium.','red:','Twenty-seven'],
 'overlays': [
  {'tipo':'pagina','titulo':'Hyperkalemia','reconoces':['Weakness, dialysis patient','Renal patient, "just tired"'],'gravedad':['Peaked T waves, wide QRS','EKG before the labs'],'orden':['Protect the heart: calcium','Move it into the cell','Get it out of the body'],'nunca':['Do not wait for the lab to treat the EKG'],'antes':['Repeat EKG','Potassium rechecked','The call made'],'y':180,'desde':'This','hasta':'made.'},
  {'tipo':'placa','numero':'180','bajada':'same layout every time','y':640,'desde':'eighty.','hasta':'look.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[8] = {  # formato C - el ranking
 'acentos':['Four.','Five.','two.','One.','Ten.','Twenty-seven'],
 'overlays': [
  {'tipo':'nota','valor':'4','etiqueta':'the textbook','y':420,'desde':'textbook','hasta':'Four.'},
  {'tipo':'nota','valor':'5','etiqueta':'the app on your phone','y':420,'desde':'app','hasta':'Five.'},
  {'tipo':'nota','valor':'2','etiqueta':'texting your attending at 4 AM','y':420,'desde':'Texting','hasta':'two.'},
  {'tipo':'nota','valor':'1','etiqueta':'googling it','y':420,'desde':'Googling','hasta':'One.'},
  {'tipo':'nota','valor':'10','etiqueta':'no guesswork','y':420,'desde':'Emergency','hasta':'Ten.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'180 protocols - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[9] = {  # formato A - el veterano
 'acentos':['anything.','infection','first.','bathroom.','Twenty-seven'],
 'overlays': [
  {'tipo':'nota_voz','ini':'DR','rotulo':'35 years in the ED','reloj':'00:10','y':230,'desde':'Thirty-five','hasta':'shift.'},
  {'tipo':'orden','titulo':'WHAT I WISH SOMEBODY HAD TOLD ME','filas':[['A normal EKG rules out nothing','rules out nothing'],['New confusion is infection','infection'],['Know what comes first','first']],'y':400,'desde':'Chest','hasta':'first.'},
  {'tipo':'placa','numero':'180','bajada':'protocols, one page each','y':640,'desde':'protocols,','hasta':'order.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
 ]}

P[10] = { # formato B - la objecion del precio
 'acentos':['wait,','cents','coffee','red,','payment.'],
 'overlays': [
  {'tipo':'triage','rotulo':'4 AM','items':['The patient cannot wait','The nurse waits for the order','You are doing the math'],'y':330,'desde':'standing','hasta':'order.'},
  {'tipo':'orden','titulo':'DO THE MATH','filas':[['180 protocols','180'],['15 cents each','15 cents'],['Less than the coffee downstairs','coffee']],'y':420,'desde':'Twenty-seven','hasta':'downstairs.'},
  {'tipo':'orden','titulo':'THE ONES THAT SHOW UP AT 4 AM','filas':[['Sepsis - Hyperkalemia','Sepsis'],['DKA - Stroke','DKA'],['Tension pneumo - Ruptured ectopic','Tension pneumo']],'y':420,'desde':'Sepsis.','hasta':'them.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'One','hasta':0},
 ]}

json.dump({str(k): v for k,v in P.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'planes.json'),'w'), indent=1)
print('planes:', len(P))
