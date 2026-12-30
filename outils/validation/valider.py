# -*- coding: utf-8 -*-
"""Contrôle un fichier Flash-ANC, sans rien modifier.

Usage, avec le Python de QGIS :  python-qgis-ltr.bat valider.py fichier.gml   (ou fichier.gpkg)

Deux contrôles : les outils de conversion (toutes les règles obligatoires), puis le schéma XSD de la version 1.0.
Le contrôle XSD demande lxml et, la première fois, le réseau (schémas GML de l'OGC). S'il ne peut pas se faire, c'est dit.
Code de sortie : 0 conforme, 1 refusé, 2 contrôle incomplet."""
import re, sys, tempfile, urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ICI / "outils" / "conversion")); sys.dont_write_bytecode = True
import gpkg_vers_gml as gv, gml_vers_gpkg as gg

XSD = ICI / "schemas" / "1.0" / gv.XSD
CACHE = Path(tempfile.gettempdir()) / "flash_anc_schemas"


def controle_outil(fichier):
    """(accepté, phrases) : ce que disent les outils de conversion."""
    phrases = []
    with tempfile.TemporaryDirectory() as d:
        try:
            if Path(fichier).suffix.lower() == ".gpkg": gv.convertir(fichier, Path(d) / "lu.gml", avis=phrases)
            else: gg.convertir(fichier, Path(d) / "lu.gpkg", avis=phrases, nouveautes=phrases)
        except (gv.Refus, gg.Erreurs) as e:
            return False, [str(x) for x in (e.args[0] if isinstance(e.args[0], list) else [e.args[0]])]
    return True, list(dict.fromkeys(phrases))


def schema():
    """Le schéma XSD chargé. Les schémas importés sont téléchargés une fois, puis repris du dossier temporaire."""
    from lxml import etree

    class Ogc(etree.Resolver):
        def resolve(self, url, _id, contexte):
            if not url.startswith(("http://", "https://")): return None
            copie = CACHE / re.sub(r"[^\w.-]", "_", url.split("//", 1)[1])
            if not copie.exists():
                CACHE.mkdir(exist_ok=True)
                with urllib.request.urlopen(url.replace("http://", "https://", 1), timeout=30) as r: octets = r.read()
                copie.write_bytes(octets)
            return self.resolve_string(copie.read_bytes(), contexte, base_url=url)

    lecteur = etree.XMLParser(); lecteur.resolvers.add(Ogc())
    return etree.XMLSchema(etree.parse(str(XSD), lecteur))


def plus_recent(fichier):
    """True pour un GML d'une version 1.x plus récente : le XSD 1.0 ne sait pas le juger, et ne doit pas le faire refuser."""
    m = re.search(rb"VersionModele>\s*(1)\.([0-9]+)\s*<", Path(fichier).read_bytes())
    return bool(m) and int(m.group(2)) > int(gv.VERSION.split(".")[1])


def controle_xsd(fichier, charge):
    """(accepté, première erreur). charge : le résultat de schema()."""
    from lxml import etree
    try: doc = etree.parse(str(fichier), etree.XMLParser(resolve_entities=False, no_network=True))
    except etree.XMLSyntaxError as e: return False, "XML mal formé : %s" % e
    return (True, "") if charge.validate(doc) else (False, str(charge.error_log[0].message))


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    fichier = Path(sys.argv[1])
    if not fichier.is_file(): sys.exit("fichier introuvable : %s" % fichier)
    bon, phrases = controle_outil(fichier)
    print("Outils : %s" % ("accepté" if bon else "REFUSÉ")); print("".join(" - %s\n" % p for p in phrases), end="")
    complet = True
    try:
        charge = schema()
        with tempfile.TemporaryDirectory() as d:
            gml = fichier
            if fichier.suffix.lower() == ".gpkg" and bon: gml = Path(d) / "lu.gml"; gv.convertir(fichier, gml)
            if gml.suffix.lower() != ".gpkg" and plus_recent(gml):
                print("Schéma XSD : sans objet (fichier d'une version 1.x plus récente que ce schéma)")
            elif gml.suffix.lower() != ".gpkg":
                ok, erreur = controle_xsd(gml, charge); bon &= ok
                print("Schéma XSD : %s" % ("accepté" if ok else "REFUSÉ : " + erreur))
    except Exception as e:    # lxml absent, pas de réseau, schéma illisible : on le dit, sans faux succès
        complet = False; print("Schéma XSD : NON CONTRÔLÉ (%s)" % e)
    sys.exit(1 if not bon else 0 if complet else 2)
