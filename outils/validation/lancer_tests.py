# -*- coding: utf-8 -*-
"""Essais de conformité de Flash-ANC. À passer avant toute publication.

Usage, avec le Python de QGIS :  python-qgis-ltr.bat lancer_tests.py

1. Chaque fichier de tests/ donne le résultat annoncé dans tests/attendus.csv.
2. La liste nature_plan est toujours celle de la 1.0.
3. Les exemples d'aujourd'hui et les fichiers d'une version plus récente sont lus par les outils de chaque version déjà publiée
   (tags v1.01 et suivants). Sans git ou sans tag, l'essai est incomplet, donc raté.
Le plugin a le même essai : essais/essai_versions.py du dépôt SchémANC."""
import csv, io, os, re, shutil, subprocess, sys, tarfile, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import valider
from valider import gv

NATURE_PLAN = {"schema_indicatif", "recolement"}    # figée jusqu'à la 2.0 : ne pas modifier avec la liste du modèle
A_LIRE = ("exemples/gml/flash_anc_exemple.gml", "exemples/geopackage/flash_anc_exemple.gpkg", "exemples/geopackage/flash_anc_demonstration.gpkg",
          "tests/compatibilite/futur_1_9.gml", "tests/compatibilite/futur_1_9.gpkg")
rates = []
# le Python de QGIS ne voit pas toujours git dans son PATH
GIT = shutil.which("git") or os.path.join(os.environ.get("ProgramFiles", ""), "Git", "cmd", "git.exe")


def ok(nom, vrai, detail=""):
    print("OK  " if vrai else "RATÉ", nom, "" if vrai else detail)
    if not vrai: rates.append(nom)


def fichiers_attendus():
    try:
        charge = valider.schema()
    except Exception as e:    # sans schéma, les attentes XSD ne sont pas vérifiées : l'essai est incomplet, pas réussi
        charge = None; ok("schéma XSD chargé", False, str(e))
    with open(ICI / "tests" / "attendus.csv", encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f, delimiter=";"):
            fichier = ICI / l["fichier"]
            bon, phrases = valider.controle_outil(fichier)
            ok("outil  %s" % l["fichier"], bon == (l["outil"] == "accepte") and l["message"] in " | ".join(phrases), phrases[:3])
            if charge is not None and l["xsd"] != "-":
                accepte, erreur = valider.controle_xsd(fichier, charge)
                ok("xsd    %s" % l["fichier"], accepte == (l["xsd"] == "accepte"), erreur)


def versions_publiees():
    """Les tags du dépôt à partir de v1.01 : ceux dont les outils doivent lire un fichier plus récent."""
    try:
        tags = subprocess.run([GIT, "-C", str(ICI), "tag", "--list", "v*"], capture_output=True, check=True, text=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    numero = lambda t: tuple(int(x) for x in re.findall(r"\d+", t))
    return [t for t in tags if numero(t) >= (1, 1)]    # (1, 1) : v1.01, lue comme 1.1


def anciens_lecteurs():
    tags = versions_publiees()
    if not tags:
        ok("comparaison avec les versions publiées", False, "essai incomplet : pas de git, ou pas de tag v1.01"); return
    for tag in tags:
        with tempfile.TemporaryDirectory() as d:
            archive = subprocess.run([GIT, "-C", str(ICI), "archive", tag, "outils/conversion", "modeles"], capture_output=True, check=True).stdout
            with tarfile.open(fileobj=io.BytesIO(archive)) as t:
                for m in t.getmembers():
                    if m.isfile():
                        cible = Path(d) / Path(m.name).name; cible.write_bytes(t.extractfile(m).read())
            for fichier in A_LIRE:
                outil = "gml_vers_gpkg.py" if fichier.endswith(".gml") else "gpkg_vers_gml.py"
                sortie = Path(d) / ("lu.gpkg" if fichier.endswith(".gml") else "lu.gml")
                arguments = [str(ICI / fichier), str(sortie)] + ([str(Path(d) / "flash_anc_modele.gpkg")] if fichier.endswith(".gml") else [])
                code = "import sys; sys.path.insert(0, sys.argv[1]); import %s as m; m.convertir(*sys.argv[2:4]%s)" % (outil[:-3], ", sys.argv[4]" if len(arguments) == 3 else "")
                r = subprocess.run([sys.executable, "-B", "-c", code, d] + arguments, capture_output=True, text=True, errors="replace")
                ok("les outils %s lisent %s" % (tag, fichier), r.returncode == 0 and sortie.is_file(), r.stderr[-300:])
                sortie.unlink(missing_ok=True)


if __name__ == "__main__":
    fichiers_attendus()
    champs, listes = gv.modele_lu()
    ok("la liste nature_plan est figée", listes["nature_plan"] == NATURE_PLAN, sorted(listes["nature_plan"]))
    ok("le modèle n'a aucune colonne de nom", not any("redacteur" in c for c in champs.values()), [t for t, c in champs.items() if "redacteur" in c])
    anciens_lecteurs()
    print("%d essai(s) ratés" % len(rates) if rates else "tout est bon")
    sys.exit(bool(rates))
