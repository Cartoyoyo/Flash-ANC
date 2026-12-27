# -*- coding: utf-8 -*-
"""Convertit un GeoPackage Flash-ANC en GML d'échange Flash-ANC (structure inspirée de StaR-Elec).

Usage, avec le Python de QGIS :  python-qgis-ltr.bat gpkg_vers_gml.py entree.gpkg sortie.gml [producteur]
Le GeoPackage est lu sans être modifié. La conversion s'arrête si un lien interne ne mène à rien.
"""
import datetime, sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

VERSION = "0.3"
LISIBLES = ("0.2", "0.1")   # versions plus anciennes que l'on sait encore lire : la 0.2 ajoute anc_environnement, la 0.3 ajoute organisme et date_dessin, sur la filière et sur chaque objet
NS = "https://github.com/Cartoyoyo/Flash-ANC/gml/" + VERSION
XSD = "flash_anc.xsd"
# table du GeoPackage -> (classe GML, classe StaR-Elec dont elle s'inspire)
CLASSES = {"anc_filiere": ("Filiere", "ReseauUtilite"), "anc_regard": ("Regard", "Regard"), "anc_pretraitement": ("Pretraitement", "Conteneur"), "anc_traitement": ("Traitement", "Conteneur"),
 "anc_dispositif_agree": ("DispositifAgree", "Conteneur et Materiel"), "anc_evacuation": ("Evacuation", "Conteneur ou NoeudReseau"), "anc_ventilation": ("Ventilation", "NoeudReseau"), "anc_environnement": ("Environnement", "aucune"),
 "anc_canalisation": ("Canalisation", "Cheminement"), "anc_contour": ("GeometrieSupplementaire", "GeometrieSupplementaire")}
# champ -> (élément GML, unité ou None)
ELEMENTS = {"numero": ("Numero", None), "nature_plan": ("NaturePlan", None), "dessine_par": ("DessinePar", None), "organisme": ("Organisme", None), "date_dessin": ("DateDessin", None), "insee_commune": ("CodeInsee", None), "capacite_eh": ("CapaciteEH", None), "type": ("Type", None),
 "constat": ("Constat", None), "etat_service": ("Statut", None), "type_reseau": ("TypeReseau", None), "sens": ("Sens", None), "materiau": ("Materiau", None), "diametre_mm": ("Diametre", "mm"),
 "mode_circulation": ("ModeCirculation", None), "fil_eau_amont": ("FilEauAmont", "m"), "fil_eau_aval": ("FilEauAval", "m"), "volume_m3": ("Volume", "m3"), "annee_pose": ("AnneePose", None),
 "surface_m2": ("Superficie", "m2"), "longueur_m": ("Longueur", "m"), "largeur_m": ("Largeur", "m"), "nb_tranchees": ("NombreTranchees", None), "tranchee_long_m": ("LongueurTranchee", "m"),
 "tranchee_larg_m": ("LargeurTranchee", "m"), "fabricant": ("Fabricant", None), "modele": ("Modele", None), "num_agrement": ("NumeroAgrement", None), "milieu": ("Milieu", None), "eau_consommation": ("EauConsommation", None),
 "rotation": ("Rotation", "deg"), "taille_m": ("Taille", "m"), "precision_xy": ("PrecisionXY", None), "precision_z": ("PrecisionZ", None), "commentaire": ("Commentaire", None)}
# « Superficie » et pas « Surface » : GDAL et QGIS prennent une balise Surface pour une géométrie et perdent la valeur
RECENTES = {"anc_environnement"}   # ajoutée le 27/12/2026 : un GeoPackage fait avant ne l'a pas, on le lit quand même
SIGNATURE = ("organisme", "date_dessin")   # obligatoires sur la filière depuis la 0.3 : qui a dessiné, et quand
DATES = {"date_dessin"}   # écrites AAAA-MM-JJ
NON_ECHANGES = {"idu"}   # la parcelle reste dans le GeoPackage : elle permet de retrouver le propriétaire (décision du 27/12/2026)
LIENS = {"id_filiere": "filiere", "id_debut": "ouvragedebut", "id_fin": "ouvragefin"}   # liens internes : xlink:href="#..."
ordre = lambda champs: [c for c in LIENS if c in champs] + [c for c in ELEMENTS if c in champs]

def jour(v):
    """La date telle quelle si elle est écrite AAAA-MM-JJ et qu'elle existe ; ValueError sinon."""
    if len(v) != 10 or datetime.date.fromisoformat(v).isoformat() != v: raise ValueError(v)
    return v

def geometrie(g, gid):
    pts = lambda x: " ".join("%s %s" % (repr(round(p[0], 3)), repr(round(p[1], 3))) for p in x.GetPoints()); a = 'srsName="EPSG:2154" srsDimension="2" gml:id="%s"' % gid; n = g.GetGeometryName()
    if n == "POINT": return "<gml:Point %s><gml:pos>%s</gml:pos></gml:Point>" % (a, pts(g))
    if n == "LINESTRING": return "<gml:LineString %s><gml:posList>%s</gml:posList></gml:LineString>" % (a, pts(g))
    if n == "POLYGON":
        an = ["<gml:LinearRing><gml:posList>%s</gml:posList></gml:LinearRing>" % pts(g.GetGeometryRef(i)) for i in range(g.GetGeometryCount())]
        return "<gml:Polygon %s><gml:exterior>%s</gml:exterior>%s</gml:Polygon>" % (a, an[0], "".join("<gml:interior>%s</gml:interior>" % x for x in an[1:]))
    raise ValueError("géométrie non prévue : " + n)

def convertir(entree, sortie, producteur=None, date=None):
    from osgeo import gdal, ogr
    ogr.UseExceptions(); ds = gdal.OpenEx(str(entree), gdal.OF_VECTOR | gdal.OF_READONLY); objets, contours, liens, ids, retires = [], {}, [], set(), 0
    nid = lambda v: "id" + v
    for table, (classe, _c) in CLASSES.items():
        if table in RECENTES and ds.GetLayerByName(table) is None: continue
        for f in ds.GetLayerByName(table):
            v = f.items(); i = nid(v["id"]); retires += sum(1 for c in NON_ECHANGES if v.get(c)); assert i not in ids, "identifiant en double : " + i; ids.add(i); objets.append((table, classe, i, v, f.GetGeometryRef().Clone() if f.GetGeometryRef() else None))
            if table == "anc_contour": contours.setdefault(v["id_ouvrage"], []).append(i); liens.append((i, nid(v["id_ouvrage"])))
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<gml:FeatureCollection xmlns:gml="http://www.opengis.net/gml/3.2" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:anc="%s" xsi:schemaLocation="%s %s" gml:id="Flash-ANC">' % (NS, NS, XSD)]
    def ajoute(classe, i, corps): x.append('<gml:featureMember>\n <anc:%s gml:id="%s">\n%s\n </anc:%s>\n</gml:featureMember>' % (classe, i, "\n".join("  " + c for c in corps), classe))
    ajoute("Metadonnees", "Metadonnees", ["<anc:DateCreation>%s</anc:DateCreation>" % (date or datetime.date.today().isoformat())] + (["<anc:Producteur>%s</anc:Producteur>" % escape(producteur)] if producteur else []) + ["<anc:VersionModele>%s</anc:VersionModele>" % VERSION, "<anc:SRS>EPSG:2154</anc:SRS>"])
    muets = ["%s : %s manque" % (v.get("numero") or i, c) for table, _c, i, v, _g in objets if table == "anc_filiere" for c in SIGNATURE if not str(v.get(c) or "").strip()]
    assert not muets, "filière sans auteur ou sans date : " + ", ".join(muets)
    for table, classe, i, v, g in objets:
        c = []
        for champ in ordre(v):
            val = v[champ]
            if val is None or val == "": continue
            if champ in LIENS: liens.append((i, nid(val))); c.append("<anc:%s xlink:href=%s/>" % (LIENS[champ], quoteattr("#" + nid(val)))); continue
            if champ in DATES:
                try: jour(str(val))
                except ValueError: raise AssertionError("%s : %s n'est pas une date écrite AAAA-MM-JJ (%s)" % (i, champ, val))
            n, u = ELEMENTS[champ]; c.append("<anc:%s%s>%s</anc:%s>" % (n, ' uom="%s"' % u if u else "", escape(repr(val) if isinstance(val, float) else str(val)), n))
        k = sum(1 for champ in LIENS if v.get(champ)); c[k:k] = ['<anc:geometriesupplementaire xlink:href="#%s"/>' % j for j in contours.get(v["id"], [])]
        if g is not None: c.append("<anc:%s>%s</anc:%s>" % (("Surface2D" if table == "anc_contour" else "Geometrie",) + (geometrie(g, i + ".geom"),) + ("Surface2D" if table == "anc_contour" else "Geometrie",)))
        ajoute(classe, i, c)
    perdus = sorted({b for _a, b in liens if b not in ids}); assert not perdus, "liens vers un objet absent : %s" % perdus
    Path(sortie).write_text("\n".join(x + ["</gml:FeatureCollection>", ""]), "utf-8"); return len(objets), len(liens), retires

if __name__ == "__main__":
    print("%d objets, %d liens, %d parcelle(s) non transmise(s)" % convertir(*sys.argv[1:4]))
