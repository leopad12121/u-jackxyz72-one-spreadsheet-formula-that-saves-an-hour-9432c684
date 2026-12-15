# Candidates — One Spreadsheet Formula That Saves an Hour

Gate: entry.txt 1-1000 chars, four parts (formula, tiny example table,
when-to-use line, error checklist). Judge order: formula truly works as
written, then manual work saved, then example clarity, then checklist traps.

1. Missing-items reconciler: =FILTER(A2:A,ISNA(MATCH(A2:A,B2:B,0))) — rows
   in list A absent from B. Works, but a one-list trick, narrower hour.
2. Duplicate flagger: =IF(COUNTIF($A$2:A2,A2)>1,"DUPE","") — simple, but
   still leaves the deleting to you.
3. One-cell pivot: LET+FILTER+UNIQUE+MAP/LAMBDA+SUMIF builds sorted category
   totals that rebuild as rows arrive. Replaces a pivot rebuild every week.
4. Email extractor: TEXTJOIN over FILTER/REGEXEXTRACT — Sheets-only regex,
   fails the Excel half of the brief.
5. Latest-row lookup: XLOOKUP with search_mode -1 — neat, one lookup only.
6. Running balance with spill: SCAN/LAMBDA over amounts — elegant, niche.
7. Top-5 auto-rank: TAKE(SORT(...),5) — saves minutes; ties break silently.
8. Days-overdue flag: NETWORKDAYS vs TODAY — a helper column most have.

Winner: #3 — the only candidate that deletes a whole recurring chore
(rebuilding the pivot / a SUMIF per category) and self-updates.
Runner-up #1 (correct, narrower). #4 rejected: not portable to Excel.

Revision pass: first draft ran 1090 chars (over gate) and used INDEX(a,,1),
which Sheets rejects; revised to INDEX(a,0,1) (valid in both), cut the
when-to-use line, and added the text-amount and trailing-space traps —
the two errors that silently corrupt totals rather than erroring.
Final text: 999 chars. Formula logic simulated locally on the
example rows: Books 15, Food 20, Travel 50 — matches the table.
