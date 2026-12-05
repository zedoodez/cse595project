# Human label check (test set, 150 cases)

Files:

- `GUIDE.md` rules for the annotators (English and Chinese). Send it with the spreadsheet.
- `labels_A.csv`, `labels_B.csv` the same 150 cases in two different orders, one file per annotator. The label and the condition are
  not shown.
- `key.json` maps item numbers to case ids. Do not send it.

Steps:

1. Send `GUIDE.md` and `labels_A.csv` to annotator A, `GUIDE.md` and `labels_B.csv` to annotator B. They fill the `label` column
   with `1`, `2` or `U` and return the file as CSV.
2. Put the two filled files back here under the same names and run `python3 src/agree.py`. It writes `labels_C.csv` with the cases
   on which A and B differ.
3. A third person labels `labels_C.csv` with the same guide. Put it back here and run `python3 src/agree.py` again.
4. Results are in `report/agree.md` and `report/agree.json`: agreement, Cohen's kappa, and how often the final human label equals the
   generated label. Run `python3 src/report.py` to put them in the report.
