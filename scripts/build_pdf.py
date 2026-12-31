#!/usr/bin/env python3
"""Build the downloadable PDF of the playbook from the markdown in docs/.

Usage:
    pip install markdown-it-py==3.0.0 pypdf==6.21.4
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
from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site/DeFi-GTM-Playbook.pdf"
BLOB = "https://github.com/firedintern/DeFi-GTM-Playbook/blob/main/"
SITE = "https://firedintern.github.io/DeFi-GTM-Playbook/"
P = "docs/protocols/"
PARTS = [
    ("The market", ["docs/01-market-snapshot.md"]),
    ("Case studies", [P + n + ".md" for n in (
        "aave", "lido", "morpho", "sky-maker", "spark", "eigencloud", "ethena", "maple-finance",
        "justlend", "ondo-finance", "etherfi", "uniswap", "curve", "pendle", "hyperliquid")]),
    ("Patterns and playbook", ["docs/15-synthesis.md", "docs/16-playbook.md", "docs/17-builders-guide.md"]),
    ("Reference", ["docs/appendix-b-glossary.md", "docs/appendix-c-risk-ladder.md"]),
]
FACTS = [("gtm_archetype", "Growth model"), ("main_channels", "Users come from"),
         ("incentive_style", "How it rewards users")]
PART_NOTES = {
    "Case studies": "Fifteen protocols, one by one: the problem each solved first, how it grew, "
                    "where its users come from, where it stands now and what to learn from it.",
    "Patterns and playbook": "What the fifteen have in common, the steps for a new protocol, "
                             "and which case studies to read for your situation.",
    "Reference": "The terms used in this report, and how to compare yields by the risk behind them.",
}
TAKEAWAY = "What to learn from it (our view)"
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


def market_rows():
    """The TVL table of the market snapshot, keyed by case study file."""
    rows = {}
    for line in (ROOT / PARTS[0][1][0]).read_text().splitlines():
        m = re.match(r"\| \[([^\]]+)\]\(protocols/([\w-]+)\.md\)", line)
        if m:
            cells = [re.sub(r" \([ab]\)", "", c.strip()) for c in line.strip("|").split("|")]
            rows[m[2]] = dict(name=m[1], july=cells[2], dec=cells[3], change=cells[4], peak=cells[5])
    return rows


def key_figures(meta, row):
    """The figures panel under a case study title."""
    peak, _, when = row["peak"].partition(" ")
    tiles = [("TVL, 29 Dec 2026", row["dec"]), ("TVL, 10 Jul 2026", row["july"]), ("Change", row["change"]),
             ("Peak TVL " + when, peak)]
    note = meta["tvl_snapshot"]
    if "DefiLlama" in note:
        note = "TVL: DefiLlama, same method on both dates." + note.partition(").")[2]
    else:  # no like-for-like history, so show only the figure we have
        tiles = [("TVL, latest", row["dec"])]
        note = "TVL: " + note + "."
    kpi = "".join(f"<div><b>{html.escape(v)}</b><span>{html.escape(k)}</span></div>" for k, v in tiles)
    facts = "".join(f"<tr><th>{label}</th><td>{html.escape(meta[k])}</td></tr>" for k, label in FACTS)
    return f'<div class="kpi">{kpi}</div><table class="facts">{facts}</table><p class="src">{html.escape(note)}</p>'


def tvl_chart(rows):
    """Bars for TVL now, with a tick for July. Same numbers as the table below it."""
    def num(text):
        m = re.search(r"\$([\d.]+)B", text)
        return float(m[1]) if m else None
    data = sorted(rows.values(), key=lambda r: -num(r["dec"]))
    top = max(max(num(r["dec"]), num(r["july"]) or 0) for r in data)
    out = ""
    for r in data:
        july = num(r["july"])
        tick = f'<i style="left:{july / top * 100:.2f}%"></i>' if july else ""
        out += (f'<div class="row"><span>{html.escape(r["name"])}</span><div class="bar">'
                f'<b style="width:{num(r["dec"]) / top * 100:.2f}%"></b>{tick}</div><em>{r["dec"]}</em></div>')
    return ('<figure class="chart"><figcaption>TVL by protocol, in US dollars'
            '<small><b></b>29 December 2026 <i></i>10 July 2026</small></figcaption>' + out +
            '<p class="src">Source: DefiLlama. Ondo is a Bitquery count with no like-for-like July figure. '
            'Hyperliquid is mostly trader collateral.</p></figure>')


def loop_diagram(code):
    """Turn a numbered growth loop from a code block into a diagram."""
    lines = [re.sub(r"^->\s*", "", x.strip()) for x in code.strip().splitlines()]
    title, steps, end, side = lines[0], [], "", ""
    for line in filter(None, lines[1:]):
        m = re.match(r"(\d+)\. (.+)", line)
        if m:
            steps.append(m[2])
        elif line.startswith("loops back"):
            end = line[0].upper() + line[1:].replace("back to 1", "back to step 1")
        elif re.match(r"\d also feeds", line):
            side = "Step " + line.replace("feeds ->", "feeds:")
        elif side:
            side += " " + line
        else:
            steps[-1] += " " + line
    if len(steps) < 3 or not end:
        sys.exit(f"cannot read growth loop: {title}")
    cells = ""
    for n, step in enumerate(steps, 1):
        head, paren, rest = step.partition(" (")
        detail = f"<span>{html.escape(rest[:-1] if rest.endswith(')') and rest.count('(') < rest.count(')') else paren + rest)}</span>" if paren else ""
        cells += f"<li><i>{n}</i><b>{html.escape(head)}</b>{detail}</li>"
    side = f"<p>{html.escape(side).replace('-&gt;', 'to')}</p>" if side else ""
    return (f'<figure class="loop"><figcaption>{html.escape(title)}</figcaption><ol>{cells}</ol>'
            f'<p class="back">{html.escape(end)}</p>{side}</figure>')


def chapter(path, included, eyebrow, rows):
    text = (ROOT / path).read_text()
    meta = {}
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if front:
        meta = {k: v.strip().strip('"') for k, v in
                (line.split(":", 1) for line in front[1].splitlines() if ":" in line)}
        text = text[front.end():]
        eyebrow += " / " + meta["category"]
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
    h1, body = re.match(r"\s*(<h1.*?</h1>)(.*)", body, re.S).groups()
    # "Name: what happened" titles get the name on its own line.
    h1 = re.sub(r">([^<:]+): ", r"><span>\1</span><u>: </u>", h1, count=1)
    h1 = re.sub(r">([^<(]+) \(([^<)]+)\)</h1>", r"><span>\1</span><u> (</u>\2<u>)</u></h1>", h1)
    body = re.sub(r"<pre><code>(.*?)</code></pre>", lambda m: loop_diagram(html.unescape(m[1])), body, flags=re.S)
    body = re.sub(r"\(\d{4}-\d{2}\)", r'<span class="date">\g<0></span>', body)
    body = re.sub(r"(<h2[^>]*>" + re.escape(TAKEAWAY) + r"</h2>.*?)(?=<h2|\Z)", r'<div class="take">\1</div>', body, flags=re.S)
    if meta:
        body = key_figures(meta, rows[file_id(path)]) + body
    elif path == PARTS[0][1][0]:
        body = body.replace("<table>", tvl_chart(rows) + '<table class="market">', 1)
    return title, (f'<section style="page:{page_name(path)}"><header class="open"><p>{html.escape(eyebrow)}</p>{h1}</header>'
                   f"{body}</section>")


def page_name(path):
    return "p-" + file_id(path)


def page_rules(running):
    """A running header per chapter. Chrome has no string-set, so each chapter gets a named page."""
    return "".join(f'@page {name}{{@top-right{{content:"{label}"}}}}' for name, label in running)


def fonts():
    out = []
    for name, family, weight in [("inter-400", "Inter", 400), ("inter-600", "Inter", 600),
                                 ("inter-700", "Inter", 700), ("plexmono-400", "Plex Mono", 400)]:
        data = base64.b64encode((ROOT / f"site/fonts/{name}.woff2").read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{family}";font-weight:{weight};'
                   f'src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "".join(out)


CSS = """
@page{size:A4;margin:20mm 17mm 15mm;
 @top-left{content:"DeFi GTM Playbook";font:600 7.4pt Inter,sans-serif;color:#123a2f;border-bottom:.5pt solid #b9cbc3;margin:0 0 4mm;vertical-align:bottom;padding-bottom:2mm}
 @top-center{content:"";border-bottom:.5pt solid #b9cbc3;margin:0 0 4mm;padding-bottom:2mm}
 @top-right{content:"";font:7.4pt Inter,sans-serif;color:#5d6572;border-bottom:.5pt solid #b9cbc3;margin:0 0 4mm;vertical-align:bottom;padding-bottom:2mm}
 @bottom-left{content:"EDITION";font:7.2pt "Plex Mono",monospace;color:#5d6572}
 @bottom-right{content:counter(page);font:600 8pt Inter,sans-serif;color:#123a2f}}
@page full{margin:0;@top-left{content:none}@top-center{content:none}@top-right{content:none}@bottom-left{content:none}@bottom-right{content:none}}
body{font:8.95pt/1.49 Inter,sans-serif;color:#16181d;margin:0;print-color-adjust:exact;-webkit-print-color-adjust:exact}
section,.toc{break-before:page}
.open{background:#123a2f;color:#fff;margin:0 0 4.5mm;padding:5.5mm 7mm 6mm}
.open p{font:7.8pt "Plex Mono",monospace;color:#b9cfc5;margin:0 0 3.5mm}
.open h1{font-size:16pt;line-height:1.2;letter-spacing:-.02em;font-weight:600;margin:0}
.open h1 span{display:block;font-size:26pt;font-weight:700;letter-spacing:-.03em;line-height:1.1;margin-bottom:1.5mm}
.open h1 u{position:absolute;font-size:1px;color:transparent}
.kpi{display:flex;border-top:1.2pt solid #123a2f;border-bottom:.5pt solid #cfd6d2;margin:0 0 3mm}
.kpi div{flex:1;padding:3mm 3mm 2.6mm 0}.kpi div+div{padding-left:4mm;border-left:.5pt solid #cfd6d2}
.kpi b{display:block;font-size:17pt;line-height:1.15;letter-spacing:-.02em;color:#123a2f}
.kpi span{font-size:7.4pt;color:#5d6572}
.src{font-size:7.2pt;color:#5d6572;margin:0 0 4mm}
h2{font-size:12.5pt;line-height:1.25;color:#123a2f;margin:5mm 0 1.8mm;padding-top:2.6mm;
 background:linear-gradient(#123a2f,#123a2f) 0 0/14mm 1.4pt no-repeat,linear-gradient(#cfd6d2,#cfd6d2) 0 0/100% .5pt no-repeat}
h3{font-size:10.5pt;margin:5mm 0 1.5mm}
h1,h2,h3,h4{break-after:avoid}
p{margin:0 0 2.2mm;orphans:3;widows:3}ul,ol{margin:0 0 3mm;padding-left:5mm}li{margin-bottom:1.2mm;orphans:2;widows:2}
li::marker{color:#1b4d3e}
a{color:#1b4d3e;text-decoration:underline;text-decoration-color:#b9cbc3;overflow-wrap:anywhere}
code{font:8.4pt "Plex Mono",monospace;overflow-wrap:anywhere}
blockquote{margin:0 0 3mm;padding-left:4mm;border-left:1.2pt solid #1b4d3e;color:#3d434e}
table{border-collapse:collapse;width:100%;font-size:7.8pt;line-height:1.4;margin:0 0 5mm;font-variant-numeric:tabular-nums}
th,td{text-align:left;vertical-align:top;padding:1.4mm 1.5mm;border-bottom:.4pt solid #dbe0dd;overflow-wrap:break-word}
thead{display:table-header-group}thead th{background:#123a2f;color:#fff;font-weight:600;vertical-align:bottom;border:0}
tbody tr:nth-child(even){background:#f4f7f5}tbody tr:last-child td{border-bottom:.8pt solid #123a2f}tr{break-inside:avoid}
td:first-child a,.date{white-space:nowrap}td:first-child a{font-weight:600;text-decoration:none}
p:has(+ul),p:has(+ol){break-after:avoid}
.market{font-size:7.3pt;break-before:page}.market :is(th,td):nth-child(n+3):nth-child(-n+5){text-align:right}
.facts{margin-bottom:2mm}.facts tr:nth-child(even){background:none}.facts tbody tr:last-child :is(th,td),.facts :is(th,td){border-bottom:.4pt solid #dbe0dd}
.facts th{width:36mm;padding-left:0;color:#5d6572;font-weight:400}.facts td{font-weight:600}
figure{margin:4mm 0 5mm;break-inside:avoid}
figcaption{font-size:8.6pt;font-weight:600;color:#123a2f;margin-bottom:3mm}
.loop{background:#f0f4f2;border-top:1.2pt solid #123a2f;padding:4mm 5mm 3mm}
.loop ol{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 6mm}
.loop li{position:relative;margin:0;background:#fff;border:.5pt solid #cfd6d2;padding:2.6mm 3mm;font-size:7.9pt;line-height:1.4}
.loop li i{font:7.4pt "Plex Mono",monospace;color:#1b4d3e;display:block;margin-bottom:.8mm}
.loop li b{display:block}.loop li span{color:#4b525e;display:block;margin-top:.6mm}
.loop li:not(:last-child,:nth-child(3n))::after{content:"";position:absolute;right:-4.1mm;top:50%;width:1.7mm;height:1.7mm;
 border:solid #1b4d3e;border-width:1pt 1pt 0 0;transform:translateY(-50%) rotate(45deg)}
.loop p{font-size:7.7pt;margin:2.6mm 0 0;color:#4b525e}.loop .back{color:#123a2f;font-weight:600}
.take{background:#f0f4f2;border-left:2.4pt solid #123a2f;padding:3.5mm 6mm 1.5mm;margin-top:5mm;break-inside:avoid}
.take h2{background:none;margin-top:0;padding-top:0}
.chart{border-top:1.2pt solid #123a2f;padding-top:3mm}
.chart figcaption{display:flex;justify-content:space-between}
.chart small{font-size:7.4pt;font-weight:400;color:#5d6572}
.chart small b{display:inline-block;width:3mm;height:2mm;background:#1b4d3e;margin-right:1.2mm}
.chart small i{display:inline-block;width:2pt;height:3mm;background:#c07a1f;margin:0 1.2mm -.5mm 3mm}
.chart .row{display:flex;align-items:center;font-size:7.8pt;line-height:1;height:5.3mm}
.chart .row span{width:30mm}.chart .row em{width:14mm;text-align:right;font-style:normal;font-weight:600;font-variant-numeric:tabular-nums}
.chart .bar{flex:1;position:relative;height:3.1mm;border-left:.6pt solid #8b938f}
.chart .bar b{position:absolute;left:0;top:0;bottom:0;background:#1b4d3e;border-radius:0 1mm 1mm 0}
.chart .bar i{position:absolute;top:-.7mm;bottom:-.7mm;width:2pt;background:#c07a1f;outline:.6pt solid #fff}
.chart .src{margin-top:2mm}
.full{page:full;box-sizing:border-box;width:210mm;height:297mm;padding:20mm 20mm 17mm;background:#123a2f;color:#fff;
 display:flex;flex-direction:column;overflow:hidden}
.full p{margin:0}.full a{color:#fff;text-decoration:none}
.full .top,.full .foot{display:flex;justify-content:space-between;font:8.6pt "Plex Mono",monospace;color:#b9cfc5}
.full .top{padding-bottom:4.5mm;border-bottom:.5pt solid #4d7265}
.full h1{font-size:60pt;line-height:1;letter-spacing:-.04em;margin:44mm 0 9mm}
.full .sub{font-size:16pt;line-height:1.42;color:#dce7e1;max-width:148mm}
.full .names{margin-top:auto;padding-top:5mm;border-top:.5pt solid #4d7265;columns:3;column-gap:8mm;font-size:11.5pt;line-height:1.85}
.full .foot{margin-top:11mm;padding-top:4.5mm;border-top:.5pt solid #4d7265}
.full .fine{font-size:7.8pt;line-height:1.5;color:#9db8ac;margin-top:4mm}
.part{break-before:page}.part h1,.end h1{font-size:44pt;margin-top:60mm}
.list{margin-top:auto}.list a,.toc li a{display:flex;gap:4mm}
.list a{padding:1.75mm 0;border-top:.5pt solid #2f5a4c;font-size:10pt;line-height:1.35}
.list i,.toc li i{font:8.4pt "Plex Mono",monospace;width:7mm;flex:none;padding-top:.3mm;color:#b9cfc5}
.list b,.toc li b{font-weight:400;flex:1}.list em,.toc li em{font-style:normal;font-variant-numeric:tabular-nums}
.end{break-before:page}.end dl{margin:auto 0 0;font-size:10.5pt;line-height:1.55}
.end dl div{display:flex;gap:8mm;padding:4mm 0;border-top:.5pt solid #4d7265}.end dt{width:38mm;flex:none;color:#b9cfc5}.end dd{margin:0}
.toc h1{font-size:30pt;letter-spacing:-.03em;color:#123a2f;margin:0 0 6mm}
.toc h2{font-size:10.5pt;display:flex;justify-content:space-between;margin:5.5mm 0 1mm}
.toc ul{list-style:none;padding:0;margin:0}.toc li{margin:0;border-bottom:.4pt solid #dbe0dd}
.toc a{text-decoration:none;color:#16181d}.toc li a{padding:1.25mm 0}.toc li i{color:#5d6572}.toc em,.toc h2 em{font-weight:600;font-style:normal;color:#123a2f}
"""


def find_chrome():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]
    for c in [os.environ.get("CHROME")] + [shutil.which(n) for n in names] + ["/opt/pw-browsers/chromium"]:
        if c and os.path.exists(c):
            return c
    sys.exit("Chrome or Chromium not found. Set CHROME to its path.")


def print_pdf(page):
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "playbook.html"
        src.write_text(page)
        OUT.unlink(missing_ok=True)
        run = subprocess.run([find_chrome(), "--headless", "--no-sandbox", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                              "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={OUT}",
                              src.as_uri()], capture_output=True, text=True, timeout=120)
    if not OUT.exists() or OUT.stat().st_size < 100_000:
        sys.exit(f"PDF was not built.\n{run.stderr[-1500:]}")
    pdf = PdfReader(OUT)
    return {name.lstrip("/"): pdf.get_destination_page_number(d) + 1 for name, d in pdf.named_destinations.items()}


def document(pages):
    """The whole report as HTML. `pages` maps heading ids to page numbers, for the contents."""
    included = {f for _, files in PARTS for f in files}
    edition = re.search(r"Edition (v\d+, \w+ \d{4})", (ROOT / "README.md").read_text())[1]
    stamp = edition.replace(", ", " / ")
    rows = market_rows()
    toc, body, running = "", "", []
    for number, (part, files) in enumerate(PARTS, 1):
        entries = ""
        sections = ""
        for n, f in enumerate(files, 1):
            eyebrow = f"Case study {n:02d}" if part == "Case studies" else part
            title, section = chapter(f, included, eyebrow, rows)
            head, colon, rest = title.partition(": ")
            running.append((page_name(f), f"{part} / " + re.sub(r" \(.+, .+\)$", "", head)))
            entries += (f'<a href="#{file_id(f)}"><i>{n:02d}</i><b>{html.escape(title)}</b>'
                        f"<em>{pages.get(file_id(f), 0)}</em></a>")
            sections += section
        toc += f"<h2>{part}<em>Part {number}</em></h2><ul>" + re.sub(r"(<a .*?</a>)", r"<li>\1</li>", entries) + "</ul>"
        if part in PART_NOTES:
            body += (f'<div class="full part"><div class="top"><span>Part {number}</span><span>{stamp}</span></div>'
                     f'<h1>{part}</h1><p class="sub">{PART_NOTES[part]}</p><div class="list">{entries}</div></div>')
        body += sections
    ids = set(re.findall(r'id="([^"]+)"', body))
    missing = [h for h in re.findall(r'href="#([^"]+)"', body + toc) if h not in ids]
    if missing:
        sys.exit(f"links to missing headings: {missing}")
    names = "".join(f"<div>{html.escape(re.search(r'^protocol: (.+)$', (ROOT / f).read_text(), re.M)[1].strip(chr(34)))}</div>"
                    for f in dict(PARTS)["Case studies"])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>DeFi GTM Playbook, {edition}</title>
<style>{fonts()}{CSS.replace("EDITION", stamp)}{page_rules(running)}</style></head><body>
<div class="full"><div class="top"><span>Research report</span><span>{stamp}</span></div>
<h1>DeFi GTM<br>Playbook</h1>
<p class="sub">How fifteen leading DeFi protocols went to market and grew, and what a new protocol can take from them.</p>
<div class="names">{names}</div>
<div class="foot"><a href="{SITE}">firedintern.github.io/DeFi-GTM-Playbook</a><span>Open source</span></div>
<p class="fine">Figures are point-in-time and will drift. Sources, corrections and open questions are in the
<a href="{BLOB}docs/appendix-e-claim-audit.md">claim audit</a> on GitHub. Research for strategy purposes, not investment advice.</p></div>
<div class="toc"><h1>Contents</h1>{toc}</div>{body}
<div class="full end"><div class="top"><span>About this report</span><span>{stamp}</span></div>
<h1>Check it,<br>correct it</h1>
<p class="sub">This report is open source. If a figure looks wrong, find a source and send a correction.</p>
<dl><div><dt>Figures</dt><dd>TVL is from DefiLlama on 29 December 2026 unless a different source or date is given. Figures will drift.</dd></div>
<div><dt>Sources</dt><dd>Claims link to their source in the text. The <a href="{BLOB}docs/appendix-e-claim-audit.md">claim audit</a>, on GitHub, lists corrections and open questions.</dd></div>
<div><dt>Our view</dt><dd>Lessons and explanations of why something worked are our judgment, not fact.</dd></div>
<div><dt>Use</dt><dd>Research for strategy purposes, not investment advice. Licensed under CC BY 4.0.</dd></div></dl>
<div class="foot"><a href="{SITE}">firedintern.github.io/DeFi-GTM-Playbook</a><span>Open source</span></div></div></body></html>"""


def main():
    # Chrome cannot print page numbers in a contents list, so print once to find them and again to show them.
    pages = print_pdf(document({}))
    final = print_pdf(document(pages))
    chapters = [file_id(f) for _, files in PARTS for f in files]
    if any(final.get(c) is None or final[c] != pages.get(c) for c in chapters):
        sys.exit("page numbers in the contents do not match the PDF")
    print(f"{OUT.relative_to(ROOT)}: {len(PdfReader(OUT).pages)} pages, {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
