# -*- coding: utf-8 -*-
"""Fabrique telechargement/flash_anc_demonstration.gpkg : des filières FICTIVES qui montrent toutes les icônes et toutes les conduites.
Ce sont des exemples de dessin, pas des filières conseillées ni conformes. Usage : python-qgis-ltr.bat fabrique_demonstration.py [images]"""
import os, sys, uuid
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import fabrique_modele as fm
from qgis.core import (QgsApplication, QgsCoordinateReferenceSystem, QgsMapRendererParallelJob, QgsMapSettings, QgsPalLayerSettings, QgsRectangle, QgsTextBufferSettings, QgsTextFormat, QgsUnitTypes, QgsVectorLayerSimpleLabeling, Qgis)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor, QFont, QImage, QPainter
# (titre, chaîne d'ouvrages de gauche à droite, {rang: ouvrage posé au-dessus}, conduite)   « > » dans la chaîne : conduite différente avant l'ouvrage
F, EP = "eaux_usees", "eaux_pluviales"
FILIERES = [
 ("Filtre à sable vertical drainé", "visite fosse_toutes_eaux repartition filtre_sable_vertical_draine collecte rejet", {0: "bac_a_graisse", 1: "secondaire"}, F),
 ("Filtre à sable vertical non drainé", "visite fosse_toutes_eaux_prefiltre repartition filtre_sable_vertical_non_draine bouclage", {1: "primaire"}, F),
 ("Filtre à sable horizontal drainé", "visite fosse_toutes_eaux_decolloideur repartition filtre_sable_horizontal_draine collecte puits_infiltration", {}, F),
 ("Filtre à sable horizontal", "visite fosse_toutes_eaux prefiltre repartition filtre_sable_horizontal tranchees_infiltration", {}, F),
 ("Filtre à sable par septodiffuseurs", "visite fosse_toutes_eaux filtre_sable_septodiffuseurs collecte lit_infiltration", {}, F),
 ("Septodiffuseurs", "visite fosse_toutes_eaux chasse_auget septodiffuseurs", {}, F),
 ("Tranchées d'épandage", "visite fosse_toutes_eaux repartition tranchees_epandage bouclage", {4: "epandage_ou_autre"}, F),
 ("Lit d'épandage après relevage", "visite fosse_toutes_eaux pompe_relevage vanne lit_epandage bouclage", {}, F),
 ("Épandage ancien, réseau non précisé", "fosse_non_precisee epandage_non_precise", {}, "non_precise"),
 ("Tranchées filtrantes de traitement", "visite fosse_toutes_eaux repartition >tranchee_filtrante_traitement bouclage", {}, F),
 ("Filtre à zéolite", "visite fosse_toutes_eaux_prefiltre filtre_zeolite prelevement infiltration_graviers", {}, F),
 ("Tertre drainé", "visite fosse_toutes_eaux pompe_relevage tertre_draine collecte rejet", {}, F),
 ("Tertre d'infiltration", "visite fosse_toutes_eaux pompe_relevage vanne tertre_infiltration", {}, F),
 ("Micro-station", "visite microstation prelevement zone_infiltration", {}, F),
 ("Filtre compact", "visite fosse_toutes_eaux filtre_compact prelevement rejet", {}, F),
 ("Filtre à coco", "visite fosse_toutes_eaux filtre_coco prelevement puits_infiltration", {}, F),
 ("Filtre planté", "visite filtre_plante controle zone_infiltration", {}, F),
 ("Fosse étanche", "visite siphon fosse_etanche", {}, F),
 ("Fosse en attente d'évacuation", "visite fosse_toutes_eaux en_attente", {}, F),
 ("Drains", "fosse_septique repartition drains", {}, F),
 ("Patte d'araignée", "fosse_septique filtre_pouzzolane patte_d_araignee", {}, F),
 ("Filtre épurateur", "fosse_septique filtre_epurateur puits_perdu", {}, F),
 ("Filtre épurateur à cheminement", "fosse_artisanale filtre_epurateur_cheminement >tranchee_filtrante puits_perdu", {}, F),
 ("Filtre bactérien", "decanteur_digesteur filtre_bacterien rejet", {}, F),
 ("Filtre à cheminement lent", "fosse_septique filtre_cheminement_lent rejet", {}, F),
 ("Plateau bactérien", "fosse_septique filtre_pra plateau_bacterien rejet", {}, F),
 ("Plateau absorbant", "fosse_toutes_eaux plateau_absorbant", {}, F),
 ("Eaux d'un garage", "siphon_sol debourbeur separateur_hydrocarbure controle rejet", {}, EP),
 ("Eaux de toiture", "descente_toiture te_visite bac_decantation collecteur_pluvial puits_pluvial", {}, EP),
 ("Eaux du terrain", "grille caniveau >tranchee_drainante visite >drain_ep controle >epandage_ep infiltration_graviers", {}, EP),
]
# le bac de décantation et les gaines complètent la liste ci-dessous
GAINES = [("Lit d'épandage après relevage", 2, "gaine_electrique"), ("Micro-station", 1, "gaine_alimentation")]
COL, LARG, HAUT, X0, Y0 = 3, 50.0, 17.5, 700200.0, 6600000.0

# fosses plus larges que les regards, comme dans le modèle (demande du 26/12/2026) : 2 m de large contre 1,55 m
FOSSES = ("fosse_toutes_eaux", "fosse_toutes_eaux_prefiltre", "fosse_toutes_eaux_decolloideur", "fosse_septique", "fosse_non_precisee")

def taille(t):
    """Taille de l'icône dans la démonstration : les grands ouvrages sont réduits, les petits agrandis."""
    if t["code"] in FOSSES: return 5.2
    if t["septik"] in fm.PETITS_FILTRES: return round(t["symb"]["taille_cadre_m"] * 1.3, 2)   # même agrandissement que les fosses
    mini = 2.0 if t["table"] == "anc_regard" and t["code"] not in ("te_visite", "descente_toiture", "collecteur_pluvial") else 2.6
    return min(8.0, max(mini, t["symb"]["taille_cadre_m"]))

def donnees(tt):
    par = {t["code"]: t for t in tt if t["symb"]}; out = []; vus = set(); gid = lambda n: str(uuid.uuid5(uuid.NAMESPACE_URL, "flash_anc/demonstration/" + n))
    for n, (titre, chaine, dessus, cond) in enumerate(FILIERES):
        nom = "D-%02d" % (n + 1); x0, y = X0 + (n % COL) * LARG, Y0 - (n // COL) * HAUT; fi = gid(nom)
        out.append(("anc_filiere", "POINT (%s %s)" % (x0 - 5, y), dict(id=fi, numero=nom, nature_plan="schema_indicatif", organisme="Bureau d'études fictif", date_dessin="2026-05-05", insee_commune="00000", commentaire=titre)))
        def ouvrage(code, x, y, cle, tourne=None):
            t = par[code]; vus.add(code); s = taille(t); p = {q["t"]: q["x"] for q in t["symb"]["ports"]}; e, so = p.get("E", 50), p.get("S", 94); rot = 0
            if e > so: e, so, rot = 100 - e, 100 - so, 180
            if tourne is not None: rot = tourne
            v = dict(id=gid(cle), id_filiere=fi, type=code, constat="vu", etat_service="en_service", taille_m=s, rotation=rot)
            if t["table"] == "anc_regard": v["type_reseau"] = "assaep" if cond == EP else "assaeu"
            out.append((t["table"], "POINT (%s %s)" % (x, y), v)); return dict(id=v["id"], x=x, y=y, s=s, t=t, pts=fm.ports(t, s, rot, x, y), e=x + (e - 50) / 100 * s, so=x + (so - 50) / 100 * s)
        def conduite(ty, a, b, pts, cle):
            vus.add(ty); v = dict(id=gid(cle), id_filiere=fi, type=ty, constat="vu", etat_service="en_service", sens="trace", id_debut=a, id_fin=b)
            if ty in (F, EP): v["type_reseau"] = "assaeu" if ty == F else "assaep"
            out.append(("anc_canalisation", "LINESTRING (%s)" % ", ".join("%s %s" % q for q in pts), {k: z for k, z in v.items() if z}))
        av, lien, places = None, cond, []
        for i, m in enumerate(chaine.split()):
            if m[0] == ">": lien = m[1:]; continue
            s = taille(par[m]); sp = lien != cond
            x = x0 if av is None else av["x"] + max(av["s"] / 2 + s / 2 + (9 if sp else 2.6), 6.6); o = ouvrage(m, x, y, "%s/%d" % (nom, i))
            if av:
                for dy in ((2.2, 0, -2.2) if lien == "tranchee_filtrante_traitement" else (0,)): conduite(lien, av["id"], o["id"], [(av["so"], y)] + ([(av["so"] + 1.2, y + dy), (o["e"] - 1.2, y + dy)] if dy else []) + [(o["e"], y)], "%s/c%d/%s" % (nom, i, dy))
            places.append(o); av, lien = o, cond
        for i, code in dessus.items():
            a = places[i]; vent = code in ("primaire", "secondaire", "epandage_ou_autre")
            b = ouvrage(code, a["x"], y + 6.2, nom + "/h%d" % i, None if vent else 90); de, vers = (a, b) if vent else (b, a)    # tournée de 90° : la sortie est en bas
            pts = [(a["x"], y + fm.bord_haut(a["t"]) * a["s"]), (b["x"], b["y"])] if vent else fm.liaison(b["pts"], a["pts"])
            conduite("ventilation" if vent else F, de["id"], vers["id"], pts, nom + "/v%d" % i)
        for t, i, g in GAINES:
            if t != titre: continue
            a = places[i]
            if g == "gaine_electrique": x, fin = a["x"], (a["x"], y + fm.bord_haut(a["t"]) * a["s"])    # au bord du dessin
            else: x, fin = a["e"], (a["e"], y)    # la gaine d'alimentation finit sur l'entrée
            conduite(g, None, a["id"], [(x - 8, y + 6), (x, y + 6), fin], nom + "/g")
    manque = {t["code"] for t in tt if t["groupe"] != "autour"} - vus; assert not manque, "types non montrés : %s" % sorted(manque)
    return out

def etiquettes(v, table):
    if table in ("anc_canalisation", "anc_contour"): return
    p = QgsPalLayerSettings(); p.isExpression = True; fil = table == "anc_filiere"; f = QgsTextFormat(); po = QFont("Arial"); po.setBold(fil); f.setFont(po); f.setSize(1.15 if fil else .8); f.setSizeUnit(QgsUnitTypes.RenderUnit.RenderMapUnits); f.setColor(QColor("#17424d" if fil else "#333333"))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(.6); b.setColor(QColor("white")); f.setBuffer(b); p.setFormat(f)
    p.fieldName = '"numero" || \' · \' || "commentaire"' if fil else 'represent_value("type")'; p.autoWrapLength = 0 if fil else 15; p.multilineAlign = QgsPalLayerSettings.MultiLineAlign.MultiCenter
    p.geometryGeneratorEnabled = True; p.geometryGeneratorType = QgsUnitTypes.GeometryType.PointGeometry if hasattr(QgsUnitTypes, "GeometryType") else Qgis.GeometryType.Point
    p.geometryGenerator = "translate($geometry, 0, 8.6)" if fil else "translate($geometry, 0, -0.5 * \"taille_m\" - 0.3)"
    p.placement = Qgis.LabelPlacement.OverPoint; ls = p.pointSettings() if hasattr(p, "pointSettings") else None; q = Qgis.LabelQuadrantPosition.Right if fil else Qgis.LabelQuadrantPosition.Below
    (ls.setQuadrant(q), p.setPointSettings(ls)) if ls is not None else setattr(p, "quadOffset", q)
    v.setLabeling(QgsVectorLayerSimpleLabeling(p)); v.setLabelsEnabled(True)

# schémas du README : (fichier, numéros des filières)
PLANCHES = [("filieres_1_filtres_a_sable", (1, 2, 3, 4, 5, 6)), ("filieres_2_epandages_et_tertres", (7, 8, 9, 10, 12, 13)), ("filieres_3_zeolite_et_agrees", (11, 14, 15, 16, 17)),
            ("filieres_4_fosses_seules_et_anciens", (18, 19, 20, 21, 22, 23, 24, 25, 26, 27)), ("filieres_5_eaux_pluviales", (28, 29, 30))]

def planches(m):
    """Découpe la vue d'ensemble en images à deux colonnes, lisibles sur GitHub."""
    e = 17; m.setOutputSize(QSize(int(COL * LARG * e), int(10 * HAUT * e))); m.setExtent(QgsRectangle(X0 - 6, Y0 + 10 - 10 * HAUT, X0 - 6 + COL * LARG, Y0 + 10))
    j = QgsMapRendererParallelJob(m); j.start(); j.waitForFinished(); g = j.renderedImage(); l, h = int(LARG * e), int(HAUT * e)
    assert sorted(n for _, ns in PLANCHES for n in ns) == list(range(1, len(FILIERES) + 1))
    for nom, ns in PLANCHES:
        im = QImage(2 * l, (len(ns) + 1) // 2 * h, QImage.Format.Format_RGB32); im.fill(QColor("white")); q = QPainter(im)
        for i, n in enumerate(ns): q.drawImage(i % 2 * l, i // 2 * h, g, (n - 1) % COL * l, (n - 1) // COL * h, l, h)
        q.end(); assert im.save(str(fm.ICI / "images" / (nom + ".png")))

if __name__ == "__main__":
    app = QgsApplication([], True); app.initQgis(); tt = list(fm.types()); D = fm.ICI / "telechargement" / "flash_anc_demonstration.gpkg"; d = donnees(tt)
    if "images" not in sys.argv: fm.AVANT_STYLE = etiquettes; fm.gpkg(D, tt, d)   # « images » : refait seulement les images
    fm.controles(tt, fm.ICI / "telechargement" / "flash_anc_modele.gpkg", D)
    cs = [fm.couche(D, t) for t in ("anc_filiere", *[t for t in fm.TABLES.values() if t != "anc_canalisation"], "anc_canalisation")]
    m = QgsMapSettings(); m.setLayers(cs); m.setDestinationCrs(QgsCoordinateReferenceSystem("EPSG:2154")); m.setBackgroundColor(QColor("white")); m.setOutputSize(QSize(1800, 2050)); m.setExtent(QgsRectangle(X0 - 8, Y0 - 9 * HAUT - 8, X0 + 3 * LARG - 8, Y0 + 11))
    j = QgsMapRendererParallelJob(m); j.start(); j.waitForFinished(); j.renderedImage().save(str(fm.ICI / "images" / "demonstration.png"))
    planches(m); del m, j, cs; fm.livrer(D, fm.ICI / "telechargement" / "flash_anc_modele.gpkg")
    print(len(FILIERES), "filières ;", len(d), "objets"); sys.stdout.flush(); os._exit(0)
