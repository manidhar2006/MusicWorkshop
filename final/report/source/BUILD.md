# Building report/Final_Report.pdf

From the project root:

```
python report/build_report.py
```

Checks (figures exist, citations match, Results numbers vs `examples_summary.csv`, provenance labels, no TODO):

```
python report/build/checks.py
```

**Pipeline.** `build_report.py` converts `report/chapters/NN_*.md` (in filename order: chapters 01–13, 14 references, 15 appendices) to HTML with python-markdown, then `build/render.js` opens it in headless Chrome (Edge as fallback), renders the equations with KaTeX, paginates with Paged.js (cover, contents, running header, page numbers), and prints `report/Final_Report.pdf`. Layout lives in `build/report.css` (A4, 2.5 cm margins, 11 pt serif, 1.15 spacing).

**One-time setup** (already done on this machine):

```
pip install markdown pymdown-extensions
cd report/build && npm install puppeteer-core katex pagedjs
```

Needs Node.js and Google Chrome or Microsoft Edge. No LaTeX or pandoc required. `--html-only` stops after writing `build/report.html`.

**Where to edit.** Title, team, course and date are constants at the top of `build_report.py`. The pre-cut chapter texts are kept in `report/chapters_full_backup/` (not used by the build).
