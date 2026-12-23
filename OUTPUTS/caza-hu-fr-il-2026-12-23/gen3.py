IL=["ספר דיגיטלי","ישירות למייל","תשלום חד פעמי","להורדה מיידית","PDF","מבחן חינם","ערכה דיגיטלית","קלפים","להדפסה","בונוסים"]
HU=["letölthető","PDF","egyszeri fizetés","bónusz","e-könyv","kártya","nyomtatható","születési dátum","30 napos garancia","ingyenes teszt"]
W=['2026-12-08..2026-12-23','2026-10-01..2026-12-07']
with open('frases3.tsv','w') as f:
  for i in range(10):
    for w,win in enumerate(W):
      for p,L in (('IL',IL),('HU',HU)): f.write(f"{p}x{i}{w}\t{p}\tvideo\te\t{L[i]}\t{win}\n")
