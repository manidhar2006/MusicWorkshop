#!/usr/bin/env python
"""Build report/Final_Report.pdf from the markdown chapters.

Pipeline: markdown -> HTML (python-markdown + pymdown arithmatex)
          -> KaTeX + Paged.js in headless Chrome (build/render.js) -> PDF.
Usage:  python report/build_report.py            (from the project root)
Needs:  pip install markdown pymdown-extensions
        cd report/build && npm install puppeteer-core katex pagedjs
        Google Chrome or Microsoft Edge installed.
"""
import glob, html, os, re, subprocess, sys
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, "chapters")
BUILD = os.path.join(HERE, "build")
OUT_HTML = os.path.join(BUILD, "report.html")
OUT_PDF = os.path.join(HERE, "Final_Report.pdf")

TITLE = "Sonifying the Heart"
SUBTITLE = "Inner Emotion Detection from ECG through Music"
CHAIN = "ECG data → Heartbeats → Music → Emotion"
TEAM = ["Chervith Reddy (2024101076)", "Manidhar Sukasi (2023101067)", "Sathwik Reddy (2024121002)"]
COURSE = "Music Workshop"
DATE = "30 November 2026"

# chapters 01-13, then 14 references, then 15 appendices
FILES = sorted(glob.glob(os.path.join(CH, "[0-9][0-9]_*.md")))


def md_to_html(text):
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "attr_list", "pymdownx.arithmatex"],
        extension_configs={"pymdownx.arithmatex": {"generic": True}},
    )
    return md.convert(text)


def figurize(h):
    """One or more <p><img></p> followed by <p><em>Figure ...</em></p> -> <figure>."""
    pat = re.compile(r'((?:<p><img [^>]+></p>\s*)+)<p><em>(Figure .*?)</em></p>', re.S)

    def rep(m):
        imgs = re.findall(r'<img [^>]+>', m.group(1))
        return '<figure>' + ''.join(imgs) + '<figcaption><em>' + m.group(2) + '</em></figcaption></figure>'
    h = pat.sub(rep, h)
    # table captions: <p><em>Table x.y. ...</em></p> (placed after the table)
    h = re.sub(r'<p><em>(Table \d+\.\d+\..*?)</em></p>', r'<p class="tcap"><em>\1</em></p>', h, flags=re.S)
    return h


def build():
    os.makedirs(BUILD, exist_ok=True)
    sections, toc = [], []
    n = 0
    for f in FILES:
        text = open(f, encoding="utf-8").read()
        h = figurize(md_to_html(text))
        base = os.path.basename(f)
        cls = "chapter" + (" backmatter" if base[:2] in ("14", "15") else "")

        def add_id(m):
            nonlocal n
            n += 1
            lvl, inner = m.group(1), m.group(2)
            plain = html.unescape(re.sub(r"<[^>]+>", "", inner))
            # contents: chapter level only, plus the appendix headings
            if lvl == "1" or base[:2] == "15":
                toc.append((int(lvl), plain, f"s{n}"))
            return f'<h{lvl} id="s{n}">{inner}</h{lvl}>'

        h = re.sub(r"<h([12])>(.*?)</h\1>", add_id, h, flags=re.S)
        sections.append(f'<section class="{cls}">{h}</section>')

    toc_html = ['<section class="tocpage"><h1 class="toc-title">Contents</h1><ul class="toc">']
    for lvl, t, i in toc:
        toc_html.append(f'<li class="l{lvl}"><a href="#{i}">{html.escape(t)}</a></li>')
    toc_html.append("</ul></section>")

    cover = f"""<section class="cover">
<div class="cv-top">{html.escape(COURSE)}</div>
<div class="cv-title">{html.escape(TITLE)}</div>
<p class="cv-sub">{html.escape(SUBTITLE)}</p>
<p class="cv-chain">{html.escape(CHAIN)}</p>
<p class="cv-label">Final project report</p>
<ul class="cv-team">{''.join(f'<li>{html.escape(t)}</li>' for t in TEAM)}</ul>
<p class="cv-date">{DATE}</p>
</section>"""

    css = open(os.path.join(BUILD, "report.css"), encoding="utf-8").read()
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{html.escape(TITLE)}</title>
<link rel="stylesheet" href="node_modules/katex/dist/katex.min.css">
<style>{css}</style></head><body>
{cover}
{''.join(toc_html)}
{''.join(sections)}
</body></html>"""
    open(OUT_HTML, "w", encoding="utf-8").write(doc)
    print("wrote", OUT_HTML, f"({len(toc)} toc entries)")


def render():
    r = subprocess.run(["node", os.path.join(BUILD, "render.js"), OUT_HTML, OUT_PDF], cwd=BUILD)
    if r.returncode:
        sys.exit("render failed")


if __name__ == "__main__":
    build()
    if "--html-only" not in sys.argv:
        render()
