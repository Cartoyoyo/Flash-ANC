# -*- coding: utf-8 -*-
"""Fabrique identite_visuelle/ : logos, badges, WebP, bannières, signature et présentation PDF.

Usage :  python fabrique_identite.py DOSSIER_DES_POLICES
Il faut : fontTools, Pillow, playwright (avec un navigateur Chromium : Brave, Chrome ou Edge) et, dans DOSSIER_DES_POLICES,
Montserrat-ExtraBold.ttf, Montserrat-Bold.ttf et Montserrat-SemiBold.ttf (https://github.com/JulietaUla/Montserrat, licence OFL).
Les textes sont convertis en tracés : les fichiers s'affichent à l'identique sur tous les postes."""
import base64, html, io, os, shutil, sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

ICI = Path(__file__).resolve().parents[2]
SORTIE = ICI / "identite_visuelle"
POLICES = Path(sys.argv[1])
FONTES = {g: TTFont(POLICES / ("Montserrat-%s.ttf" % n)) for g, n in ((800, "ExtraBold"), (700, "Bold"), (600, "SemiBold"))}
VERSION = "1.01"    # la livraison affichée sur les badges ; le format écrit dans les fichiers reste 1.0

NUIT, EAU, TURQUOISE, MENTHE, ECLAIR, ARDOISE, GRIS = "#103B5C", "#087FA8", "#00A58F", "#00B6A0", "#FFD347", "#476579", "#F1F6F8"
DEPOT = "github.com/Cartoyoyo/Flash-ANC"

GOUTTE = "M110 10C91 40 29 103 29 143C29 188 65 218 110 218C155 218 191 188 191 143C191 103 129 40 110 10Z"
REFLET = "M110 10C91 40 29 103 29 143C29 188 65 218 110 218C70 182 70 123 110 10Z"
BOLT = "M128 57L72 136L107 136L91 181L151 108L115 108Z"
NOEUDS = ((128, 57), (91, 181))


# ------------------------------------------------------------------ texte en tracés
def largeur(texte, graisse, taille, espace=0.0):
    f = FONTES[graisse]; cmap, avances = f.getBestCmap(), f["hmtx"]; k = taille / f["head"].unitsPerEm
    return sum(avances[cmap[ord(c)]][0] * k + espace for c in texte) - (espace if texte else 0)


def texte(t, x, y, graisse, taille, couleur, espace=0.0, ancre="debut"):
    f = FONTES[graisse]; cmap, glyphes, avances = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]; k = taille / f["head"].unitsPerEm
    x -= {"debut": 0, "milieu": largeur(t, graisse, taille, espace) / 2, "fin": largeur(t, graisse, taille, espace)}[ancre]
    plume = SVGPathPen(glyphes, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    for c in t:
        nom = cmap[ord(c)]
        glyphes[nom].draw(TransformPen(plume, (k, 0, 0, -k, x, y)))
        x += avances[nom][0] * k + espace
    return '<path fill="%s" d="%s"/>' % (couleur, plume.getCommands())


def marque(x, y, taille, flash=NUIT, anc=TURQUOISE, ancre="debut"):
    """« FLASH-ANC » en deux couleurs."""
    e = -taille * 3 / 88
    total = largeur("FLASH", 800, taille, e) + e + largeur("-ANC", 800, taille, e)
    x -= {"debut": 0, "milieu": total / 2, "fin": total}[ancre]
    return texte("FLASH", x, y, 800, taille, flash, e) + texte("-ANC", x + largeur("FLASH", 800, taille, e) + e, y, 800, taille, anc, e)


# ------------------------------------------------------------------ symbole
def symbole(x=0, y=0, echelle=1.0, couleur=None, nom="s"):
    """La goutte et l'éclair, dans un repère de 220 x 228. couleur : version d'une seule teinte, l'éclair est ajouré."""
    ouvre = '<g transform="translate(%g,%g) scale(%g)">' % (x, y, echelle)
    if couleur:
        trous = '<path d="%s" fill="#000" stroke="#000" stroke-width="4" stroke-linejoin="round"/>' % BOLT + "".join('<circle cx="%d" cy="%d" r="9" fill="#000"/>' % p for p in NOEUDS)
        return (ouvre + '<mask id="m%s" maskUnits="userSpaceOnUse" x="0" y="0" width="220" height="228"><rect width="220" height="228" fill="#fff"/>%s</mask>' % (nom, trous)
                + '<path d="%s" fill="%s" mask="url(#m%s)"/>' % (GOUTTE, couleur, nom) + "".join('<circle cx="%d" cy="%d" r="4.5" fill="%s"/>' % (p + (couleur,)) for p in NOEUDS) + "</g>")
    return (ouvre + '<linearGradient id="g%s" x1="0%%" y1="0%%" x2="100%%" y2="100%%"><stop offset="0%%" stop-color="%s"/><stop offset="100%%" stop-color="%s"/></linearGradient>' % (nom, EAU, MENTHE)
            + '<path d="%s" fill="url(#g%s)"/><path d="%s" fill="#FFFFFF" opacity="0.10"/>' % (GOUTTE, nom, REFLET)
            + '<path d="%s" fill="%s" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round"/>' % (BOLT, ECLAIR)
            + "".join('<circle cx="%d" cy="%d" r="9" fill="#FFFFFF"/><circle cx="%d" cy="%d" r="4.5" fill="%s"/>' % (p + p + (NUIT,)) for p in NOEUDS) + "</g>")


def svg(l, h, corps, titre="Flash-ANC", fond=None):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-labelledby="titre">\n<title id="titre">%s</title>\n%s%s\n</svg>\n'
            % (l, h, l, h, html.escape(titre), '<rect width="%d" height="%d" fill="%s"/>' % (l, h, fond) if fond else "", corps))


def ligne(x1, x2, y, couleur):
    return ('<path d="M%g %gH%g" stroke="%s" stroke-width="2" stroke-linecap="round"/><circle cx="%g" cy="%g" r="4" fill="%s"/><circle cx="%g" cy="%g" r="4" fill="%s"/>'
            % (x1, y, x2, couleur, x1, y, couleur, x2, y, couleur))


# ------------------------------------------------------------------ logos
def horizontal(flash=NUIT, anc=TURQUOISE, signature=ARDOISE, trait=TURQUOISE, mono=None, nom="h"):
    return (symbole(15, 5, 1.0, mono, nom) + marque(240, 135, 88, flash, anc)
            + texte("MODÈLE D'ÉCHANGE OUVERT", 245, 180, 600, 21, signature, 3.5) + ligne(247, 724, 201, trait))


def logos():
    large = horizontal()
    vertical = (symbole(150, 0, 1.0, nom="v") + marque(260, 325, 80, ancre="milieu")
                + texte("MODÈLE D'ÉCHANGE OUVERT", 260, 368, 600, 21, ARDOISE, 3.5, "milieu") + ligne(100, 420, 390, TURQUOISE))
    return {"flash_anc_horizontal": (840, 240, large),
            "flash_anc_vertical": (520, 402, vertical),
            "flash_anc_symbole": (240, 240, symbole(10, 6, 1.0, nom="c")),
            "flash_anc_fond_sombre": (840, 240, horizontal(flash="#E6EDF3", signature="#9DB4C3", nom="d")),
            "flash_anc_blanc": (840, 240, horizontal("#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF", "b")),
            "flash_anc_monochrome": (840, 240, horizontal(NUIT, NUIT, NUIT, NUIT, NUIT, "n"))}


# ------------------------------------------------------------------ badges
def petit_symbole():
    """Goutte et éclair du badge « Compatible » proposé."""
    return ('<path d="M43 11C36 22 18 40 18 53C18 68 29 77 43 77C57 77 68 68 68 53C68 40 50 22 43 11Z" fill="%s"/>' % MENTHE
            + '<path d="M49 25L31 50L42 50L37 65L56 41L45 41Z" fill="%s" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round"/>' % ECLAIR)


def cadre(l, corps):
    return '<rect x="1" y="1" width="%d" height="86" rx="14" fill="%s"/>' % (l - 2, NUIT) + petit_symbole() + corps


def badge_niveau(role, accent):
    """Niveau de compatibilité : la version est toujours écrite. L'accent de couleur ne porte aucune information à lui seul."""
    l_texte = max(largeur("FLASH-ANC", 800, 24), largeur(role, 700, 13, 1.5))
    trait = max(246, int(81 + l_texte + 20)); l = trait + 94
    corps = (texte("FLASH-ANC", 81, 39, 800, 24, "#FFFFFF") + texte(role, 82, 62, 700, 13, "#52E3CD", 1.5)
             + '<line x1="%d" y1="17" x2="%d" y2="71" stroke="#FFFFFF" stroke-opacity="0.25"/>' % (trait, trait)
             + texte("v" + VERSION, trait + 46, 52, 700, 23, "#FFFFFF", ancre="milieu")
             + '<rect x="81" y="70" width="46" height="4" rx="2" fill="%s"/>' % accent)
    return l, 88, cadre(l, corps)


def badge_membre(lignes):
    """lignes : [(texte, y, graisse, taille, couleur, espacement)]"""
    l = max(290, int(81 + max(largeur(t, g, s, e) for t, _y, g, s, _c, e in lignes) + 22))
    return l, 88, cadre(l, "".join(texte(t, 81, y, g, s, c, e) for t, y, g, s, c, e in lignes))


def badges():
    haut = lambda role, sous: badge_membre([("FLASH-ANC", 34, 800, 22, "#FFFFFF", 0), (role, 56, 700, 13, "#52E3CD", 1.5), (sous, 73, 600, 10.5, "#B8CBD8", 0)])
    return {"import_%s" % VERSION.replace(".", "_"): badge_niveau("LECTURE", "#4FA9E8") + ("Flash-ANC %s : lecture" % VERSION,),
            "export_%s" % VERSION.replace(".", "_"): badge_niveau("ÉCRITURE", "#3CC27A") + ("Flash-ANC %s : écriture" % VERSION,),
            "compatible_%s" % VERSION.replace(".", "_"): badge_niveau("COMPATIBLE", "#9B7BE0") + ("Compatible Flash-ANC version %s" % VERSION,),
            "interoperabilite_verifiee_%s" % VERSION.replace(".", "_"): badge_niveau("INTEROPÉRABILITÉ VÉRIFIÉE", ECLAIR) + ("Flash-ANC %s : interopérabilité vérifiée" % VERSION,),
            "contributeur": haut("CONTRIBUTEUR", "Modèle d'échange ouvert") + ("Contributeur Flash-ANC",),
            "partenaire": haut("PARTENAIRE", "Pour un ANC interopérable") + ("Partenaire Flash-ANC",),
            "site_pilote": haut("SITE PILOTE", "Expérimentation terrain") + ("Site pilote Flash-ANC",),
            "utilisateur": badge_membre([("NOUS UTILISONS", 25, 700, 11, "#52E3CD", 1.5), ("FLASH-ANC", 53, 800, 24, "#FFFFFF", 0), ("Échange ouvert de données ANC", 72, 600, 10.5, "#B8CBD8", 0)])
                           + ("Nous utilisons Flash-ANC",)}


# ------------------------------------------------------------------ communication
ACCROCHE = ("Modèle géographique standardisé d'échange de données", "d'assainissement non collectif (ANC) ouvert")    # deux lignes


def communication():
    github = (symbole(530, 70, 1.0, nom="gh") + marque(640, 420, 110, ancre="milieu") + texte(ACCROCHE[0], 640, 482, 600, 27, ARDOISE, 0, "milieu") + texte(ACCROCHE[1], 640, 518, 600, 27, ARDOISE, 0, "milieu")
              + ligne(340, 940, 550, TURQUOISE) + texte(DEPOT, 640, 594, 600, 22, EAU, 0.5, "milieu"))
    linkedin = (symbole(330, 70, 1.12, nom="li") + marque(610, 200, 104) + texte(ACCROCHE[0], 614, 250, 600, 24, ARDOISE) + texte(ACCROCHE[1], 614, 282, 600, 24, ARDOISE) + ligne(616, 1400, 314, TURQUOISE)
                + texte(DEPOT, 614, 352, 600, 20, EAU, 0.5))
    signature = (symbole(8, 12, 0.55, nom="sm") + marque(150, 68, 42) + texte("NOUS UTILISONS FLASH-ANC", 152, 96, 700, 12, ARDOISE, 2)
                 + texte(DEPOT, 152, 122, 600, 13, EAU))
    return {"banniere_github": (1280, 640, github), "banniere_linkedin": (1584, 396, linkedin), "signature_mail": (520, 150, signature)}


PRESENTATION = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Flash-ANC, présentation</title><style>
@page{size:A4;margin:16mm}body{font:11.5pt/1.5 "Segoe UI",Arial,sans-serif;color:#1f2328;margin:0}
h1{margin:0 0 8mm}h1 img{width:120mm}h2{font-size:15pt;color:#103B5C;border-bottom:2px solid #00A58F;padding-bottom:1mm;margin:8mm 0 3mm}
table{border-collapse:collapse;width:100%%}td,th{border:1px solid #c9d6de;padding:2mm 3mm;text-align:left;vertical-align:top}th{background:#F1F6F8;color:#103B5C}
.chapeau{font-size:14pt;color:#476579}.badges img{height:16mm;margin:0 3mm 3mm 0}.page{break-before:page}.note{background:#F1F6F8;border-left:4px solid #087FA8;padding:3mm 5mm}
</style></head><body>
<h1><img src="%(logo)s" alt="Flash-ANC"></h1>
<p class="chapeau">Modèle géographique standardisé d'échange de données d'assainissement non collectif (ANC) ouvert, entre les bureaux d'études, les prestataires et les SPANC.</p>
<h2>Le problème</h2>
<p>Autour d'une même installation, le bureau d'études, le prestataire et le SPANC dessinent la même chose. Ce dessin circule en PDF ou sur papier : celui qui le reçoit le redessine et ressaisit les données.</p>
<h2>La solution</h2>
<ul><li><b>Une codification</b> : un code unique par type d'ouvrage et de conduite.</li><li><b>Un dessin commun</b> : une icône par ouvrage, un trait par conduite.</li>
<li><b>Deux fichiers</b> : un GeoPackage pour travailler dans QGIS, un GML pour échanger entre logiciels.</li></ul>
<h2>Qui échange quoi</h2>
<table><tr><th>Acteur</th><th>Ce qu'il peut envoyer</th><th>Ce qu'il y gagne</th></tr>
<tr><td>Bureau d'études</td><td>Le schéma de la filière étudiée</td><td>Partir de l'existant, sans tout redessiner</td></tr>
<tr><td>Prestataire</td><td>Le schéma relevé sur le terrain ou après travaux</td><td>Savoir où sont les ouvrages, et rendre un travail directement utilisable</td></tr>
<tr><td>SPANC</td><td>Le schéma qu'il possède</td><td>Une base homogène, sans ressaisie</td></tr></table>
<h2 class="page">Les niveaux de compatibilité</h2>
<p class="badges">%(badges)s</p>
<table><tr><th>Niveau</th><th>Ce que le logiciel sait faire</th></tr><tr><td>Lecture</td><td>Importer un GML Flash-ANC</td></tr><tr><td>Écriture</td><td>Produire un GML valide</td></tr>
<tr><td>Compatible</td><td>Importer et exporter</td></tr><tr><td>Interopérabilité vérifiée</td><td>Réussir les essais d'échange publics du projet</td></tr></table>
<h2>Où en est le projet</h2>
<p class="note">Flash-ANC est un <b>modèle géographique standardisé ouvert</b>, d'application volontaire, sans reconnaissance officielle. Ce n'est pas un standard du CNIG. Aucun logiciel métier publié ne lit encore le format.</p>
<p>Le dépôt, les fichiers d'exemple et les contributions : <b>%(depot)s</b></p>
</body></html>"""


def ecrire(dossier, nom, contenu):
    (SORTIE / dossier).mkdir(parents=True, exist_ok=True)
    p = SORTIE / dossier / (nom + ".svg"); p.write_text(contenu, "utf-8"); return p


def navigateur(p):
    for exe in (os.path.join(os.environ.get(v, ""), c) for v in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")
                for c in (r"BraveSoftware\Brave-Browser\Application\brave.exe", r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")):
        if os.path.isfile(exe):
            return p.chromium.launch(executable_path=exe, headless=True)
    return p.chromium.launch(headless=True)


def main():
    from playwright.sync_api import sync_playwright
    for d in ("logos", "badges", "png", "webp", "communication"):    # seuls dossiers fabriqués ici : les documents .md restent
        shutil.rmtree(SORTIE / d, ignore_errors=True)
    L = {n: (l, h, ecrire("logos", n, svg(l, h, c))) for n, (l, h, c) in logos().items()}
    B = {n: (l, h, ecrire("badges", n, svg(l, h, c, titre))) for n, (l, h, c, titre) in badges().items()}
    C = {n: (l, h, ecrire("communication", n, svg(l, h, c, fond="#FFFFFF"))) for n, (l, h, c) in communication().items()}
    uri = lambda p: "data:image/svg+xml;base64," + base64.b64encode(p.read_bytes()).decode()

    with sync_playwright() as p:
        b = navigateur(p); pg = b.new_page()

        def image(source, l, h, largeur_png, cible):
            haut = round(largeur_png * h / l)
            cible.parent.mkdir(parents=True, exist_ok=True)
            pg.set_viewport_size({"width": largeur_png, "height": haut})
            pg.set_content('<body style="margin:0"><img src="%s" style="display:block;width:%dpx;height:%dpx"></body>' % (uri(source), largeur_png, haut))
            pg.wait_for_function("document.images[0].complete"); vue = Image.open(io.BytesIO(pg.screenshot(omit_background=True)))
            if cible.suffix == ".webp":
                vue.save(cible, lossless=True, quality=100, method=6)
            else:    # les bannières restent en PNG : des services et des messageries refusent le WebP
                vue.convert("RGB").quantize(256, dither=Image.Dither.NONE).save(cible, optimize=True)

        for taille in (32, 64, 128, 256, 512, 1024):
            noms = ["flash_anc_symbole"] + ([n for n in L if n != "flash_anc_symbole"] if taille >= 256 else [])
            for n in noms:
                l, h, source = L[n]; image(source, l, h, taille, SORTIE / "webp" / str(taille) / (n + ".webp"))
        for n, (l, h, source) in B.items():
            image(source, l, h, 2 * l, SORTIE / "webp" / "badges" / (n + ".webp"))
        for n, (l, h, source) in C.items():
            image(source, l, h, l, SORTIE / "communication" / (n + ".png"))
        niveaux = [n for n in B if n[0] in "iec" and n != "contributeur"]
        pg.set_content(PRESENTATION % {"logo": uri(L["flash_anc_horizontal"][2]), "depot": DEPOT,
                                       "badges": "".join('<img src="%s" alt="%s">' % (uri(B[n][2]), n) for n in niveaux)})
        pg.wait_for_function("[...document.images].every(i => i.complete)")
        pg.pdf(path=str(SORTIE / "communication" / "presentation.pdf"), prefer_css_page_size=True, print_background=True)
        b.close()
    print("identité visuelle :", len(L), "logos,", len(B), "badges,", len(list((SORTIE / "webp").rglob("*.webp"))), "WebP,", len(C), "fichiers de communication et la présentation")


if __name__ == "__main__":
    main()
