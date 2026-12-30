# -*- coding: utf-8 -*-
"""Convertit un GeoPackage Flash-ANC en GeoJSON ou en CSV. Deux formats simples, pour consulter ; le GML reste le format d'échange contrôlé.

Usage, avec le Python de QGIS :
  python-qgis-ltr.bat gpkg_vers_geojson_csv.py entree.gpkg sortie.geojson     un seul fichier, en WGS 84
  python-qgis-ltr.bat gpkg_vers_geojson_csv.py entree.gpkg dossier_csv        un fichier CSV par table, en Lambert 93
Le GeoPackage est lu sans être modifié. La parcelle n'est jamais transmise. Une sortie qui existe déjà n'est jamais remplacée.
"""
import csv, json, os, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gpkg_vers_gml as gv

def lire(entree):
    """{table: (champs, [(valeurs, géométrie)])} : les seuls champs du modèle, sans la parcelle. Mêmes contrôles que pour le GML."""
    from osgeo import gdal, ogr
    ogr.UseExceptions()
    with tempfile.TemporaryDirectory() as d: gv.convertir(entree, Path(d) / "controle.gml")
    ds = gdal.OpenEx(str(entree), gdal.OF_VECTOR | gdal.OF_READONLY); modele = gv.modele_lu()[0]; r = {}
    for table in gv.CLASSES:
        c = ds.GetLayerByName(table)
        if c is None and table in gv.RECENTES: continue
        champs = [n for n in modele[table] if n not in gv.NON_ECHANGES]   # une colonne ajoutée par un logiciel ne sort jamais
        r[table] = (champs, [({n: v.get(n) for n in champs}, x.GetGeometryRef().Clone()) for x in c for v in (x.items(),)])
    return r

def geojson(entree, sortie):
    """RFC 7946 : longitude puis latitude, WGS 84. « table » dit de quelle table vient l'objet ; un champ vide n'est pas écrit."""
    from osgeo import osr
    osr.UseExceptions(); a, b = osr.SpatialReference(), osr.SpatialReference(); a.ImportFromEPSG(2154); b.ImportFromEPSG(4326)
    for s in (a, b): s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    t = osr.CoordinateTransformation(a, b); objets = []
    if not Path(sortie).parent.is_dir(): raise gv.Refus("le dossier de sortie n'existe pas : %s" % Path(sortie).parent)
    for table, (_c, lignes) in lire(entree).items():
        for v, g in lignes:
            if g is not None: g.Transform(t); g = json.loads(g.ExportToJson(["COORDINATE_PRECISION=8", "RFC7946=YES"]))
            objets.append({"type": "Feature", "id": v["id"], "properties": {"table": table, **{k: x for k, x in v.items() if x not in (None, "")}}, "geometry": g})
    tete = '{"type": "FeatureCollection", "name": "Flash-ANC", "version_modele": "%s", "features": [\n' % gv.VERSION
    Path(sortie).write_text(tete + ",\n".join(json.dumps(o, ensure_ascii=False) for o in objets) + "\n]}\n", "utf-8"); return len(objets)

def tableur(entree, dossier):
    """Un CSV par table, pour un tableur en français : point-virgule, virgule décimale, UTF-8 avec BOM. La colonne « wkt » donne la géométrie en Lambert 93."""
    dossier = Path(dossier); n = 0; r = lire(entree); dossier.mkdir(parents=True, exist_ok=True)
    fr = lambda x: "" if x is None else repr(x).replace(".", ",") if isinstance(x, float) else "'" + x if isinstance(x, str) and x[:1] in tuple("=+-@\t") else x   # une apostrophe : Excel lit un texte, jamais une formule
    for table, (champs, lignes) in r.items():
        with open(dossier / (table + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";"); w.writerow(champs + ["wkt"])
            for v, g in lignes: w.writerow([fr(v[c]) for c in champs] + [g.ExportToWkt() if g is not None else ""]); n += 1
    return n

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    if os.path.exists(sys.argv[2]): sys.exit("%s existe déjà : choisissez un autre nom" % sys.argv[2])
    try: n = (geojson if sys.argv[2].lower().endswith((".geojson", ".json")) else tableur)(*sys.argv[1:3])
    except gv.Refus as x: sys.exit(str(x))
    print("%d objets écrits dans %s" % (n, sys.argv[2])); sys.stdout.flush(); os._exit(0)
