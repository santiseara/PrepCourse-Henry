Q={'HU':[('u','impultienda azonnali'),('e','azonnali hozzáférés'),('e','lelkitárs'),('e','e-mailben'),('e','kortizol'),('e','teszt'),('e','hasi zsír'),('e','előző élet')],
'IL':[('u','impultienda גישה'),('e','גישה מיידית'),('e','נשמה תאומה'),('e','שאלון'),('e','לרדת במשקל'),('e','הכנסה נוספת'),('e','מדריך דיגיטלי'),('e','גלגול')],
'FR':[('u','impultienda vous'),('e','accès immédiat'),('e','âme sœur'),('e','faites le test'),('e','glande pinéale'),('e','revenu complémentaire'),('e','perdre du ventre'),('e','rituel')]}
W=['2026-12-13..2026-12-23','2026-11-25..2026-12-12','2026-09-15..2026-11-24']
with open('frases2.tsv','w') as f:
  for i in range(8):
    for w,win in enumerate(W):
      for p in ('HU','IL','FR'):
        m,q=Q[p][i]; f.write(f"{p}w{i}{w}\t{p}\tvideo\t{m}\t{q}\t{win}\n")
