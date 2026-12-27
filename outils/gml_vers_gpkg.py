# -*- coding: utf-8 -*-
"""Convertit un GML d'échange Flash-ANC en GeoPackage Flash-ANC, avec les icônes et les listes de choix du modèle.

Usage, avec le Python de QGIS :  python-qgis-ltr.bat gml_vers_gpkg.py entree.gml sortie.gpkg
Le GML est contrôlé en entier avant l'écriture. S'il y a une erreur, elles sont toutes affichées et aucun fichier n'est créé.
Un fichier de sortie qui existe déjà n'est jamais remplacé.
"""
import os, re, shutil, sys
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gpkg_vers_gml as gv

MODELE = Path(__file__).resolve().parent.parent / "telechargement" / "flash_anc_modele.gpkg"
GML, XLINK, ANC = "{http://www.opengis.net/gml/3.2}", "{http://www.w3.org/1999/xlink}", "{%s}" % gv.NS
TABLE = {c: t for t, (c, _e) in gv.CLASSES.items()}
CHAMP = {n: (c, u) for c, (n, u) in gv.ELEMENTS.items()}
LIEN = {n: c for c, n in gv.LIENS.items()}
LISTE = {"precision_xy": "precision", "precision_z": "precision"}
FORME = {"anc_canalisation": ("LineString", 2), "anc_contour": ("Polygon", 4)}

class Erreurs(Exception): pass

def nombres(e, mini):
    v = [float(x) for x in (e.text or "").split()] if e is not None else []
    if len(v) % 2 or len(v) < 2 * mini or any(x != x or abs(x) == float("inf") for x in v): raise ValueError("coordonnées incorrectes")
    return ", ".join("%r %r" % (v[i], v[i + 1]) for i in range(0, len(v), 2))

def geometrie(e, table):
    forme, mini = FORME.get(table, ("Point", 1)); g = e.find(GML + forme)
    if g is None: raise ValueError("géométrie %s attendue" % forme)
    if not re.search(r"(^|[:/])2154$", g.get("srsName", "")): raise ValueError("projection autre que EPSG:2154")
    if g.get("srsDimension", "2") != "2": raise ValueError("coordonnées en 2D attendues")
    if forme == "Point": return "POINT (%s)" % nombres(g.find(GML + "pos"), 1)
    if forme == "LineString": return "LINESTRING (%s)" % nombres(g.find(GML + "posList"), 2)
    return "POLYGON (%s)" % ", ".join("(%s)" % nombres(a.find(GML + "LinearRing/" + GML + "posList"), 4) for a in g.findall(GML + "exterior") + g.findall(GML + "interior"))

def lire(entree, champs, listes):
    """Renvoie [(table, valeurs, wkt)] ou lève Erreurs. champs[table] = {nom: (type, obligatoire)} ; listes[liste] = codes."""
    brut = Path(entree).read_bytes()
    if b"<!DOCTYPE" in brut or b"<!ENTITY" in brut: raise Erreurs(["DOCTYPE et entités XML refusés"])
    ancienne = next((a for a in gv.LISIBLES if (gv.NS[:-len(gv.VERSION)] + a + '"').encode() in brut), None)   # fichier d'une version plus ancienne : même contenu, autre adresse
    if ancienne: brut = brut.replace((gv.NS[:-len(gv.VERSION)] + ancienne + '"').encode(), (gv.NS + '"').encode())
    try: racine = ET.fromstring(brut)
    except ET.ParseError as x: raise Erreurs(["XML illisible : %s" % x])
    if racine.tag != GML + "FeatureCollection": raise Erreurs(["ce fichier n'est pas une collection GML 3.2"])
    ko, objets, table_de, contour_de, liens = [], [], {}, {}, []
    for m in racine.iter(GML + "featureMember"):
        for o in m:
            nom = o.tag.split("}")[-1]
            if not o.tag.startswith(ANC): ko.append("%s : objet qui n'appartient pas à Flash-ANC %s" % (nom, gv.VERSION)); continue
            if nom == "Metadonnees":
                v = o.findtext(ANC + "VersionModele")
                if v != (ancienne or gv.VERSION): ko.append("version du modèle : %s, au lieu de %s" % (v, ancienne or gv.VERSION))
                continue
            if nom not in TABLE: ko.append("%s : classe inconnue" % nom); continue
            table, i = TABLE[nom], o.get(GML + "id", ""); ou = "%s %s" % (nom, i or "sans identifiant"); vals, wkt, info = {}, None, champs[table]
            if not i: ko.append(ou)
            elif i in table_de: ko.append("%s : identifiant en double" % ou)
            table_de[i] = table; vals["id"] = i[2:] if re.match("id.", i) else i
            for e in o:
                n = e.tag.split("}")[-1]; t = (e.text or "").strip()
                if n in ("geometriesupplementaire", *LIEN):
                    h = e.get(XLINK + "href", "")
                    if not h.startswith("#"): ko.append("%s : lien %s incorrect" % (ou, n)); continue
                    liens.append((ou, n, h[1:]))
                    if n == "geometriesupplementaire":
                        if h[1:] in contour_de: ko.append("%s : contour déjà pris par un autre ouvrage" % ou)
                        contour_de[h[1:]] = vals["id"]
                    elif LIEN[n] in info: vals[LIEN[n]] = h[3:] if re.match("#id.", h) else h[1:]
                    else: ko.append("%s : lien %s non prévu" % (ou, n))
                    continue
                if n in ("Geometrie", "Surface2D"):
                    try: wkt = geometrie(e, table)
                    except (ValueError, AttributeError) as x: ko.append("%s : %s" % (ou, x))
                    continue
                c, u = CHAMP.get(n, (None, None))
                if c not in info: ko.append("%s : élément %s non prévu" % (ou, n)); continue
                if c in vals: ko.append("%s : élément %s en double" % (ou, n)); continue
                if not t: ko.append("%s : élément %s vide" % (ou, n)); continue
                if u and e.get("uom") != u: ko.append("%s : %s en « %s », unité attendue « %s »" % (ou, n, e.get("uom"), u)); continue
                codes = listes.get(table + ".type" if c == "type" else LISTE.get(c, c))
                if codes and t not in codes: ko.append("%s : code inconnu « %s » dans %s" % (ou, t, n)); continue
                try: vals[c] = gv.jour(t) if c in gv.DATES else info[c][0](t)
                except ValueError: ko.append("%s : %s n'est pas %s valable (%s)" % (ou, n, "une date" if c in gv.DATES else "un nombre", t))
            if wkt is None and not any(ou in k for k in ko): ko.append("%s : pas de géométrie" % ou)
            objets.append((table, vals, wkt, i, ou))
    for ou, n, cible in liens:
        attendu = table_de.get(cible)
        if attendu is None: ko.append("%s : %s mène à un objet absent (%s)" % (ou, n, cible))
        elif n == "filiere" and attendu != "anc_filiere" or n == "geometriesupplementaire" and attendu != "anc_contour" or n.startswith("ouvrage") and attendu in ("anc_filiere", "anc_contour", "anc_canalisation"): ko.append("%s : %s mène à un objet du mauvais type (%s)" % (ou, n, cible))
    for table, vals, _w, i, ou in objets:
        if table == "anc_contour" and i in contour_de: vals["id_ouvrage"] = contour_de[i]
        for c, (_t, obl) in champs[table].items():
            if ancienne and table == "anc_filiere" and c in gv.SIGNATURE: continue   # ces versions ne demandaient pas qui a dessiné
            if obl and c not in vals and not any(ou in k and "code inconnu" in k for k in ko): ko.append("%s : %s manque" % (ou, "aucun ouvrage ne désigne ce contour, id_ouvrage" if c == "id_ouvrage" else c))
    if not objets: ko.append("aucune donnée Flash-ANC dans ce fichier")
    if ko: raise Erreurs(ko)
    return [(t, v, w) for t, v, w, _i, _o in objets]

def permettre_vides(couche):
    """Fichier 0.1 ou 0.2 : on ne sait pas qui a dessiné ni quand. Les deux champs restent vides, à remplir ensuite ; rien n'est inventé."""
    from osgeo import ogr
    d = couche.GetLayerDefn()
    for c in gv.SIGNATURE:
        n = d.GetFieldIndex(c)
        if n >= 0 and not d.GetFieldDefn(n).IsNullable():
            f = ogr.FieldDefn(c, d.GetFieldDefn(n).GetType()); f.SetNullable(True); couche.AlterFieldDefn(n, f, ogr.ALTER_NULLABLE_FLAG)

def convertir(entree, sortie, modele=MODELE):
    from osgeo import gdal, ogr
    ogr.UseExceptions(); sortie = Path(sortie)
    if sortie.exists(): raise Erreurs(["%s existe déjà : choisissez un autre nom" % sortie])
    ds = gdal.OpenEx(str(modele), gdal.OF_VECTOR | gdal.OF_READONLY); T = {ogr.OFTInteger: int, ogr.OFTReal: float}; champs, listes = {}, {}
    for table in gv.CLASSES:
        d = ds.GetLayerByName(table).GetLayerDefn(); champs[table] = {f.GetName(): (T.get(f.GetType(), str), not f.IsNullable()) for f in (d.GetFieldDefn(k) for k in range(d.GetFieldCount()))}
    for f in ds.GetLayerByName("anc_liste_valeurs"): listes.setdefault(f["liste"], set()).add(f["code"])
    ds = None; objets = lire(entree, champs, listes)
    tmp = sortie.with_name(sortie.stem + "_en_cours.gpkg"); shutil.copyfile(modele, tmp)
    try:
        ds = gdal.OpenEx(str(tmp), gdal.OF_VECTOR | gdal.OF_UPDATE)
        if any(t == "anc_filiere" and not all(v.get(c) for c in gv.SIGNATURE) for t, v, _w in objets): permettre_vides(ds.GetLayerByName("anc_filiere"))
        ds.StartTransaction()
        for table, vals, wkt in objets:
            c = ds.GetLayerByName(table); f = ogr.Feature(c.GetLayerDefn()); f.SetGeometry(ogr.CreateGeometryFromWkt(wkt))
            for k, v in vals.items(): f.SetField(k, v)
            c.CreateFeature(f)
        ds.CommitTransaction(); c = f = ds = None; os.rename(tmp, sortie)
    finally:
        c = f = ds = None
        if tmp.exists(): tmp.unlink()
    return len(objets)

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    try: print("%d objets écrits dans %s" % (convertir(*sys.argv[1:3]), sys.argv[2]))
    except Erreurs as x: print("Conversion refusée, %d erreur(s) :" % len(x.args[0])); print("\n".join(" - " + k for k in x.args[0])); sys.exit(1)
