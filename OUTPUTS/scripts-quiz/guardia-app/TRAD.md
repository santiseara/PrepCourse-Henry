# Translation brief: adult emergency medicine reference, for doctors

You are a native physician-translator. Source: trad/src/NN.tsv, one string per line: `id<TAB>English`. Write trad/<lang>/NN.tsv with the SAME ids,
one line each, `id<TAB>translation`, UTF-8, no extra lines, no quotes added, no HTML. Translate YOURSELF, reading and writing the text
(no translation API, no dictionary script). Write each file in one go with the Write tool (split a file in two writes with bash append only if it is too long).

Rules
1. It must read as if a native emergency physician wrote it: the wording of real order sheets in that country, telegraphic, the same length as the source or shorter.
   Informal/neutral register between colleagues; imperative or infinitive as is usual in local protocols. Not literal English.
2. NUMBERS ARE SACRED: every number, range, unit and frequency must be identical. Never convert, round or reorder. Do not write numbers as words or words as numbers
   (if the source says "one", write the word). Never add thousand separators (4000 stays 4000). Decimal comma where the country uses it (0.5 → 0,5).
   Same count of digits groups in and out: an automatic check compares them.
3. Units: mg, ml, kg, mEq, mmol, J stay in Latin script except Bulgarian and Ukrainian (мг, мл, кг, мкг, ммоль, г, Дж). "mcg" stays mcg (Bulgarian/Ukrainian мкг, Hebrew מק"ג, Greek mcg; Hebrew mg = מ"ג, ml = מ"ל, kg = ק"ג).
   "units" of insulin/heparin → the full safe local form (UI, IE, NE, U, j.m., יחידות, ЕД/IU as locally standard; never a bare "U" if it could be misread). /min and /h: use min and h in all languages except
   Bulgarian/Ukrainian (мин/хв, ч/год), Hebrew (דקה/שעה), Hungarian may use perc/óra, Turkish dk/sa.
4. Drugs: the INN name used in that country (Epinephrine → adrenaline/adrenalina/Adrenalin..., Norepinephrine → noradrenaline..., Albuterol → salbutamol, Acetaminophen → paracetamol,
   Meperidine → pethidine, Glyburide → glibenclamide, "Regular insulin" → rapid/soluble human insulin, "Saline 0.9%", "Glucose 5%"). Same name every time.
   "alt" names in brackets: give the other name a local doctor would know.
5. Routes with the local abbreviation doctors use (IV→ e.v./EV/i.v./iv./dożylnie/IV..., IM, SC, PO). Consistent everywhere.
6. Keep symbols · → ≥ ≤ < > ___ {n} {a} {b} as they are. "or X" pills keep the "or". Score names (CURB-65, HEART, qSOFA) stay. Keep accepted acronyms only if local doctors use them
   (e.g. ICU, ED, CT, PE, DKA → local equivalents).
7. Short UI labels must fit a phone button. "sev_*" labels are capitals.
8. Never leave English words that a local doctor would not use. Discharge lines ("Come back immediately if...") are addressed to the patient, plain and polite.
9. If the source itself looks clinically wrong, translate as is and mention it in your final report.

When finished run: `python3 i18n.py check <lang>` in the guardia-app folder. Fix every line reported as FALTA, NUM, UNIDAD, RITMO, LLAVE, BLANCOS or IGUAL that is a real mistake
(false alarms of the script, e.g. a legitimate local unit spelling, can stay: list them). Then re-read a random 10% as a native doctor. Do not edit any other file.
Final report: under 80 words.

## Update: the cards are ready
Files 08.tsv to 20.tsv (the 180 cards) are now in trad/src and final. After 01-07, translate 08-20 the same way (13 more files), then run the check once over everything and fix.
Context of the card strings: heading of a step, drug pill ("Drug · dose route"), short note, red warning (a mistake to avoid), "criterion → who to call", checklist item, search synonyms (kw: give the words a local doctor would type).
Work file by file without stopping to report in between.
