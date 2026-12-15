import os
from pathlib import Path

TEXT = """THE ONE-CELL PIVOT: category totals, no pivot table, no dragging

Paste into D2 (Excel 365 / Sheets):
=LET(a,FILTER(A2:B100,A2:A100<>""),c,SORT(UNIQUE(INDEX(a,0,1))),HSTACK(c,MAP(c,LAMBDA(x,SUMIF(INDEX(a,0,1),x,INDEX(a,0,2))))))

Example (A:B in, D:E out):
Category | Amount      ->  Books  | 15
Food     | 12          ->  Food   | 20
Travel   | 40          ->  Travel | 50
Food     | 8
Books    | 15
Travel   | 10

When to use: weekly expense, sales or ticket dumps where you would rebuild a pivot table or hand-write one SUMIF per category; add rows and it rebuilds itself.

Error checklist:
- #SPILL!: clear below/right of D2; the result needs room to spill.
- Total too low: amounts stored as text ("12") are ignored by SUMIF; reformat B as numbers.
- Rows missing: extend A2:B100 over all data; blank categories drop out, blank amounts = 0.
- Duplicate-looking rows: "Food " vs "Food" differ; trim trailing spaces in A.
- #NAME?: pre-365 Excel lacks LET/MAP/HSTACK; use Microsoft 365 or Sheets."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
