# -*- coding: utf-8 -*-
"""Types de Septik et codes Flash-ANC, lus par fabrique_modele.py. Lecture seule sur Septik."""
import json, pathlib

ICI = pathlib.Path(__file__).resolve().parents[2]
WEB = ICI.parent / "Septik_ANC" / "appli" / "web"
CAT = json.loads((WEB / "catalogue.json").read_text("utf-8-sig"))

# redites de Septik, sans ligne à elles : type Septik -> type Septik qui les regroupe
REDITES = {"tranchees_d_epandage_5x12m": "tranchees_d_epandage", "tranchees_d_epandage_6x11m": "tranchees_d_epandage"}

# (groupe, titre, table, [(type Septik, code Flash-ANC)])
GROUPES = [
 ("conduites", "Conduites", "anc_canalisation", [
     ("canalisation_eu", "eaux_usees"),
     ("canalisation_ep", "eaux_pluviales"),
     ("canalisation", "non_precise"),
     ("tranchee_drainante", "tranchee_drainante"),
     ("drain_ep", "drain_ep"),
     ("epandage_ep", "epandage_ep"),
     ("tranchee_filtrante_traitement", "tranchee_filtrante_traitement"),
     ("tranchee_filtrante", "tranchee_filtrante"),
     ("ventilation", "ventilation"),
     ("gaine_electrique", "gaine_electrique"),
     ("gaine_alimentation", "gaine_alimentation"),
 ]),
 ("regards", "Regards et relevage", "anc_regard", [
     ("regard", "visite"),
     ("regard_controle", "controle"),
     ("regard_repartition", "repartition"),
     ("regard_bouclage", "bouclage"),
     ("regard_collecte", "collecte"),
     ("regard_prelevement", "prelevement"),
     ("te_de_visite", "te_visite"),
     ("descente_toiture_regard", "descente_toiture"),
     ("siphon", "siphon"),
     ("siphon_de_sol", "siphon_sol"),
     ("grille_ep", "grille"),
     ("caniveau", "caniveau"),
     ("collecteur_pluvial", "collecteur_pluvial"),
     ("vanne", "vanne"),
     ("pompe_relevage", "pompe_relevage"),
     ("chasse_a_auger", "chasse_auget"),
 ]),
 ("evacuation", "Évacuation", "anc_evacuation", [
     ("rejet", "rejet"),
     ("puits_infiltration", "puits_infiltration"),
     ("puits_perdu", "puits_perdu"),
     ("puits_perdu_ep", "puits_pluvial"),
     ("tranchees_infiltration", "tranchees_infiltration"),
     ("lit_infiltration", "lit_infiltration"),
     ("zone_infiltration", "zone_infiltration"),
     ("infiltration_graviers", "infiltration_graviers"),
     ("evacuation_attente", "en_attente"),
 ]),
 ("ventilation", "Ventilation", "anc_ventilation", [
     ("ventilation_primaire", "primaire"),
     ("ventilation_secondaire", "secondaire"),
     ("ventilation", "epandage_ou_autre"),
 ]),
 ("pretraitement", "Prétraitement", "anc_pretraitement", [
     ("fte", "fosse_toutes_eaux"),
     ("fte_prefiltre", "fosse_toutes_eaux_prefiltre"),
     ("fte_decolloideur", "fosse_toutes_eaux_decolloideur"),
     ("fosse_septique", "fosse_septique"),
     ("fosse_etanche", "fosse_etanche"),
     ("fosse_artisanale", "fosse_artisanale"),
     ("fosse_generique", "fosse_non_precisee"),
     ("decanteur_digesteur", "decanteur_digesteur"),
     ("bac_decantation", "bac_decantation"),
     ("bac_a_graisse", "bac_a_graisse"),
     ("debourbeur", "debourbeur"),
     ("separateur_hydrocarbure", "separateur_hydrocarbure"),
     ("prefiltre", "prefiltre"),
     ("filtre_pouzzolane", "filtre_pouzzolane"),
     ("filtre_pra", "filtre_pra"),
 ]),
 ("traitement", "Traitement", "anc_traitement", [
     ("tranchees_d_epandage", "tranchees_epandage"),
     ("lit_epandage", "lit_epandage"),
     ("epandage", "epandage_non_precise"),
     ("fsvd", "filtre_sable_vertical_draine"),
     ("fsvnd", "filtre_sable_vertical_non_draine"),
     ("fshd", "filtre_sable_horizontal_draine"),
     ("fsh", "filtre_sable_horizontal"),
     ("filtre_sable_septodiffuseurs", "filtre_sable_septodiffuseurs"),
     ("septodiffuseurs", "septodiffuseurs"),
     ("filtre_zeolite", "filtre_zeolite"),
     ("tertre_draine", "tertre_draine"),
     ("tertre_non_draine", "tertre_infiltration"),
     ("drains", "drains"),
     ("patte_d_araignee", "patte_d_araignee"),
     ("filtre_epurateur", "filtre_epurateur"),
     ("filtre_epurateur_cheminement", "filtre_epurateur_cheminement"),
     ("filtre_bacterien", "filtre_bacterien"),
     ("filtre_cheminement_lent", "filtre_cheminement_lent"),
     ("plateau_bacterien", "plateau_bacterien"),
     ("plateau_absorbant", "plateau_absorbant"),
 ]),
 ("agree", "Dispositifs agréés", "anc_dispositif_agree", [
     ("micro_station", "microstation"),
     ("filtre_compact", "filtre_compact"),
     ("filtre_coco", "filtre_coco"),
     ("filtre_plante", "filtre_plante"),
 ]),
 ("autour", "Autour de l'installation", "anc_environnement", [
     ("habitation", "habitation"),
     ("mobile_home", "mobile_home"),
     ("puits", "puits"),
     ("source", "source"),
     ("mare", "mare"),
     ("piscine", "piscine"),
     ("citerne_ep", "citerne_ep"),
     ("reserve_d_eau", "reserve_d_eau"),
     ("retention_ep", "retention_ep"),
     ("fosse_a_purin", "fosse_a_purin"),
     ("aire_compostage", "aire_compostage"),
     ("arbre", "arbre"),
     ("wc", "wc"),
     ("wc_exterieur_chimique", "wc_exterieur_chimique"),
     ("toilette_seche", "toilette_seche"),
     ("douche", "douche"),
     ("baignoire", "baignoire"),
     ("sanibroyeur", "sanibroyeur"),
     ("evier", "evier"),
     ("lave_linge", "lave_linge"),
     ("sens_ecoulement", "sens_ecoulement"),
     ("traces_eu", "traces_eu"),
     ("priorite", "priorite"),
 ]),
]

# classe écrite dans la colonne technique « classe_star_elec » du modèle, gardée pour la compatibilité
CLASSES = {
 "conduites": {"canalisation_eu": "Cheminement", "canalisation_ep": "Cheminement", "canalisation": "Cheminement", "tranchee_drainante": "Cheminement", "drain_ep": "Cheminement", "epandage_ep": "Cheminement", "tranchee_filtrante_traitement": "", "tranchee_filtrante": "", "ventilation": "Cheminement", "gaine_electrique": "Fourreau", "gaine_alimentation": "Fourreau"},
 "regards": {"regard": "Regard", "regard_controle": "Regard", "regard_repartition": "Regard", "regard_bouclage": "Regard", "regard_collecte": "Regard", "regard_prelevement": "Regard", "te_de_visite": "NoeudReseau", "descente_toiture_regard": "NoeudReseau", "siphon": "NoeudReseau", "siphon_de_sol": "NoeudReseau", "grille_ep": "NoeudReseau", "caniveau": "Cheminement", "collecteur_pluvial": "Cheminement", "vanne": "NoeudReseau", "pompe_relevage": "NoeudReseau", "chasse_a_auger": "Conteneur"},
 "evacuation": {"rejet": "NoeudReseau", "puits_infiltration": "Conteneur", "puits_perdu": "Conteneur", "puits_perdu_ep": "Conteneur", "tranchees_infiltration": "Conteneur", "lit_infiltration": "Conteneur", "zone_infiltration": "Conteneur", "infiltration_graviers": "Conteneur", "evacuation_attente": ""},
 "ventilation": {"ventilation_primaire": "NoeudReseau", "ventilation_secondaire": "NoeudReseau", "ventilation": "NoeudReseau"},
 "pretraitement": {"fte": "Conteneur", "fte_prefiltre": "Conteneur", "fte_decolloideur": "Conteneur", "fosse_septique": "Conteneur", "fosse_etanche": "Conteneur", "fosse_artisanale": "Conteneur", "fosse_generique": "Conteneur", "decanteur_digesteur": "Conteneur", "bac_decantation": "Conteneur", "bac_a_graisse": "Conteneur", "debourbeur": "Conteneur", "separateur_hydrocarbure": "Conteneur", "prefiltre": "Conteneur", "filtre_pouzzolane": "Conteneur", "filtre_pra": "Conteneur"},
 "traitement": {"tranchees_d_epandage": "Conteneur", "lit_epandage": "Conteneur", "epandage": "Conteneur", "fsvd": "Conteneur", "fsvnd": "Conteneur", "fshd": "Conteneur", "fsh": "Conteneur", "filtre_sable_septodiffuseurs": "Conteneur", "septodiffuseurs": "Conteneur", "filtre_zeolite": "Conteneur", "tertre_draine": "Conteneur", "tertre_non_draine": "Conteneur", "drains": "Conteneur", "patte_d_araignee": "Conteneur", "filtre_epurateur": "Conteneur", "filtre_epurateur_cheminement": "Conteneur", "filtre_bacterien": "Conteneur", "filtre_cheminement_lent": "Conteneur", "plateau_bacterien": "Conteneur", "plateau_absorbant": "Conteneur"},
 "agree": {"micro_station": "Conteneur + Materiel", "filtre_compact": "Conteneur + Materiel", "filtre_coco": "Conteneur + Materiel", "filtre_plante": "Conteneur + Materiel"},
 "autour": {"habitation": "", "mobile_home": "", "puits": "", "source": "", "mare": "", "piscine": "", "citerne_ep": "", "reserve_d_eau": "", "retention_ep": "", "fosse_a_purin": "", "aire_compostage": "", "arbre": "", "wc": "", "wc_exterieur_chimique": "", "toilette_seche": "", "douche": "", "baignoire": "", "sanibroyeur": "", "evier": "", "lave_linge": "", "sens_ecoulement": "", "traces_eu": "", "priorite": ""},
}

def nom(t, conduite):
    if conduite: return next(c["libelle"] for c in CAT["conduites"] if c["cle"] == t)
    return CAT["symboles"][t]["nom"]


def exhaustif():
    vus = {t for _c, _n, _t, l in GROUPES[1:] for t, *_ in l}
    tous = {t for f in CAT["familles"] for t in f["types"]}
    for g in GROUPES: assert len({l[1] for l in g[3]}) == len(g[3]), "un code Flash-ANC par type : " + g[0]
    c = {t for t, _code in GROUPES[0][3]}; tc = {x["cle"] for x in CAT["conduites"]}
    assert not vus & set(REDITES) and set(REDITES.values()) <= vus, "redites"
    vus |= set(REDITES)
    assert vus == tous and c == tc, (tous ^ vus, c ^ tc)


exhaustif()
