import json, os
P1 = [
  {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'00:06','y':250,'desde':'Chest','hasta':'phone.'},
  {'tipo':'triage','rotulo':'BED 3','items':['Male, 68','Tearing chest pain','Radiating to the back'],'y':300,'desde':'Nobody','hasta':'left.'},
  {'tipo':'orden','titulo':'IN THIS ORDER','filas':[['Rate first','Rate'],['Then pressure','pressure'],['CT angio now','CT angio']],'y':420,'desde':'Rate','hasta':'now.'},
  {'tipo':'placa','numero':'180','bajada':'protocols, one page each','y':640,'desde':'protocols','hasta':'call.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
]
AC1 = ['dissection,','Stop.','kill','first,','180','Twenty-seven']
P = {}
P[11] = {'acentos': AC1 + ['test'], 'overlays': P1}
P[12] = {'acentos': AC1 + ['wrong'], 'overlays': P1}
P[13] = {'acentos': AC1 + ['name.'], 'overlays':
  [{'tipo':'orden','titulo':'THE ORDER','filas':[['The nurse knows the answer','nurse'],['The order has your name on it','your name']],'y':420,'desde':'The','hasta':'name.'}] + P1}
P[14] = {'acentos': ['Stop.','potassium.','heart.','first.','180','Twenty-seven'], 'overlays': [
  {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'00:05','y':250,'desde':'Glucose','hasta':'fast.'},
  {'tipo':'triage','rotulo':'BED 5','items':['Female, 24','Glucose 600, ketones high','No potassium yet'],'y':300,'desde':'Nobody','hasta':'yet.'},
  {'tipo':'mito','mito':'Insulin goes first','realidad':'Potassium before insulin','y':420,'desde':'pushes','hasta':'heart.'},
  {'tipo':'orden','titulo':'IN THIS ORDER','filas':[['Fluids first','Fluids'],['Then the potassium','potassium'],['Under 3.3, insulin waits','waits']],'y':420,'desde':'Fluids','hasta':'it.'},
  {'tipo':'placa','numero':'180','bajada':'protocols, one page each','y':640,'desde':'protocols','hasta':'call.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
]}
P[15] = {'acentos': ['Stop.','sugar?','stroke.','first,','180','Twenty-seven'], 'overlays': [
  {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'00:04','y':250,'desde':'Send','hasta':'tonight.'},
  {'tipo':'triage','rotulo':'BED 2 - STROKE CODE','items':['Male, 72','Right side weak','Cannot get the words out'],'y':300,'desde':'Seventy-two.','hasta':'CT.'},
  {'tipo':'mito','mito':'It is a stroke, run to CT','realidad':'A glucose of 40 looks the same','y':420,'desde':'glucose','hasta':'speech.'},
  {'tipo':'orden','titulo':'IN THIS ORDER','filas':[['Fingerstick first','Fingerstick'],['Correct the sugar','sugar'],['Then the scanner','scanner']],'y':420,'desde':'Fingerstick','hasta':'disappear.'},
  {'tipo':'placa','numero':'180','bajada':'protocols, one page each','y':640,'desde':'protocols','hasta':'call.'},
  {'tipo':'cierre','viejo':'$97','nuevo':'$27','linea':'one payment - PDF instantly','y':560,'desde':'Twenty-seven','hasta':0},
]}
json.dump({str(k): v for k,v in P.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'planes.json'),'w'), indent=1)
print('planes', len(P))
