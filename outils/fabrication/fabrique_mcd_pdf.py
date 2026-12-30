# -*- coding: utf-8 -*-
"""Fabrique specification/modele_conceptuel.pdf (A3) à partir de modele_conceptuel.md.

Usage :  python fabrique_mcd_pdf.py
Il faut : markdown-it-py et playwright (avec un navigateur Chromium : Brave, Chrome ou Edge), et un accès à Internet pour Mermaid."""
import html, os, re, tempfile
from pathlib import Path

from markdown_it import MarkdownIt
from playwright.sync_api import sync_playwright

from fabrique_identite_navigateur import navigateur

ICI = Path(__file__).resolve().parents[2]
DEPOT = "https://github.com/Cartoyoyo/Flash-ANC/blob/main/specification/"    # les liens du PDF mènent au dépôt, jamais à un dossier du poste
PAGE = """<!doctype html><meta charset="utf-8"><title>Flash-ANC, modèle conceptuel</title><style>
@page{size:A3 portrait;margin:14mm}body{font:10.5pt/1.45 "Segoe UI",Arial,sans-serif;color:#1f2328;margin:0}
h1{font-size:22pt;color:#103B5C;margin:0 0 4mm}h2{font-size:15pt;color:#103B5C;border-bottom:2px solid #00A58F;margin:6mm 0 3mm}h3{font-size:13pt;color:#103B5C;break-after:avoid;margin:6mm 0 3mm}p{break-after:avoid}tr{break-inside:avoid}
table{border-collapse:collapse;width:100%%}td,th{border:1px solid #c9d6de;padding:1.5mm 2.5mm;text-align:left;vertical-align:top}th{background:#F1F6F8}
a{color:inherit;text-decoration:none}h2:nth-of-type(2){break-before:page}pre.mermaid{margin:0 0 4mm;text-align:center;break-inside:avoid}pre.mermaid svg{max-height:340mm;height:auto}p strong{color:#103B5C}
</style>%s
<script type="module">import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
mermaid.initialize({startOnLoad:false,theme:"neutral",maxTextSize:200000});
mermaid.run().then(() => document.body.dataset.fini = "oui").catch(e => document.body.dataset.fini = "erreur " + (e.message || e.str || e));</script>"""


def main():
    texte = (ICI / "specification" / "modele_conceptuel.md").read_text("utf-8")
    texte = re.sub(r"<!--.*?-->|\[Version A3 à imprimer\]\(modele_conceptuel\.pdf\)", "", texte, flags=re.S)
    md = MarkdownIt("commonmark").enable("table")
    corps = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', lambda m: '<pre class="mermaid">%s</pre>' % m.group(1), md.render(texte), flags=re.S)
    corps = re.sub(r'href="(?!https?:|#)', 'href="' + DEPOT, corps)
    with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
        source = Path(d) / "mcd.html"; source.write_text(PAGE % corps, "utf-8")
        b = navigateur(p); pg = b.new_page(); pg.goto(source.as_uri())
        pg.wait_for_function("document.body.dataset.fini", timeout=90000)
        etat = pg.evaluate("document.body.dataset.fini"); assert etat == "oui", etat
        pg.pdf(path=str(ICI / "specification" / "modele_conceptuel.pdf"), prefer_css_page_size=True, print_background=True)
        b.close()
    assert b"file:" not in (ICI / "specification" / "modele_conceptuel.pdf").read_bytes(), "le PDF contient un chemin du poste"
    print("modele_conceptuel.pdf écrit")


if __name__ == "__main__":
    main()
