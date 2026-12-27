# -*- coding: utf-8 -*-
"""Fabrique telechargement/flash_anc.xsd (à partir du même modèle que le GeoPackage) et telechargement/flash_anc_exemple.gml.
Usage : python-qgis-ltr.bat fabrique_gml.py"""
import os, sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import fabrique_modele as fm, gpkg_vers_gml as gv
OUT = fm.ICI / "telechargement"; TYPE = {fm.T: "string", fm.R: "decimal", fm.N: "integer"}

def enum(nom, valeurs): return ['<simpleType name="%s"><restriction base="string">' % nom] + [" <enumeration value=%s><annotation><documentation>%s</documentation></annotation></enumeration>" % (quoteattr(a), escape(b)) for a, b in valeurs] + ["</restriction></simpleType>"]

def xsd():
    tt = list(fm.types()); commun = [c[0] for c in fm.COMMUN + fm.FIN]
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<schema xmlns="http://www.w3.org/2001/XMLSchema" xmlns:gml="http://www.opengis.net/gml/3.2" xmlns:anc="%s" targetNamespace="%s" elementFormDefault="qualified" version="%s">' % (gv.NS, gv.NS, gv.VERSION),
     "<annotation><documentation>Flash-ANC %s : schéma GML d'échange de l'assainissement non collectif. Proposition de géostandard, pas un standard du CNIG. Structure inspirée de StaR-Elec v1.02 (CNIG).</documentation></annotation>" % gv.VERSION,
     '<import namespace="http://www.opengis.net/gml/3.2" schemaLocation="http://schemas.opengis.net/gml/3.2.1/gml.xsd"/>']
    for k, v in fm.LISTES.items(): x += enum(k.title().replace("_", "") + "Value", v)
    # ce que la lecture refuse, le schéma le refuse aussi : texte vide, code INSEE mal formé, date avec fuseau
    for nom, base, motif in (("TexteNonVide", "string", r"[\s\S]*\S[\s\S]*"), ("CodeInsee", "string", gv.INSEE.pattern), ("JourSansFuseau", "date", r"[0-9]{4}-[0-9]{2}-[0-9]{2}")):
        x += ['<simpleType name="%sValue"><restriction base="%s">' % (nom, base), ' <pattern value=%s/>' % quoteattr(motif), "</restriction></simpleType>"]
    for nom, base, (mini, maxi) in (("Annee", "integer", gv.BORNES["annee_pose"]), ("EntierPositif", "integer", (0, gv.MAX))):
        x += ['<simpleType name="%sValue"><restriction base="%s"><minInclusive value="%d"/><maxInclusive value="%d"/></restriction></simpleType>' % (nom, base, mini, maxi)]
    for nom, mini in (("MesurePositive", 0), ("Mesure", -gv.MAX)):
        x += ['<complexType name="%sValue"><simpleContent><restriction base="gml:MeasureType"><minInclusive value="%d"/><maxInclusive value="%d"/><pattern value=%s/></restriction></simpleContent></complexType>' % (nom, mini, gv.MAX, quoteattr(gv.REEL.pattern))]
    x += ['<complexType name="MetadonneesType"><complexContent><extension base="gml:AbstractFeatureType"><sequence>', ' <element name="DateCreation" type="date"/>', ' <element name="Producteur" type="string" minOccurs="0"/>', ' <element name="VersionModele" type="string"/>', ' <element name="SRS" type="string"/>', "</sequence></extension></complexContent></complexType>", '<element name="Metadonnees" type="anc:MetadonneesType" substitutionGroup="gml:AbstractFeature"/>']
    for table, geom, champs in fm.SCHEMA:
        cl, elec = gv.CLASSES[table]; info = {c[0]: c for c in champs}; t = [y for y in tt if y["table"] == table]
        if t: x += enum(cl + "TypeValue", [(y["code"], y["libelle"]) for y in t])
        x += ['<element name="%s" type="anc:%sType" substitutionGroup="gml:AbstractFeature"><annotation><documentation>Classe StaR-Elec dont elle s\'inspire : %s</documentation></annotation></element>' % (cl, cl, elec), '<complexType name="%sType"><complexContent><extension base="gml:AbstractFeatureType"><sequence>' % cl]
        L = [c for c in gv.LIENS if c in info]; doc = lambda s: "<annotation><documentation>%s</documentation></annotation>" % escape(s)
        for c in L: x.append(' <element name="%s" type="gml:ReferenceType"%s>%s</element>' % (gv.LIENS[c], "" if info[c][2] else ' minOccurs="0"', doc(info[c][3])))
        if table not in ("anc_filiere", "anc_contour"): x.append(' <element name="geometriesupplementaire" type="gml:ReferenceType" minOccurs="0" maxOccurs="unbounded">%s</element>' % doc("Contour de l'ouvrage"))
        for c in gv.ordre(info):
            if c in L: continue
            n, u = gv.ELEMENTS[c]; liste = gv.liste_du_champ(table, c)
            ty = "anc:%sTypeValue" % cl if c == "type" else "anc:%sValue" % liste.title().replace("_", "") if liste in fm.LISTES else ("anc:Mesure%sValue" % ("" if c in gv.BORNES else "Positive")) if u else "anc:AnneeValue" if c == "annee_pose" else "anc:EntierPositifValue" if info[c][1] == fm.N else "anc:JourSansFuseauValue" if c in fm.DATES else "anc:CodeInseeValue" if c == "insee_commune" else "anc:TexteNonVideValue" if c == "organisme" else TYPE[info[c][1]]
            x.append(' <element name="%s" type="%s"%s>%s</element>' % (n, ty, "" if info[c][2] else ' minOccurs="0"', doc(info[c][3] + (" (uom : %s)" % u if u else ""))))
        x += [' <element name="%s" type="gml:%s"/>' % (("Surface2D", "SurfacePropertyType") if table == "anc_contour" else ("Geometrie", "CurvePropertyType" if table == "anc_canalisation" else "PointPropertyType")), "</sequence></extension></complexContent></complexType>"]
    oublies = {c[0] for s in fm.SCHEMA for c in s[2]} - set(gv.ELEMENTS) - set(gv.LIENS) - gv.NON_ECHANGES - {"id", "id_ouvrage"}; assert not oublies, oublies
    return "\n".join(x + ["</schema>", ""])

# équivalents lus dans les schémas XSD de StaR-Elec (RecoStaR)
ELEC = {"id": "gml:id", "id_filiere": "reseau", "etat_service": "Statut", "precision_xy": "PrecisionXY", "precision_z": "PrecisionZ", "geom": "Geometrie"}
ELEC_TABLE = {"anc_filiere": {"numero": "Nom"}, "anc_regard": {"type": "Fonction", "commentaire": "Commentaire"}, "anc_canalisation": {"etat_service": "", "materiau": "Materiau", "diametre_mm": "DiametreDuFourreau", "id_debut": "CableElectrique_NoeudReseau", "id_fin": "CableElectrique_NoeudReseau"},
 "anc_dispositif_agree": {"fabricant": "Materiel.Fabricant", "modele": "Materiel.Modele"}, "anc_contour": {"id_ouvrage": "geometriesupplementaire", "geom": "Surface2.5D", "commentaire": "Commentaire"}}

def readme():
    """Écrit dans CHAMPS.md la table de correspondance, champ par champ, dans l'ordre imposé par le schéma."""
    p = fm.ICI / "CHAMPS.md"; s = p.read_text("utf-8"); L = []; nc = 0
    for table, geom, champs in fm.SCHEMA:
        cl, el = gv.CLASSES[table]; info = {c[0]: c for c in champs}; o = gv.ordre(info); k = [c for c in gv.LIENS if c in info]
        lig = ["id"] + k + (["id_ouvrage"] if "id_ouvrage" in info else []) + [c for c in o if c not in k] + ["geom"] + [c for c in info if c in gv.NON_ECHANGES]; assert set(lig) == set(info) | {"geom"}, table
        L += ["<details>", "<summary><b><code>%s</code> → <code>%s</code></b> · %s</summary>" % (table, cl, "propre à l'ANC" if el == "aucune" else "inspiré de " + el), "", "| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |", "|---|---|---|:---:|---|"]
        for c in lig:
            nc += 1; ob = "oui" if c == "geom" or info[c][2] else ""; liste = gv.liste_du_champ(table, c); a = "@"
            if c == "id": g, f = "gml:id", "attribut : `id` suivi du GUID"
            elif c == "geom": g, f = ("Surface2D", "`gml:Polygon`") if table == "anc_contour" else ("Geometrie", "`gml:LineString`" if table == "anc_canalisation" else "`gml:Point`")
            elif c == "id_ouvrage": g, f = "geometriesupplementaire", "lien inversé : écrit dans l'ouvrage, vers son contour"
            elif c in gv.LIENS: g, f = gv.LIENS[c], "lien `xlink:href`"
            elif c in gv.NON_ECHANGES: g, f, ob = "", "**non transmis**", ""
            else:
                g, u = gv.ELEMENTS[c]; f = "nombre, `uom=\"%s\"`" % u if u else "code de type" if c == "type" else "code de la liste `%s`" % liste if liste in fm.LISTES else "date" if c in fm.DATES else {fm.T: "texte", fm.R: "nombre", fm.N: "nombre entier"}[info[c][1]]
            q = ELEC_TABLE.get(table, {}).get(c, ELEC.get(c, "")); q = "" if table == "anc_filiere" and c == "geom" else q
            L.append("| `%s` | %s | %s | %s | %s |" % (c, "`%s`" % g if g else "—", f, ob, "`%s`" % q if q else "—"))
        L += ["", "</details>", ""]
    a, z = "<!-- AUTO:CORRESPONDANCE -->", "<!-- FIN:CORRESPONDANCE -->"; assert s.count(a) == s.count(z) == 1
    p.write_text(s[:s.index(a) + len(a)] + "\n" + "\n".join(L).rstrip() + "\n" + s[s.index(z):], "utf-8"); print(nc, "lignes de correspondance")

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); (OUT / gv.XSD).write_text(xsd(), "utf-8")
    print("%d objets, %d liens, %d parcelle(s) non transmise(s)" % gv.convertir(fm.ICI / "telechargement" / "flash_anc_exemple.gpkg", OUT / "flash_anc_exemple.gml", "Exemple fictif", "2026-12-27"))
    import gpkg_vers_geojson_csv as gc
    e = fm.ICI / "telechargement" / "flash_anc_exemple.gpkg"; print(gc.geojson(e, OUT / "flash_anc_exemple.geojson"), "objets en GeoJSON,", gc.tableur(e, OUT / "flash_anc_exemple_csv"), "en CSV"); readme(); sys.stdout.flush(); os._exit(0)
