"""Ricostruisce le pagine in ../sito partendo dai template.

Uso (dalla cartella principale del progetto):  python3 sorgenti/build.py
Modifica sempre i file *.template.html, mai direttamente quelli in sito/.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSET = ROOT / "asset"
OUT = ROOT.parent / "sito"
SUBS = {
    "__MANROPE__": "manrope.txt",          # font Manrope (woff2 base64)
    "__DMSERIF_I__": "dmserif_italic.txt",  # font DM Serif corsivo (woff2 base64)
    "__LOGO_PATHS__": "logo_paths.txt",     # logo vettoriale (path SVG)
    "__LEAVES__": "leaves_data.json",       # forme delle foglie per il logo 3D
    "__THREE__": "three.min.js",            # three.js r160
}
PAGES = {"index.template.html": "index.html", "privacy.template.html": "privacy.html", "grazie.template.html": "grazie.html"}

for src, dst in PAGES.items():
    html = (ROOT / src).read_text(encoding="utf-8")
    for token, file in SUBS.items():
        if token in html:
            html = html.replace(token, (ASSET / file).read_text(encoding="utf-8"))
    (OUT / dst).write_text(html, encoding="utf-8")
    print("creato sito/" + dst)
