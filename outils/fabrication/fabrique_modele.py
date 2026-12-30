# -*- coding: utf-8 -*-
"""Fabrique les livrables de Flash-ANC, à partir de zéro :
  symbologie/svg/<famille>/<code>.svg, symbologie/apercu/*.png, symbologie/catalogue.csv, symbologie/styles/*.qml
  modeles/flash_anc_modele.gpkg             tables vides, version, listes de valeurs et styles
  exemples/geopackage/flash_anc_exemple.gpkg   trois filières entièrement fictives
  schemas/1.0/nomenclatures/*.csv           les listes de valeurs
  documentation/images/exemple.png          rendu de l'exemple
  specification/dictionnaire.md             codes, champs et listes de valeurs, entre les repères AUTO
Codes : fabrique_correspondances.py. Icônes et noms : catalogue de Septik ANC, lecture seule.
La base de Septik n'est jamais ouverte.

Usage : python-qgis-ltr.bat fabrique_modele.py   (hors de la session QGIS ouverte)
"""
import base64, csv, datetime, math, os, re, shutil, sys, uuid
from pathlib import Path
# pas de mode « offscreen » : il n'a pas de polices, les lettres des icônes deviendraient des carrés
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conversion")); sys.dont_write_bytecode = True
import fabrique_correspondances as fc
from osgeo import ogr, osr
from qgis.core import (QgsApplication, QgsCategorizedSymbolRenderer, QgsCoordinateReferenceSystem, QgsEditorWidgetSetup, QgsDefaultValue, QgsFieldConstraints, QgsFillSymbol, QgsValueMapFieldFormatter,
    QgsLineSymbol, QgsMapRendererParallelJob, QgsMapSettings, QgsMarkerSymbol, QgsProperty, QgsRectangle, QgsRendererCategory,
    QgsSimpleLineSymbolLayer, QgsSingleSymbolRenderer, QgsSvgMarkerSymbolLayer, QgsSymbolLayer, QgsUnitTypes, QgsVectorLayer)
from qgis.PyQt.QtCore import QRectF, QSize, Qt
from qgis.PyQt.QtGui import QColor, QImage, QPainter, QPen
from qgis.PyQt.QtSvg import QSvgRenderer
ogr.UseExceptions(); osr.UseExceptions()
ICI = Path(__file__).resolve().parents[2]
SYMB, IMAGES = ICI / "symbologie", ICI / "documentation" / "images"
MODELE = ICI / "modeles" / "flash_anc_modele.gpkg"
EXEMPLE, DEMONSTRATION = (ICI / "exemples" / "geopackage" / ("flash_anc_%s.gpkg" % n) for n in ("exemple", "demonstration"))
T, R, N = "texte", "reel", "entier"
DATES = {"date_dessin"}   # texte AAAA-MM-JJ dans le GeoPackage, type date dans le GML

FAMILLE = {"conduites": "conduites", "regards": "regard", "autour": "environnement"}   # nom de dossier quand il diffère de la clé du groupe
TABLES = {g[0]: g[2] for g in fc.GROUPES}
LISTES = {
 "nature_plan": [("schema_indicatif", "Schéma indicatif"), ("recolement", "Plan de récolement")],
 "dessine_par": [("spanc", "SPANC"), ("delegataire", "Délégataire de service public"), ("bureau_etudes", "Bureau d'études"), ("maitre_oeuvre", "Architecte ou maître d'œuvre"), ("constructeur", "Constructeur"), ("installateur", "Installateur"), ("fabricant", "Fabricant"), ("entretien", "Entretien ou vidange"), ("geometre", "Géomètre"), ("collectivite", "Collectivité"), ("particulier", "Particulier"), ("prestataire", "Prestataire"), ("autre", "Autre")],
 "constat": [("vu", "Vu sur place"), ("suppose", "Supposé")],
 "etat_service": [("projete", "Projeté"), ("en_service", "En service"), ("abandon", "Hors service")],
 "type_reseau": [("assaeu", "Eaux usées"), ("assaep", "Eaux pluviales"), ("assaru", "Mixte")],
 "materiau": [("beton", "Béton"), ("pe", "Polyéthylène"), ("prv", "Polyester (PRV)"), ("mac", "Maçonné"), ("inc", "Inconnu")],
 "materiau_conduite": [("pvc", "PVC"), ("pvc_annele", "PVC annelé"), ("pe", "Polyéthylène (PE)"), ("pp", "Polypropylène (PP)"), ("fonte", "Fonte"), ("acier", "Acier"), ("gres", "Grès"), ("terre_cuite", "Terre cuite"), ("beton", "Béton"), ("fibrociment", "Fibrociment"), ("inc", "Inconnu")],
 "mode_circulation": [("gravitaire", "Gravitaire"), ("refoulement", "Refoulement")],
 "sens": [("trace", "Dans le sens du tracé"), ("inconnu", "Inconnu")],
 "milieu": [("fosse", "Fossé"), ("cours_eau", "Cours d'eau"), ("reseau_pluvial", "Réseau pluvial"), ("sol", "Sol (infiltration)"), ("autre", "Autre")],
 "eau_consommation": [("oui", "Oui"), ("non", "Non")],
 "precision": [("A", "Classe A"), ("B", "Classe B"), ("C", "Classe C")],
}
from gpkg_vers_gml import BORNES, CLASSES, MAX, NON_ECHANGES, VERSION, limites, liste_du_champ
# (champ, type, obligatoire, sens)
FILIERE = [("id", T, 1, "Identifiant unique (GUID)"), ("numero", T, 0, "Numéro interne du service"), ("nature_plan", T, 1, "Schéma indicatif ou récolement"),
 ("dessine_par", T, 0, "Qui a dessiné le schéma : le métier, jamais un nom de personne"),
 ("organisme", T, 1, "Organisme ou entreprise qui a dessiné, jamais un nom de technicien"), ("date_dessin", T, 1, "Date du dessin sur place ou à l'étude, écrite AAAA-MM-JJ"),
 ("insee_commune", T, 1, "Code INSEE de la commune, sur 5 caractères"), ("idu", T, 0, "Parcelle, facultative (identifiant cadastral de 14 caractères)"),
 ("capacite_eh", N, 0, "Capacité de la filière, en équivalents-habitants"), ("commentaire", T, 0, "Texte libre, sans nom ni adresse")]
COMMUN = [("id", T, 1, "Identifiant unique (GUID)"), ("id_filiere", T, 1, "Filière de rattachement"), ("type", T, 1, "Code du type (liste de la table)"),
 ("constat", T, 0, "Vu ou supposé"), ("etat_service", T, 0, "Projeté, en service ou hors service"),
 ("organisme", T, 0, "Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière"), ("date_dessin", T, 0, "Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière")]
FIN = [("precision_xy", T, 0, "Classe de précision, pour un récolement seulement"), ("precision_z", T, 0, "Classe de précision en altitude, pour un récolement seulement"),
 ("commentaire", T, 0, "Texte libre, sans nom ni adresse")]
DESSIN = [("rotation", R, 0, "Rotation de l'icône, en degrés, sens horaire"), ("taille_m", R, 0, "Côté de l'icône, en mètres ; vide = taille du catalogue")]
POSE = ("annee_pose", N, 0, "Année de pose")
PROPRES = {
 "anc_canalisation": [("type_reseau", T, 0, "Eaux usées, pluviales ou mixte"), ("sens", T, 0, "Sens de l'eau"), ("id_debut", T, 0, "Ouvrage de départ"), ("id_fin", T, 0, "Ouvrage d'arrivée"),
  ("materiau", T, 0, "Matériau"), ("diametre_mm", N, 0, "Diamètre, en mm"), ("mode_circulation", T, 0, "Gravitaire ou refoulement"), ("fil_eau_amont", R, 0, "Altitude, pour un récolement"), ("fil_eau_aval", R, 0, "Altitude, pour un récolement")],
 "anc_regard": [("type_reseau", T, 0, "Eaux usées, pluviales ou mixte"), ("volume_m3", R, 0, "Volume, pour le relevage")],
 "anc_pretraitement": [("volume_m3", R, 0, "Volume, en m³"), ("materiau", T, 0, "Matériau"), POSE],
 "anc_traitement": [("surface_m2", R, 0, "Surface"), ("longueur_m", R, 0, "Longueur"), ("largeur_m", R, 0, "Largeur"), ("nb_tranchees", N, 0, "Nombre de tranchées"),
  ("tranchee_long_m", R, 0, "Longueur d'une tranchée"), ("tranchee_larg_m", R, 0, "Largeur d'une tranchée"), POSE],
 "anc_dispositif_agree": [("fabricant", T, 0, "Fabricant"), ("modele", T, 0, "Modèle"), ("num_agrement", T, 0, "Numéro d'agrément"), ("capacite_eh", N, 0, "Capacité, en équivalents-habitants"), POSE],
 "anc_evacuation": [("milieu", T, 0, "Milieu qui reçoit l'eau"), ("surface_m2", R, 0, "Surface"), ("nb_tranchees", N, 0, "Nombre de tranchées")],
 "anc_ventilation": [],
 "anc_environnement": [("eau_consommation", T, 0, "Pour un puits ou une source : l'eau est-elle bue ?")],
}
CONTOUR = [("id", T, 1, "Identifiant unique (GUID)"), ("id_ouvrage", T, 1, "Ouvrage dont c'est le contour"), ("commentaire", T, 0, "Texte libre")]
SCHEMA = [("anc_filiere", ogr.wkbPoint, FILIERE)] + [
 (t, ogr.wkbLineString if t == "anc_canalisation" else ogr.wkbPoint, COMMUN + PROPRES[t] + ([] if t == "anc_canalisation" else DESSIN) + FIN) for t in TABLES.values()] + [
 ("anc_contour", ogr.wkbPolygon, CONTOUR)]

TAILLES = {"tranchees_infiltration": fc.CAT["symboles"]["tranchees_d_epandage"]["taille_cadre_m"]}   # même taille que les tranchées d'épandage (26/12/2026)
GRANDS_FILTRES = ("lit_epandage", "lit_infiltration", "fsvd", "fsvnd", "fshd", "fsh", "filtre_sable_septodiffuseurs", "filtre_zeolite", "filtre_plante")
PETITS_FILTRES = {"filtre_pouzzolane": 3.43, "filtre_pra": 3.33, "filtre_epurateur": 3.65, "filtre_epurateur_cheminement": 3.21, "filtre_bacterien": 3.21, "filtre_cheminement_lent": 3.44, "filtre_compact": 4.64, "filtre_coco": 4.64}
TAILLES.update(dict.fromkeys(GRANDS_FILTRES, fc.CAT["symboles"]["tertre_draine"]["taille_cadre_m"]))   # même taille que les tertres (26/12/2026)
TAILLES.update(PETITS_FILTRES)   # largeur dessinée = celle de la fosse toutes eaux (1,72 m) + 20 % (26/12/2026)
for _k, _t in (("micro_station", 5.0), ("filtre_compact", TAILLES["filtre_compact"]), ("filtre_coco", TAILLES["filtre_coco"])): TAILLES[_k] = round(_t * 1.25, 2)   # 25 % plus grands (26/12/2026) ; 5 m en dur : le catalogue de Septik a déjà la taille agrandie

PORTS = {"filtre_plante": [{"t": "E", "x": 6.0, "y": 50.0}, {"t": "S", "x": 94.0, "y": 50.0}]}   # icône tournée de 90° (26/12/2026)

LIBELLES = {"chasse_a_auger": "Chasse à auget"}   # faute du catalogue de Septik, corrigée ici sans le modifier

# nom affiché dans le formulaire ; « champ » : phrase montrée si le champ obligatoire est vide
ALIAS = {"fid": "N° interne", "id": "Identifiant (rempli tout seul)", "numero": "Numéro de la filière", "nature_plan": "Nature du plan", "dessine_par": "Dessiné par (métier)", "organisme": "Organisme qui a dessiné",
 "date_dessin": "Date du dessin", "insee_commune": "Code INSEE de la commune", "idu": "Parcelle (jamais transmise)", "capacite_eh": "Capacité (équivalents-habitants)", "commentaire": "Commentaire (sans nom ni adresse)",
 "id_filiere": "Identifiant de la filière (à coller)", "type": "Type", "constat": "Vu ou supposé", "etat_service": "État", "type_reseau": "Type de réseau", "sens": "Sens de l'eau", "id_debut": "Identifiant de l'ouvrage de départ", "id_fin": "Identifiant de l'ouvrage d'arrivée",
 "id_ouvrage": "Identifiant de l'ouvrage entouré", "materiau": "Matériau", "diametre_mm": "Diamètre (mm)", "mode_circulation": "Écoulement", "fil_eau_amont": "Fil d'eau amont (m)", "fil_eau_aval": "Fil d'eau aval (m)", "volume_m3": "Volume (m³)",
 "annee_pose": "Année de pose", "surface_m2": "Surface (m²)", "longueur_m": "Longueur (m)", "largeur_m": "Largeur (m)", "nb_tranchees": "Nombre de tranchées", "tranchee_long_m": "Longueur d'une tranchée (m)",
 "tranchee_larg_m": "Largeur d'une tranchée (m)", "fabricant": "Fabricant", "modele": "Modèle", "num_agrement": "Numéro d'agrément", "milieu": "Milieu qui reçoit l'eau", "eau_consommation": "Eau bue ? (puits, source)",
 "rotation": "Rotation de l'icône (°)", "taille_m": "Taille de l'icône (m)", "precision_xy": "Précision en plan (récolement)", "precision_z": "Précision en altitude (récolement)"}
ALIAS_OBJET = {"organisme": "Organisme (vide = celui de la filière)", "date_dessin": "Date du dessin (vide = celle de la filière)"}
PHRASES = {"id": "L'identifiant est obligatoire.", "id_filiere": "Collez ici l'identifiant de la filière (copié dans la table anc_filiere).", "type": "Choisissez le type.", "id_ouvrage": "Collez ici l'identifiant de l'ouvrage entouré.",
 "nature_plan": "Choisissez la nature du plan.", "organisme": "L'organisme qui a dessiné est obligatoire : écrivez le nom du service ou de l'entreprise.", "date_dessin": "La date du dessin est obligatoire.",
 "insee_commune": "Le code INSEE de la commune est obligatoire : 5 caractères, comme 03066 ou 2A004."}
def source_svg(cle):
    """Dessin propre à Flash-ANC (symbologie/sources/<clé Septik>.svg) s'il existe, sinon celui de Septik."""
    p = SYMB / "sources" / (cle + ".svg"); return p if p.exists() else fc.WEB / fc.CAT["symboles"][cle]["svg"]

def types():
    """Une ligne par type : famille, table, code, libellé, code Septik, classe technique, symbole ou traits."""
    for cle, titre, table, lignes in fc.GROUPES:
        for l in lignes:
            cl = fc.CLASSES[cle][l[0]]
            yield dict(groupe=cle, titre=titre, famille=FAMILLE.get(cle, cle), table=table, code=l[1], libelle=LIBELLES.get(l[0]) or fc.nom(l[0], cle == "conduites"), septik=l[0], classe=cl,
                traits=next((c["traits"] for c in fc.CAT["conduites"] if c["cle"] == l[0]), None) if cle == "conduites" else None, symb=None if cle == "conduites" else dict(fc.CAT["symboles"][l[0]], **({"taille_cadre_m": TAILLES[l[0]]} if l[0] in TAILLES else {}), **({"ports": PORTS[l[0]]} if l[0] in PORTS else {})))

# ------------------------------------------------------------------ icônes
def png(chemin, svg=None, traits=None):
    im = QImage(QSize(72, 72) if svg else QSize(110, 36), QImage.Format.Format_ARGB32); im.fill(QColor("white")); p = QPainter(im); p.setRenderHint(QPainter.RenderHint.Antialiasing)
    if svg: QSvgRenderer(str(svg)).render(p, QRectF(4, 4, 64, 64))
    for x in traits or []:
        s = QPen(QColor(x["couleur"])); s.setWidthF(x["largeur_mm"] * 5); s.setCapStyle(Qt.PenCapStyle.FlatCap)
        if x["tirets_mm"]: s.setDashPattern([v / x["largeur_mm"] for v in x["tirets_mm"]])
        p.setPen(s); p.drawLine(6, 18, 104, 18)
    p.end(); assert im.save(str(chemin))

def icones(tt):
    d, apercu = SYMB / "svg", SYMB / "apercu"
    for x in (d, apercu): shutil.rmtree(x, ignore_errors=True); x.mkdir(parents=True)
    with open(SYMB / "catalogue.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow("famille table code libelle classe_star_elec code_septik fichier taille_m entrees_sorties".split())
        for t in tt:
            ap = apercu / ("%s__%s.png" % (t["famille"], t["code"]))
            if t["symb"]:
                rel = "%s/%s.svg" % (t["famille"], t["code"]); (d / t["famille"]).mkdir(exist_ok=True); shutil.copyfile(source_svg(t["septik"]), d / rel); png(ap, svg=d / rel)
                w.writerow([t["famille"], t["table"], t["code"], t["libelle"], t["classe"], t["septik"], rel, t["symb"]["taille_cadre_m"], " ".join("%s:%s,%s" % (q["t"], q["x"], q["y"]) for q in t["symb"]["ports"])])
            else:
                png(ap, traits=t["traits"]); w.writerow([t["famille"], t["table"], t["code"], t["libelle"], t["classe"], t["septik"], "", "", ""])

# ------------------------------------------------------------------ GeoPackage
def gpkg(chemin, tt, donnees=()):
    chemin.parent.mkdir(parents=True, exist_ok=True); chemin.unlink(missing_ok=True)
    srs = osr.SpatialReference(); srs.ImportFromEPSG(2154); ds = ogr.GetDriverByName("GPKG").CreateDataSource(str(chemin)); OT = {T: ogr.OFTString, R: ogr.OFTReal, N: ogr.OFTInteger}
    for table, geom, champs in SCHEMA:
        c = ds.CreateLayer(table, srs, geom, ["GEOMETRY_NAME=geom", "FID=fid"])
        for nom, ty, obl, sens in champs:
            f = ogr.FieldDefn(nom, OT[ty]); f.SetNullable(not obl); f.SetComment(sens)
            if nom == "id": f.SetUnique(True)
            if nom == "nature_plan": f.SetDefault("'schema_indicatif'")
            c.CreateField(f)
    md = ds.CreateLayer("anc_metadonnees", None, ogr.wkbNone)
    for n in ("cle", "valeur"): md.CreateField(ogr.FieldDefn(n, ogr.OFTString))
    for cle, valeur in (("modele", "Flash-ANC"), ("version_modele", VERSION)):
        f = ogr.Feature(md.GetLayerDefn()); f.SetField("cle", cle); f.SetField("valeur", valeur); md.CreateFeature(f)
    lv = ds.CreateLayer("anc_liste_valeurs", None, ogr.wkbNone); cols = ["liste", "code", "libelle", "classe_star_elec", "code_septik", "icone"]
    for n in cols: lv.CreateField(ogr.FieldDefn(n, ogr.OFTString))
    for v in [(t["table"] + ".type", t["code"], t["libelle"], t["classe"], t["septik"], "%s/%s.svg" % (t["famille"], t["code"]) if t["symb"] else "") for t in tt] + [(l, a, b, "", "", "") for l, x in LISTES.items() for a, b in x]:
        f = ogr.Feature(lv.GetLayerDefn()); [f.SetField(n, x) for n, x in zip(cols, v) if x]; lv.CreateFeature(f)
    for table, wkt, vals in donnees:
        c = ds.GetLayerByName(table); f = ogr.Feature(c.GetLayerDefn()); f.SetGeometry(ogr.CreateGeometryFromWkt(wkt)); [f.SetField(k, v) for k, v in vals.items()]; c.CreateFeature(f)
    ds = None
    for table, *_ in SCHEMA: style(chemin, table, tt)

AVANT_STYLE = None   # réglage en plus avant d'enregistrer le style (étiquettes de la démonstration)

def couche(chemin, table):
    v = QgsVectorLayer("%s|layername=%s" % (chemin, table), table, "ogr"); assert v.isValid(), table; return v

def style(chemin, table, tt):
    v = couche(chemin, table); P = QgsSymbolLayer.Property; M = QgsUnitTypes.RenderUnit.RenderMapUnits; cats = []
    for t in (x for x in tt if x["table"] == table):
        if t["symb"]:
            a = QgsSvgMarkerSymbolLayer("base64:" + base64.b64encode(source_svg(t["septik"]).read_bytes()).decode()); a.setSizeUnit(M); a.setSize(t["symb"]["taille_cadre_m"])
            a.setDataDefinedProperty(P.PropertySize, QgsProperty.fromExpression('coalesce("taille_m", %s)' % t["symb"]["taille_cadre_m"])); a.setDataDefinedProperty(P.PropertyAngle, QgsProperty.fromExpression('coalesce("rotation", 0)'))
            s = QgsMarkerSymbol([a])
        else:
            ls = []
            for x in t["traits"]:
                l = QgsSimpleLineSymbolLayer(QColor(x["couleur"]), x["largeur_mm"] * .6)
                if x["tirets_mm"]: l.setUseCustomDashPattern(True); l.setCustomDashVector([d * .6 for d in x["tirets_mm"]]); l.setPenCapStyle(Qt.PenCapStyle.FlatCap)
                ls.append(l)
            s = QgsLineSymbol(ls)
        cats.append(QgsRendererCategory(t["code"], s, t["libelle"]))
    if cats: v.setRenderer(QgsCategorizedSymbolRenderer("type", cats))
    elif table == "anc_filiere": v.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple({"name": "circle", "color": "255,255,255,0", "outline_color": "#17424d", "outline_width": "0.6", "size": "3.5"})))
    else: v.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({"color": "98,194,74,40", "outline_color": "#0d5c1f", "outline_style": "dash", "outline_width": "0.3"})))
    formulaire(v, table, tt)
    if AVANT_STYLE: AVANT_STYLE(v, table)
    e = v.saveStyleToDatabase("Flash-ANC", "Icones et listes de Flash-ANC", True, ""); assert not (e or "").strip(), e

def formulaire(v, table, tt):
    """Noms en français, listes, valeurs par défaut et champs obligatoires : tout est enregistré avec le style dans le GeoPackage."""
    obligatoires = {n for t, _g, champs in SCHEMA if t == table for n, _y, o, _d in champs if o}; config = v.editFormConfig()
    for i, f in enumerate(v.fields()):
        nom = f.name(); v.setFieldAlias(i, (table != "anc_filiere" and ALIAS_OBJET.get(nom)) or ALIAS[nom])
        val = [(t["code"], t["libelle"]) for t in tt if t["table"] == table] if nom == "type" else LISTES.get(liste_du_champ(table, nom))
        if val:
            vide = [] if nom in obligatoires else [{"(vide)": QgsValueMapFieldFormatter.NULL_VALUE}]   # revenir à « rien »
            v.setEditorWidgetSetup(i, QgsEditorWidgetSetup("ValueMap", {"map": vide + [{b: a} for a, b in val]}))
        elif nom in DATES:
            v.setEditorWidgetSetup(i, QgsEditorWidgetSetup("DateTime", {"field_format": "yyyy-MM-dd", "display_format": "yyyy-MM-dd", "field_format_overwrite": True, "calendar_popup": True, "allow_null": True}))
        if nom == "id_filiere": config.setReuseLastValue(i, True)   # collé une fois, proposé aux saisies suivantes de la même couche
        if nom == "id": v.setDefaultValueDefinition(i, QgsDefaultValue("uuid('WithoutBraces')")); config.setReadOnly(i, True)
        if nom == "date_dessin" and table == "anc_filiere": v.setDefaultValueDefinition(i, QgsDefaultValue("format_date(now(), 'yyyy-MM-dd')"))
        if nom == "nature_plan": v.setDefaultValueDefinition(i, QgsDefaultValue("'schema_indicatif'"))
        if nom in obligatoires:
            regle = "regexp_match(\"%s\", '^([0-9]{5}|2[AB][0-9]{3})$') > 0" % nom if nom == "insee_commune" else "length(trim(coalesce(\"%s\", ''))) > 0" % nom
            v.setConstraintExpression(i, regle, PHRASES[nom]); v.setFieldConstraint(i, QgsFieldConstraints.Constraint.ConstraintExpression, QgsFieldConstraints.ConstraintStrength.ConstraintStrengthHard)
        if (nom in ("rotation", *BORNES) or any(n == nom and y in (R, N) for t, _g, champs in SCHEMA if t == table for n, y, _o, _d in champs)):   # les limites de l'export, dès la saisie
            a, b = BORNES.get(nom, (0, MAX))
            v.setConstraintExpression(i, '"%s" is null or "%s" between %d and %d' % (nom, nom, a, b), "Valeur impossible : " + limites(nom)); v.setFieldConstraint(i, QgsFieldConstraints.Constraint.ConstraintExpression, QgsFieldConstraints.ConstraintStrength.ConstraintStrengthHard)
    v.setEditFormConfig(config)

# ------------------------------------------------------------------ points d'accroche (voir specification/topologie.md)
def ports(t, taille, rotation, x, y):
    """[(genre, x, y)] des entrées et sorties d'un symbole posé en (x, y). Repère de l'icône : 0 à 100, y vers le bas ; rotation horaire."""
    a = math.radians(rotation); res = []
    for q in t["symb"]["ports"]:
        u, w = (q["x"] - 50) / 100 * taille, (50 - q["y"]) / 100 * taille
        res.append((q["t"], x + u * math.cos(a) + w * math.sin(a), y - u * math.sin(a) + w * math.cos(a)))
    return res

def liaison(a, b):
    """Les deux bouts d'une conduite : une sortie de l'amont, et l'entrée de l'aval la plus proche."""
    de = [p for p in a if p[0] == "S"] or a
    vers = [p for p in b if p[0] != "S"] or b
    return min(((p[1:], q[1:]) for p in de for q in vers), key=lambda c: math.dist(*c))

def bord_haut(t):
    """Distance du centre au bord haut du dessin, en fraction du côté : là finit une ventilation ou une gaine électrique."""
    im = QImage(200, 200, QImage.Format.Format_ARGB32); im.fill(0); p = QPainter(im)
    QSvgRenderer(str(SYMB / "svg" / t["famille"] / (t["code"] + ".svg"))).render(p, QRectF(0, 0, 200, 200)); p.end()
    return (100 - next(y for y in range(200) if any(im.pixelColor(x, y).alpha() > 40 for x in range(200)))) / 200

# ------------------------------------------------------------------ exemple fictif (origine ronde, aucun lieu réel visé)
def exemple():
    X0, Y0, out, ids = 700000.0, 6600000.0, [], {}
    gid = lambda n: ids.setdefault(n, str(uuid.uuid5(uuid.NAMESPACE_URL, "flash_anc/exemple/" + n)))
    pt = lambda x, y: "POINT (%s %s)" % (X0 + x, Y0 + y)
    pos = {}; par = {(t["table"], t["code"]): t for t in types() if t["symb"]}
    etat = lambda fi: dict(etat_service="projete") if fi == "EX-3" else dict(constat="vu", etat_service="en_service")   # EX-3 : projet d'un bureau d'études, rien à constater
    ORG = {"EX-1": "SPANC fictif", "EX-2": "Entreprise fictive", "EX-3": "Bureau d'études fictif"}; JOUR = {"EX-1": "2026-03-10", "EX-2": "2026-04-21", "EX-3": "2026-05-05"}
    signe = lambda fi, n="": dict(organisme=ORG["EX-2"], date_dessin="2026-06-02") if n == "1f" else dict(organisme=ORG[fi], date_dessin=JOUR[fi])   # EX-1 : regard ajouté plus tard par une entreprise
    def fil(n, x, y, eh, com): out.append(("anc_filiere", pt(x, y), dict(id=gid(n), numero=n, nature_plan="schema_indicatif", dessine_par={"EX-1": "spanc", "EX-2": "prestataire", "EX-3": "bureau_etudes"}[n], **signe(n), insee_commune="00000", capacite_eh=eh, commentaire=com)))
    def ouv(fi, n, table, ty, x, y, **k): pos[n] = (x, y, par[table, ty], k.get("taille_m", par[table, ty]["symb"]["taille_cadre_m"]), k.get("rotation", 0)); out.append((table, pt(x, y), dict(id=gid(n), id_filiere=gid(fi), type=ty, **etat(fi), **signe(fi, n), **k)))
    def con(fi, a, b, ty="eaux_usees", res="assaeu"):
        (xa, ya, ta, sa, ra), (xb, yb, tb, sb, rb) = pos[a], pos[b]
        if ty == "ventilation": (x1, y1), (x2, y2) = (xa, ya + bord_haut(ta) * sa), (xb, yb)    # du bord de l'ouvrage au centre de la ventilation
        else: (x1, y1), (x2, y2) = liaison(ports(ta, sa, ra, xa, ya), ports(tb, sb, rb, xb, yb))
        v = dict(id=gid(a + ">" + b), id_filiere=gid(fi), type=ty, **etat(fi), **signe(fi), sens="trace", id_debut=gid(a), id_fin=gid(b))
        if res: v["type_reseau"] = res
        out.append(("anc_canalisation", "LINESTRING (%s %s, %s %s)" % (round(X0 + x1, 3), round(Y0 + y1, 3), round(X0 + x2, 3), round(Y0 + y2, 3)), v))
    rg, pr, tr, ev, ve = "anc_regard", "anc_pretraitement", "anc_traitement", "anc_evacuation", "anc_ventilation"
    fil("EX-1", -4, 0, 5, "Exemple fictif : fosse toutes eaux et filtre à sable vertical drainé")
    ouv("EX-1", "1a", rg, "visite", 0, 0, type_reseau="assaeu"); ouv("EX-1", "1b", pr, "bac_a_graisse", 0, 5, volume_m3=0.2, rotation=90)
    ouv("EX-1", "1c", pr, "fosse_toutes_eaux", 6, 0, volume_m3=3, materiau="pe", annee_pose=2012); ouv("EX-1", "1d", rg, "repartition", 12, 0, type_reseau="assaeu")
    ouv("EX-1", "1e", tr, "filtre_sable_vertical_draine", 18, 0, surface_m2=25, longueur_m=5, largeur_m=5, taille_m=6.41, annee_pose=2012); ouv("EX-1", "1f", rg, "collecte", 24, 0, type_reseau="assaeu")
    ouv("EX-1", "1g", ev, "rejet", 30, 0, milieu="fosse"); ouv("EX-1", "1h", ve, "secondaire", 6, 5)
    for c in ("1b 1a", "1a 1c", "1c 1d", "1d 1e", "1e 1f", "1f 1g"): con("EX-1", *c.split())
    con("EX-1", "1c", "1h", "ventilation", None)
    ouv("EX-1", "1i", "anc_environnement", "puits", 31, 6, eau_consommation="non"); ouv("EX-1", "1j", "anc_environnement", "arbre", 13, 6)
    fil("EX-2", -4, -14, 5, "Exemple fictif : micro-station et zone d'infiltration")
    ouv("EX-2", "2a", rg, "visite", 0, -14, type_reseau="assaeu"); ouv("EX-2", "2b", "anc_dispositif_agree", "microstation", 7, -14, fabricant="EXEMPLE", modele="EXEMPLE 5 EH", num_agrement="EXEMPLE-0001", capacite_eh=5, annee_pose=2019)
    ouv("EX-2", "2c", rg, "prelevement", 14, -14, type_reseau="assaeu"); ouv("EX-2", "2d", ev, "zone_infiltration", 22, -14, milieu="sol", surface_m2=20, taille_m=5)
    for c in ("2a 2b", "2b 2c", "2c 2d"): con("EX-2", *c.split())
    fil("EX-3", -4, -29, 5, "Exemple fictif : fosse toutes eaux et tranchées d'épandage")
    ouv("EX-3", "3a", rg, "visite", 0, -29, type_reseau="assaeu"); ouv("EX-3", "3b", pr, "fosse_toutes_eaux_prefiltre", 6, -29, volume_m3=3, materiau="beton")
    ouv("EX-3", "3c", rg, "repartition", 12, -29, type_reseau="assaeu"); ouv("EX-3", "3d", tr, "tranchees_epandage", 22, -29, nb_tranchees=3, tranchee_long_m=15, tranchee_larg_m=0.5)
    for c in ("3a 3b", "3b 3c", "3c 3d"): con("EX-3", *c.split())
    carre = lambda x, y, a, b: "POLYGON ((%s))" % ", ".join("%s %s" % (X0 + x + i * a / 2, Y0 + y + j * b / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)))
    out.append(("anc_contour", carre(18, 0, 6.4, 6.4), dict(id=gid("1e-contour"), id_ouvrage=gid("1e")))); out.append(("anc_contour", carre(22, -29, 18, 9), dict(id=gid("3d-contour"), id_ouvrage=gid("3d"))))
    return out

def rendu(chemin):
    m = QgsMapSettings(); cs = [couche(chemin, t) for t in ("anc_filiere", *[t for t in TABLES.values() if t != "anc_canalisation"], "anc_canalisation", "anc_contour")]; m.setLayers(cs)
    m.setDestinationCrs(QgsCoordinateReferenceSystem("EPSG:2154")); m.setBackgroundColor(QColor("white")); m.setOutputSize(QSize(1300, 1500)); m.setOutputDpi(130); m.setExtent(QgsRectangle(699993, 6599963, 700034, 6600010))
    j = QgsMapRendererParallelJob(m); j.start(); j.waitForFinished(); IMAGES.mkdir(parents=True, exist_ok=True); im = j.renderedImage()
    assert len({im.pixel(x, y) for x in range(0, 1300, 7) for y in range(0, 1500, 7)}) > 5, "rendu vide"
    assert im.save(str(IMAGES / "exemple.png"))

# ------------------------------------------------------------------ dictionnaire et contrôles
def lire_definitions(tt):
    """definitions.csv : une phrase par type. Un type sans définition arrête la fabrication."""
    with open(Path(__file__).with_name("definitions.csv"), encoding="utf-8-sig", newline="") as f:
        d = {(l["table"], l["code"]): l["definition"] for l in csv.DictReader(f, delimiter=";")}
    types_ = {(t["table"], t["code"]) for t in tt}
    assert set(d) == types_ and all(d.values()), (sorted(types_ - set(d)), sorted(set(d) - types_))
    return d

def mcd():
    """Modèle conceptuel en trois vues (ensemble, attributs, listes de valeurs), tiré du schéma. « ObjetPlace » regroupe les champs communs."""
    classe = {t: CLASSES[t][0] for t, _g, _l in SCHEMA}
    liens = {"id_filiere", "id_ouvrage", "id_debut", "id_fin"}    # dessinés comme des traits, pas comme des champs
    unites = {"rotation": "degrés", "fil_eau_amont": "m", "fil_eau_aval": "m", "capacite_eh": "EH"}    # les autres noms portent leur unité
    camel = lambda s: "".join(m.title() for m in s.split("_"))
    listes = {}    # nom affiché -> (liste, classes qui l'emploient)
    tous = list(types())

    def genre(table, n, y):
        if n == "id": return "identifiant"
        liste = liste_du_champ(table, n)
        if n == "type" or liste in LISTES:
            nom = "Type" + classe[table] if n == "type" else camel(liste)
            listes.setdefault(nom, (liste, []))[1].append(classe[table])
            return nom
        return "date" if n in DATES else {R: "décimal"}.get(y, y)

    champs = {t: [(n, genre(t, n, y), o) for n, y, o, _d in l if n not in liens] for t, _g, l in SCHEMA}
    places = [t for t, g, _l in SCHEMA if g == ogr.wkbPoint and t != "anc_filiere"]
    cle = lambda c: (c[0], c[2], "Type" if c[0] == "type" else c[1])
    communs = [c for c in champs[places[0]] if all(cle(c) in [cle(x) for x in champs[t]] for t in places)]
    noms = {c[0] for c in communs}
    communs = [(n, "liste de la classe" if n == "type" else y, o) for n, y, o in communs]

    def attribut(n, y, o):
        unite = " en " + unites[n] if n in unites else ""
        return "        %s : %s%s [%s]%s" % (n, y, unite, "1" if o else "0..1", " jamais transmis" if n in NON_ECHANGES else "")

    def bloc(nom, liste, geometrie=None, abstraite=False):
        lignes = ["    class %s {" % nom] + (["        <<abstraite>>"] if abstraite else []) + [attribut(*c) for c in liste]
        return lignes + (["        géométrie : %s [1]" % geometrie] if geometrie else []) + ["    }"]

    def dessin(sens, lignes):
        return ["```mermaid", "classDiagram", "    direction " + sens] + lignes + ["```", ""]

    classe["anc_contour"] = "Contour"    # nom court pour le dessin ; l'élément GML reste GeometrieSupplementaire
    filiere, canal, contour = classe["anc_filiere"], classe["anc_canalisation"], classe["anc_contour"]
    propres = [(classe[t], [c for c in champs[t] if c[0] not in noms or c[0] == "type"]) for t in places]
    meta = ["    class Metadonnees {", "        DateCreation : date [1]", "        Producteur : texte [0..1]",
            "        VersionModele : texte [1]", "        SRS : texte [1]", "    }"]
    relations = ['    %s "1" *-- "0..n" ObjetPlace : contient' % filiere, '    %s "1" *-- "0..n" %s : contient' % (filiere, canal),
                 '    %s "0..n" --> "0..1" ObjetPlace : début' % canal, '    %s "0..n" --> "0..1" ObjetPlace : fin' % canal,
                 '    ObjetPlace "1" *-- "0..n" %s : emprise' % contour]

    g = ["### 1. Vue d'ensemble", "", "Les classes et leurs liens. `Metadonnees` existe une fois par fichier GML. Les %d sortes d'`ObjetPlace` sont dans la vue 2." % len(places), ""]
    g += dessin("LR", ['    Metadonnees "1" ..> "0..n" %s : décrit le fichier' % filiere] + relations)
    oblige = lambda table, champ: "oui" if any(n == champ and o for n, _y, o, _d in next(l for t, _g, l in SCHEMA if t == table)) else "non"
    g += ["Chaque trait est porté par un champ, qui contient l'`id` de l'objet visé.", "",
          "| Trait | Champ | Porté par | Désigne | Obligatoire |", "|---|---|---|---|:---:|",
          "| contient | `id_filiere` | chaque ouvrage, chaque conduite | une `%s` | %s |" % (filiere, oblige(places[0], "id_filiere")),
          "| début | `id_debut` | `%s` | un `ObjetPlace` | %s |" % (canal, oblige("anc_canalisation", "id_debut")),
          "| fin | `id_fin` | `%s` | un `ObjetPlace` | %s |" % (canal, oblige("anc_canalisation", "id_fin")),
          "| emprise | `id_ouvrage` | `%s` | un `ObjetPlace` | %s |" % (contour, oblige("anc_contour", "id_ouvrage")), ""]
    g += ["### 2. Les classes et leurs attributs", "", "**La filière et le fichier**", "",
          "`Metadonnees` est un élément du GML. Le GeoPackage garde le nom du modèle et sa version dans la table `anc_metadonnees`.", ""]
    g += dessin("LR", bloc(filiere, champs["anc_filiere"], "point") + meta)
    g += ["**Les objets placés par un point** : les champs communs d'abord, puis les champs propres à chaque classe.", ""]
    g += dessin("LR", bloc("ObjetPlace", communs, "point", True) + [l for n, c in propres for l in bloc(n, c)] + ["    ObjetPlace <|-- %s" % n for n, _c in propres])
    g += ["**Les conduites et les contours** : `Contour` est la table `anc_contour`, et l'élément `GeometrieSupplementaire` du GML.", ""]
    g += dessin("LR", bloc(canal, champs["anc_canalisation"], "ligne") + bloc(contour, champs["anc_contour"], "surface"))

    g += ["### 3. Les listes de valeurs", "", "Un attribut dont le type est une liste contient l'un de ces codes. Dans le GeoPackage, la table `anc_liste_valeurs` les contient tous : le fichier s'explique tout seul.", "",
          "| Liste | Codes | Employée par |", "|---|---|---|"]
    for nom, (liste, qui) in sorted(listes.items(), key=lambda z: (z[1][0].endswith(".type"), z[0])):
        if liste.endswith(".type"):
            valeurs = "%d types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes)" % sum(y["table"] == liste[:-5] for y in tous)
        else:
            valeurs = ", ".join("`%s`" % code for code, _l in LISTES[liste])
        g.append("| `%s` | %s | %s |" % (nom, valeurs, ", ".join(dict.fromkeys(qui))))

    # les règles topologiques sont recopiées de topologie.md, numérotées : un seul texte à tenir
    topo = (ICI / "specification" / "topologie.md").read_text("utf-8")
    partie = lambda titre: topo.split("\n## %s\n" % titre)[1].split("\n## ")[0].strip()
    g += ["", "### 4. Les règles topologiques", "", "Comment les objets se relient dans l'espace. « Contrôlé » dit si un outil refuse le fichier quand la règle n'est pas suivie.", ""]
    rang = 0
    for ligne in partie("Les règles").split("\n"):
        if ligne.startswith("|---"): ligne = "|---" + ligne
        elif ligne.startswith("| Règle |"): ligne = "| N° " + ligne
        elif ligne.startswith("| "): rang += 1; ligne = "| T%d " % rang + ligne
        g.append(ligne)
    assert rang, "topologie.md : aucune règle lue"
    g += ["", "**Les points d'accroche**", "", partie("Les points d'accroche")]

    p = ICI / "specification" / "modele_conceptuel.md"; s = p.read_text("utf-8")
    a, z = "<!-- AUTO:MCD -->", "<!-- FIN:MCD -->"; assert s.count(a) == s.count(z) == 1
    p.write_text(s[:s.index(a) + len(a)] + "\n" + "\n".join(g).rstrip() + "\n" + s[s.index(z):], "utf-8")


def readme(tt):
    codes, definitions = [], lire_definitions(tt)
    for _c, titre, table, _l in fc.GROUPES:
        l = [t for t in tt if t["table"] == table]
        codes += ["<details>", "<summary><b>%s</b> · <code>%s</code> · %d types</summary>" % (titre, table, len(l)), "", "| Icône | Type | Définition | Code | Taille par défaut |", "|:---:|---|---|---|---:|"]
        codes += ['| <img src="../symbologie/apercu/%s__%s.png" height="%d" alt=""> | %s | %s | `%s` | %s |' % (t["famille"], t["code"], 40 if t["symb"] else 24, t["libelle"], definitions[t["table"], t["code"]], t["code"], ("%s m" % t["symb"]["taille_cadre_m"]).replace(".", ",") if t["symb"] else "trait") for t in l] + ["", "</details>", ""]
    geo = {ogr.wkbPoint: "point", ogr.wkbLineString: "ligne", ogr.wkbPolygon: "surface"}; titre = {g[2]: g[1] for g in fc.GROUPES}; champs = []
    for t, g, l in SCHEMA:
        champs += ["<details>", "<summary><b><code>%s</code></b> · %s · %d champs</summary>" % (t, geo[g], len(l)), "", "| Champ | Type | Obligatoire | Liste de valeurs | Contenu |", "|---|---|:---:|---|---|"]
        for n, y, o, d in l:
            li = liste_du_champ(t, n); champs.append("| `%s` | %s | %s | %s | %s |" % (n, {R: "décimal"}.get(y, y), "oui" if o else "", "les types de la famille « %s »" % titre[t] if n == "type" else "`%s`" % li if li in LISTES else "", d))
        champs += ["| `geom` | %s | oui |  | Position, en Lambert 93 |" % geo[g], "", "</details>", ""]
    vals = ["| Liste | Valeurs |", "|---|---|"] + ["| `%s` | %s |" % (k, ", ".join("`%s` (%s)" % x for x in v)) for k, v in LISTES.items()]
    for fichier, blocs in (("specification/dictionnaire.md", (("CODES", codes), ("CHAMPS", champs), ("VALEURS", vals))),):
        p = ICI / fichier
        if not p.exists(): print(fichier, "absent : tables non écrites"); continue
        s = p.read_text("utf-8")
        for nom, bloc in blocs:
            a, z = "<!-- AUTO:%s -->" % nom, "<!-- FIN:%s -->" % nom; assert s.count(a) == s.count(z) == 1, nom
            s = s[:s.index(a) + len(a)] + "\n" + "\n".join(bloc).rstrip() + "\n" + s[s.index(z):]
        p.write_text(s, "utf-8")
        ko = [x for x in re.findall(r'\]\((?!http|#)([^)#]+)\)|src="(?!http)([^"]+)"', s) if not (p.parent / (x[0] or x[1])).exists()]; assert not ko, ko

def controles(tt, vide, ex):
    assert len(tt) == 101 and len({(t["table"], t["code"]) for t in tt}) == 101 and all(re.fullmatch("[a-z_]+", t["code"]) for t in tt)
    d = ogr.Open(str(vide)); assert all(d.GetLayer(i).GetFeatureCount() == 0 for i in range(d.GetLayerCount()) if d.GetLayer(i).GetName() not in ("anc_metadonnees", "anc_liste_valeurs", "layer_styles"))
    d = ogr.Open(str(ex)); ids, fils, liens = set(), set(), []; codes = {(t["table"], t["code"]) for t in tt}
    for table, *_ in SCHEMA:
        for f in d.GetLayerByName(table):
            v = f.items(); ids.add(v["id"]); fils |= {v["id"]} if table == "anc_filiere" else set(); assert table in ("anc_filiere", "anc_contour") or (table, v["type"]) in codes, v
            liens += [v[k] for k in ("id_debut", "id_fin", "id_ouvrage") if v.get(k)]; assert "id_filiere" not in v or v["id_filiere"] in fils
            for k, x in v.items():
                if k in DATES and x: datetime.date.fromisoformat(x)
                li = LISTES.get(liste_du_champ(table, k)); assert not li or x is None or x in dict(li), (k, x)
    assert set(liens) <= ids
    for f in (vide, ex):
        o = f.read_bytes(); assert not any(m in o for m in (b"Users", b"abonne")), f
    print("contrôles : OK ;", len(tt), "types ;", len(ids), "objets fictifs")

def nomenclatures():
    """schemas/1.0/nomenclatures/ : une liste de valeurs par fichier CSV."""
    d = ICI / "schemas" / ("%s.0" % VERSION.split(".")[0]) / "nomenclatures"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    listes = dict(LISTES)
    for t in types(): listes.setdefault(t["table"] + ".type", []).append((t["code"], t["libelle"]))
    for nom, valeurs in listes.items():
        with open(d / (nom + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";"); w.writerow(["code", "libelle"]); w.writerows(valeurs)

def styles(chemin):
    """symbologie/styles/ : les styles QGIS du modèle, un fichier QML par table."""
    d = SYMB / "styles"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    for table, *_ in SCHEMA:
        v = couche(chemin, table); v.loadDefaultStyle(); message, fait = v.saveNamedStyle(str(d / (table + ".qml"))); assert fait, message

def livrer(*fichiers):
    """Referme le journal « WAL » laissé par QGIS : ce mode empêche d'ouvrir un GeoPackage en lecture seule ou sur certains lecteurs réseau."""
    import gc, sqlite3
    gc.collect()
    for f in fichiers:
        c = sqlite3.connect(f, timeout=10); c.execute("pragma journal_mode=delete"); c.close(); assert Path(f).read_bytes()[18:20] == b"\x01\x01", "journal WAL encore ouvert : %s" % f

if __name__ == "__main__":
    app = QgsApplication([], True); app.initQgis()
    tt = list(types()); V, E = MODELE, EXEMPLE
    if "readme" not in sys.argv: icones(tt); gpkg(V, tt); gpkg(E, tt, exemple()); rendu(E)   # « readme » : refait seulement les tableaux, listes et styles
    readme(tt); mcd(); controles(tt, V, E); nomenclatures(); styles(V); livrer(V, E)
    sys.stdout.flush(); os._exit(0)
