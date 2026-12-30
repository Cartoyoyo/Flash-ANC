# -*- coding: utf-8 -*-
"""Fabrique schemas/1.0/flash_anc.xsd (à partir du même modèle que le GeoPackage), puis les exemples GML, GeoJSON et CSV.
Usage : python-qgis-ltr.bat fabrique_gml.py"""
import os, sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conversion")); sys.dont_write_bytecode = True
import fabrique_modele as fm, gpkg_vers_gml as gv
REVISION = "30/12/2026"    # à changer quand le schéma change sans changer de numéro de version
SCHEMAS, EXEMPLES = fm.ICI / "schemas" / ("%s.0" % gv.VERSION.split(".")[0]), fm.ICI / "exemples"; TYPE = {fm.T: "string", fm.R: "decimal", fm.N: "integer"}

def enum(nom, valeurs): return ['<simpleType name="%s"><restriction base="token">' % nom] + [" <enumeration value=%s><annotation><documentation>%s</documentation></annotation></enumeration>" % (quoteattr(a), escape(b)) for a, b in valeurs] + ["</restriction></simpleType>"]

def type_mesure(champ):
    """Nom du type XSD d'une mesure : son unité, et ses bornes si elles ne sont pas « 0 ou plus »."""
    c, genre = champ[0], champ[1]; u = gv.ELEMENTS[c][1]; mini, maxi = gv.BORNES.get(c, (0, gv.MAX))
    return "Mesure%s%s%sValue" % (u.upper(), "Entiere" if genre == fm.N else "", "" if (mini, maxi) == (0, gv.MAX) else "De%sA%s" % (str(mini).replace("-", "Moins"), maxi))

def xsd():
    tt = list(fm.types()); commun = [c[0] for c in fm.COMMUN + fm.FIN]
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<schema xmlns="http://www.w3.org/2001/XMLSchema" xmlns:gml="http://www.opengis.net/gml/3.2" xmlns:anc="%s" targetNamespace="%s" elementFormDefault="qualified" version="%s">' % (gv.NS, gv.NS, gv.VERSION),
     "<annotation><documentation>Flash-ANC %s : schéma GML d'échange de l'assainissement non collectif. Modèle géographique standardisé ouvert, pas un standard du CNIG. Structure inspirée de StaR-Elec v1.02 (CNIG). Révision du %s.</documentation></annotation>" % (gv.VERSION, REVISION),
     '<import namespace="http://www.opengis.net/gml/3.2" schemaLocation="http://schemas.opengis.net/gml/3.2.1/gml.xsd"/>',
     '<import namespace="http://www.w3.org/1999/xlink" schemaLocation="http://www.w3.org/1999/xlink.xsd"/>']
    x[1] = x[1].replace('xmlns:anc=', 'xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:anc=')
    for k, v in fm.LISTES.items(): x += enum(k.title().replace("_", "") + "Value", v)
    # ce que la lecture refuse, le schéma le refuse aussi : texte vide, code INSEE mal formé, date avec fuseau
    for nom, base, motif in (("TexteNonVide", "string", r"[\s\S]*[^\s\p{Z}" + "\x85" + r"][\s\S]*"), ("CodeInsee", "token", gv.INSEE.pattern), ("JourSansFuseau", "date", r"[0-9]{4}-[0-9]{2}-[0-9]{2}"), ("Jour", "date", gv.JOUR.pattern), ("Srs", "token", r"((.*[:/])?2154)?")):
        x += ['<simpleType name="%sValue"><restriction base="%s">' % (nom, base), ' <pattern value=%s/>' % quoteattr(motif).replace("\x85", "&#x85;"), "</restriction></simpleType>"]
    for nom, base, (mini, maxi) in (("Annee", "integer", gv.BORNES["annee_pose"]), ("EntierPositif", "integer", (0, gv.MAX))):
        x += ['<simpleType name="%sValue"><restriction base="%s"><minInclusive value="%d"/><maxInclusive value="%d"/></restriction></simpleType>' % (nom, base, mini, maxi)]
    x += ['<simpleType name="VersionValue"><restriction base="token">%s</restriction></simpleType>' % "".join('<enumeration value="%s"/>' % v for v in gv.versions())]
    mesures = {}    # un type par unité et par bornes : l'unité est fixée
    for _t, _g, champs in fm.SCHEMA:
        for c in champs:
            u = gv.ELEMENTS.get(c[0], (None, None))[1]
            if u: mesures[type_mesure(c)] = (u, gv.BORNES.get(c[0], (0, gv.MAX)), gv.ENTIER_MESURE if c[1] == fm.N else gv.REEL)
    for nom, (u, (mini, maxi), motif) in sorted(mesures.items()):
        x += ['<complexType name="%s"><simpleContent><restriction base="gml:MeasureType"><minInclusive value="%d"/><maxInclusive value="%d"/><pattern value=%s/><attribute name="uom" type="gml:UomIdentifier" use="required" fixed="%s"/></restriction></simpleContent></complexType>' % (nom, mini, maxi, quoteattr(motif.pattern), u)]
    x += ['<complexType name="LienValue"><attribute ref="xlink:href" use="required"/>' + "".join('<attribute ref="xlink:%s"/>' % a for a in ("type", "role", "arcrole", "title", "show", "actuate"))
          + '<attribute ref="gml:remoteSchema"/><attribute name="nilReason" type="gml:NilReasonType"/><attributeGroup ref="gml:OwnershipAttributeGroup"/></complexType>']   # un lien sans cible ne sert à rien
    for nom, forme in (("PointValue", "Point"), ("LigneValue", "LineString"), ("SurfaceValue", "Polygon")):    # la seule forme que les outils lisent
        x += ['<complexType name="%s"><sequence><element ref="gml:%s"/></sequence><attributeGroup ref="gml:AssociationAttributeGroup"/><attributeGroup ref="gml:OwnershipAttributeGroup"/></complexType>' % (nom, forme)]
    # un objet : comme un objet GML, mais son gml:id est obligatoire, car les liens le désignent
    x += ['<complexType name="ObjetType" abstract="true"><complexContent><restriction base="gml:AbstractFeatureType"><sequence>']
    x += [' <element ref="gml:%s" minOccurs="0"%s/>' % (n, ' maxOccurs="unbounded"' if n in ("metaDataProperty", "name") else "") for n in ("metaDataProperty", "description", "descriptionReference", "identifier", "name", "boundedBy", "location")]
    x += ['</sequence><attribute ref="gml:id" use="required"/></restriction></complexContent></complexType>']
    x += ['<complexType name="MetadonneesType"><complexContent><extension base="gml:AbstractFeatureType"><sequence>', ' <element name="DateCreation" type="anc:JourValue"/>', ' <element name="Producteur" type="string" minOccurs="0"/>', ' <element name="VersionModele" type="anc:VersionValue"/>', ' <element name="SRS" type="anc:SrsValue"/>', "</sequence></extension></complexContent></complexType>", '<element name="Metadonnees" type="anc:MetadonneesType" substitutionGroup="gml:AbstractFeature"/>']
    for table, geom, champs in fm.SCHEMA:
        cl, elec = gv.CLASSES[table]; info = {c[0]: c for c in champs}; t = [y for y in tt if y["table"] == table]
        if t: x += enum(cl + "TypeValue", [(y["code"], y["libelle"]) for y in t])
        x += ['<element name="%s" type="anc:%sType" substitutionGroup="gml:AbstractFeature"><annotation><documentation>Classe StaR-Elec dont elle s\'inspire : %s</documentation></annotation></element>' % (cl, cl, elec), '<complexType name="%sType"><complexContent><extension base="anc:ObjetType"><sequence>' % cl]
        L = [c for c in gv.LIENS if c in info]; doc = lambda s: "<annotation><documentation>%s</documentation></annotation>" % escape(s)
        for c in L: x.append(' <element name="%s" type="anc:LienValue"%s>%s</element>' % (gv.LIENS[c], "" if info[c][2] else ' minOccurs="0"', doc(info[c][3])))
        if table not in ("anc_filiere", "anc_contour"): x.append(' <element name="geometriesupplementaire" type="anc:LienValue" minOccurs="0" maxOccurs="unbounded">%s</element>' % doc("Contour de l'ouvrage"))
        for c in gv.ordre(info):
            if c in L: continue
            n, u = gv.ELEMENTS[c]; liste = gv.liste_du_champ(table, c)
            ty = "anc:%sTypeValue" % cl if c == "type" else "anc:%sValue" % liste.title().replace("_", "") if liste in fm.LISTES else "anc:" + type_mesure(info[c]) if u else "anc:AnneeValue" if c == "annee_pose" else "anc:EntierPositifValue" if info[c][1] == fm.N else "anc:JourSansFuseauValue" if c in fm.DATES else "anc:CodeInseeValue" if c == "insee_commune" else "anc:TexteNonVideValue" if c == "organisme" else TYPE[info[c][1]]
            x.append(' <element name="%s" type="%s"%s>%s</element>' % (n, ty, "" if info[c][2] else ' minOccurs="0"', doc(info[c][3] + (" (uom : %s)" % u if u else ""))))
        x += [' <element name="%s" type="anc:%s"/>' % (("Surface2D", "SurfaceValue") if table == "anc_contour" else ("Geometrie", "LigneValue" if table == "anc_canalisation" else "PointValue")), "</sequence></extension></complexContent></complexType>"]
    oublies = {c[0] for s in fm.SCHEMA for c in s[2]} - set(gv.ELEMENTS) - set(gv.LIENS) - gv.NON_ECHANGES - {"id", "id_ouvrage"}; assert not oublies, oublies
    return "\n".join(x + ["</schema>", ""])

# équivalents lus dans les schémas XSD de StaR-Elec (RecoStaR)
ELEC = {"id": "gml:id", "id_filiere": "reseau", "etat_service": "Statut", "precision_xy": "PrecisionXY", "precision_z": "PrecisionZ", "geom": "Geometrie"}
ELEC_TABLE = {"anc_filiere": {"numero": "Nom"}, "anc_regard": {"type": "Fonction", "commentaire": "Commentaire"}, "anc_canalisation": {"etat_service": "", "materiau": "Materiau", "diametre_mm": "DiametreDuFourreau", "id_debut": "CableElectrique_NoeudReseau", "id_fin": "CableElectrique_NoeudReseau"},
 "anc_dispositif_agree": {"fabricant": "Materiel.Fabricant", "modele": "Materiel.Modele"}, "anc_contour": {"id_ouvrage": "geometriesupplementaire", "geom": "Surface2.5D", "commentaire": "Commentaire"}}

def readme():
    """Écrit dans specification/dictionnaire.md la table de correspondance, champ par champ, dans l'ordre imposé par le schéma."""
    p = fm.ICI / "specification" / "dictionnaire.md"; s = p.read_text("utf-8"); L = []; nc = 0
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
                g, u = gv.ELEMENTS[c]; f = "nombre%s, `uom=\"%s\"`" % (" entier" if info[c][1] == fm.N else "", u) if u else "code de type" if c == "type" else "code de la liste `%s`" % liste if liste in fm.LISTES else "date" if c in fm.DATES else {fm.T: "texte", fm.R: "nombre", fm.N: "nombre entier"}[info[c][1]]
            q = ELEC_TABLE.get(table, {}).get(c, ELEC.get(c, "")); q = "" if table == "anc_filiere" and c == "geom" else q
            L.append("| `%s` | %s | %s | %s | %s |" % (c, "`%s`" % g if g else "—", f, ob, "`%s`" % q if q else "—"))
        L += ["", "</details>", ""]
    a, z = "<!-- AUTO:CORRESPONDANCE -->", "<!-- FIN:CORRESPONDANCE -->"; assert s.count(a) == s.count(z) == 1
    p.write_text(s[:s.index(a) + len(a)] + "\n" + "\n".join(L).rstrip() + "\n" + s[s.index(z):], "utf-8"); print(nc, "lignes de correspondance")

if __name__ == "__main__":
    for d in (SCHEMAS, EXEMPLES / "gml", EXEMPLES / "geojson"): d.mkdir(parents=True, exist_ok=True)
    (SCHEMAS / gv.XSD).write_text(xsd(), "utf-8")
    print("%d objets, %d liens, %d parcelle(s) non transmise(s)" % gv.convertir(fm.EXEMPLE, EXEMPLES / "gml" / "flash_anc_exemple.gml", "Exemple fictif", "2026-12-27"))
    import gpkg_vers_geojson_csv as gc
    e = fm.EXEMPLE; print(gc.geojson(e, EXEMPLES / "geojson" / "flash_anc_exemple.geojson"), "objets en GeoJSON,", gc.tableur(e, EXEMPLES / "csv"), "en CSV"); readme(); sys.stdout.flush(); os._exit(0)
