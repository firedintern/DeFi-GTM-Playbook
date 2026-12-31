#!/usr/bin/env python3
"""Build the downloadable PDF of the playbook from the markdown in docs/.

Usage:
    pip install markdown-it-py==3.0.0
    python3 scripts/build_pdf.py

Writes site/DeFi-GTM-Playbook.pdf. The file is not committed: the Pages
workflow builds it on every deploy, so the download always matches the docs.
Needs Chrome or Chromium. Set CHROME to its path if it is not found.
"""
import base64
import html
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

from markdown_it import MarkdownIt

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site/DeFi-GTM-Playbook.pdf"
BLOB = "https://github.com/firedintern/DeFi-GTM-Playbook/blob/main/"
P = "docs/protocols/"
PARTS = [
    ("Overview", ["docs/01-market-snapshot.md"]),
    ("Case studies", [P + n + ".md" for n in (
        "aave", "lido", "morpho", "sky-maker", "spark", "eigencloud", "ethena", "maple-finance",
        "justlend", "ondo-finance", "etherfi", "uniswap", "curve", "pendle", "hyperliquid")]),
    ("Patterns and playbook", ["docs/15-synthesis.md", "docs/16-playbook.md", "docs/17-builders-guide.md"]),
    ("Reference", ["docs/appendix-b-glossary.md", "docs/appendix-c-risk-ladder.md"]),
]
FACTS = [("category", "Category"), ("gtm_archetype", "GTM archetype"), ("main_channels", "Main channels"),
         ("incentive_style", "Incentive style"), ("tvl_snapshot", "TVL")]
md = MarkdownIt("commonmark").enable("table")


def slug(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*]", "", text).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def file_id(path):
    return pathlib.PurePosixPath(path).stem


def relink(href, path, included):
    """Point links at the right place inside the PDF, or at GitHub if the page is not in it."""
    if re.match(r"[a-z]+:", href):
        return href
    target, _, anchor = href.partition("#")
    base = (ROOT / path).parent
    full = (base / target).resolve().relative_to(ROOT).as_posix() if target else path
    if full in included:
        return "#" + file_id(full) + ("--" + anchor if anchor else "")
    if not (ROOT / full).exists():
        sys.exit(f"broken link in {path}: {href}")
    return BLOB + full + ("#" + anchor if anchor else "")


def chapter(path, included):
    text = (ROOT / path).read_text()
    facts = ""
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if front:
        meta = dict(line.split(":", 1) for line in front[1].splitlines() if ":" in line)
        rows = "".join(f"<tr><th>{label}</th><td>{html.escape(meta[k].strip().strip(chr(34)))}</td></tr>"
                       for k, label in FACTS if k in meta)
        facts = f'<table class="facts">{rows}</table>'
        text = text[front.end():]
    tokens = md.parse(text)
    title = None
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            raw = tokens[i + 1].content
            if tok.tag == "h1" and title is None:
                title = re.sub(r"[`*]", "", raw)
                tok.attrSet("id", file_id(path))
            else:
                tok.attrSet("id", file_id(path) + "--" + slug(raw))
        for child in tok.children or []:
            if child.type == "link_open":
                child.attrSet("href", relink(child.attrGet("href"), path, included))
    body = md.renderer.render(tokens, md.options, {})
    body = re.sub(r"\(\d{4}-\d{2}\)", r'<span class="date">\g<0></span>', body)
    if facts:
        body = body.replace("</h1>", "</h1>" + facts, 1)
    return title, f"<section>{body}</section>"


def fonts():
    out = []
    for name, family, weight in [("inter-400", "Inter", 400), ("inter-600", "Inter", 600),
                                 ("inter-700", "Inter", 700), ("plexmono-400", "Plex Mono", 400)]:
        data = base64.b64encode((ROOT / f"site/fonts/{name}.woff2").read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{family}";font-weight:{weight};'
                   f'src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "".join(out)


CSS = """
@page{size:A4;margin:20mm 18mm 18mm;
 @bottom-left{content:"DeFi GTM Playbook";font:7.5pt Inter,sans-serif;color:#767d8a}
 @bottom-right{content:counter(page);font:7.5pt Inter,sans-serif;color:#767d8a}}
@page :first{margin:0;@bottom-left{content:""}@bottom-right{content:""}}
body{font:9.6pt/1.55 Inter,sans-serif;color:#16181d;margin:0}
section,.toc{break-before:page}
h1{font-size:20pt;line-height:1.15;letter-spacing:-.02em;margin:0 0 5mm}
h2{font-size:13pt;margin:7mm 0 2mm;padding-top:3mm;border-top:.4pt solid #cfccc4}
h3{font-size:10.5pt;margin:5mm 0 1.5mm}
h1,h2,h3,h4{break-after:avoid}
p{margin:0 0 2.6mm;orphans:3;widows:3}ul,ol{margin:0 0 3mm;padding-left:5mm}li{margin-bottom:1.5mm}
a{color:#1b4d3e;text-decoration:underline;text-decoration-color:#b9cbc3;overflow-wrap:anywhere}
code{font:8.4pt "Plex Mono",monospace;overflow-wrap:anywhere}
pre{background:#f4f2ee;padding:3.5mm;white-space:pre-wrap;break-inside:avoid;margin:0 0 4mm}
pre code{font-size:8pt;line-height:1.5}
blockquote{margin:0 0 3mm;padding-left:4mm;border-left:1.2pt solid #1b4d3e;color:#3d434e}
table{border-collapse:collapse;width:100%;font-size:7.9pt;line-height:1.4;margin:0 0 5mm}
th,td{text-align:left;vertical-align:top;padding:1.4mm 1.2mm;border-bottom:.4pt solid #e4e2dc;overflow-wrap:break-word}
thead{display:table-header-group}thead th{border-bottom:.8pt solid #16181d}tr{break-inside:avoid}
td:first-child a,.date{white-space:nowrap}p:has(+ul),p:has(+ol){break-after:avoid}
.facts{background:#f4f2ee}.facts th{width:30mm;color:#767d8a;font-weight:400}
.cover{box-sizing:border-box;width:210mm;height:296.8mm;padding:20mm 20mm 17mm;background:#123a2f;color:#fff;box-shadow:0 0 0 3mm #123a2f;
 display:flex;flex-direction:column;overflow:hidden;print-color-adjust:exact;-webkit-print-color-adjust:exact}
.cover p{margin:0}.cover a{color:#fff;text-decoration:none}
.cover .top,.cover .foot{display:flex;justify-content:space-between;font:8.6pt "Plex Mono",monospace;color:#b9cfc5}
.cover .top{padding-bottom:4.5mm;border-bottom:.5pt solid #4d7265}
.cover h1{font-size:60pt;line-height:1;letter-spacing:-.04em;margin:44mm 0 9mm}
.cover .sub{font-size:16pt;line-height:1.42;color:#dce7e1;max-width:148mm}
.cover .names{margin-top:auto;padding-top:5mm;border-top:.5pt solid #4d7265;columns:3;column-gap:8mm;font-size:11.5pt;line-height:1.85}
.cover .foot{margin-top:11mm;padding-top:4.5mm;border-top:.5pt solid #4d7265}
.cover .fine{font-size:7.8pt;line-height:1.5;color:#9db8ac;margin-top:4mm}
.toc h2{font-size:10.5pt}.toc ul{list-style:none;padding:0}.toc a{text-decoration:none;color:#16181d}
"""


def find_chrome():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]
    for c in [os.environ.get("CHROME")] + [shutil.which(n) for n in names] + ["/opt/pw-browsers/chromium"]:
        if c and os.path.exists(c):
            return c
    sys.exit("Chrome or Chromium not found. Set CHROME to its path.")


def main():
    included = {f for _, files in PARTS for f in files}
    edition = re.search(r"Edition (v\d+, \w+ \d{4})", (ROOT / "README.md").read_text())[1]
    toc, body = "", ""
    for part, files in PARTS:
        toc += f"<h2>{part}</h2><ul>"
        for f in files:
            title, section = chapter(f, included)
            toc += f'<li><a href="#{file_id(f)}">{html.escape(title)}</a></li>'
            body += section
        toc += "</ul>"
    ids = set(re.findall(r'id="([^"]+)"', body))
    missing = [h for h in re.findall(r'href="#([^"]+)"', body + toc) if h not in ids]
    if missing:
        sys.exit(f"links to missing headings: {missing}")
    names = "".join(f"<div>{html.escape(re.search(r'^protocol: (.+)$', (ROOT / f).read_text(), re.M)[1].strip(chr(34)))}</div>"
                    for f in dict(PARTS)["Case studies"])
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>DeFi GTM Playbook, {edition}</title>
<style>{fonts()}{CSS}</style></head><body>
<div class="cover"><div class="top"><span>Research report</span><span>{edition.replace(", ", " / ")}</span></div>
<h1>DeFi GTM<br>Playbook</h1>
<p class="sub">How fifteen leading DeFi protocols went to market and grew, and what a new protocol can take from them.</p>
<div class="names">{names}</div>
<div class="foot"><a href="https://firedintern.github.io/DeFi-GTM-Playbook/">firedintern.github.io/DeFi-GTM-Playbook</a><span>Open source</span></div>
<p class="fine">Figures are point-in-time and will drift. Sources, corrections and open questions are in the
<a href="{BLOB}docs/appendix-e-claim-audit.md">claim audit</a> on GitHub. Research for strategy purposes, not investment advice.</p></div>
<div class="toc"><h1>Contents</h1>{toc}</div>{body}</body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "playbook.html"
        src.write_text(page)
        OUT.unlink(missing_ok=True)
        run = subprocess.run([find_chrome(), "--headless", "--no-sandbox", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                              "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={OUT}",
                              src.as_uri()], capture_output=True, text=True, timeout=120)
    if not OUT.exists() or OUT.stat().st_size < 100_000:
        sys.exit(f"PDF was not built.\n{run.stderr[-1500:]}")
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
