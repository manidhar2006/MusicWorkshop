# Sonifying the Heart: Final Deliverables

Music Workshop final project. We turn an ECG into music and estimate the emotion that music expresses (**ECG data → Heartbeats → Music → Emotion**). R-R intervals from public PhysioNet recordings drive a rule-based melody and arrangement. A valence/arousal model then reads the emotion from musical cues. We test whether steady and irregular (AFib) rhythms give reliably different music and emotion estimates, and we report a listening study. The system is a proof of concept, not a medical device.

| Folder | Contents |
|---|---|
| `presentation/` | Final deck `Sonifying_the_Heart_Final_v2.pptx` and its PDF export |
| `report/Final_Report.pdf` | Final report |
| `report/source/` | Report sources: `chapters/*.md` (01–15), `figures/*.png`, `BUILD.md` |
| `scripts/` | `build_report.py` (report → PDF), `build_deck_v2.py` (deck restyle) |
| `PLAN.md` | Final-project plan |

## Rebuilding

**Report** (see `report/source/BUILD.md`): `pip install markdown pymdown-extensions`, then in `build/` run `npm install puppeteer-core katex pagedjs`, then run `python report/build_report.py`. It needs Node.js and Chrome or Edge. The script converts the chapters to HTML and renders the PDF in headless Chrome (KaTeX + Paged.js). It expects `chapters/` and a `build/` folder (`render.js`, `report.css`) beside it. Those build helpers live in the original working folder and are not archived here.

**Deck:** `py -3.14 build_deck_v2.py <original.pptx> <out.pptx>` (needs `python-pptx` and Pillow). It restyles the pre-design deck into v2 and writes `slide_map.json` next to the output. The pre-design input deck is not archived here.

Scripts are archived unchanged from the working folder.
