# -*- coding: utf-8 -*-
"""Fabrique deux pages autonomes dans Flash-ANC : correspondances.html (Septik / StaR-Eau / Flash-ANC) et
correspondances_star_elec.html (Septik / StaR-Elec / Flash-ANC). Les types Flash-ANC sont les mêmes dans les deux.

Usage : C:\\Python312\\python.exe -X utf8 fabrique_correspondances.py [dossier du dépôt StaR-Eau] [texte du PDF StaR-Elec v1.02]
Avec ces sources, chaque objet, champ et code cité est vérifié dans les textes officiels. Lecture seule sur Septik.
"""
import base64, html, json, pathlib, re, sys

ICI = pathlib.Path(__file__).resolve().parent.parent
WEB = ICI.parent / "Septik_ANC" / "appli" / "web"
CAT = json.loads((WEB / "catalogue.json").read_text("utf-8-sig"))
D, P, A, X = "direct", "partiel", "anc", "autre"
STATUTS = {D: "Direct", P: "Partiel", A: "Propre à l'ANC", X: "Autre standard"}

# (type Septik, objet StaR-Eau, [champ=valeur StaR-Eau], type Flash-ANC, statut, remarque)
CONDUITES = [
 ("canalisation_eu", "ass_canalisation", ["type_reseau=assaeu"], "eaux_usees", D, "Après le traitement, préciser « eaux traitées »."),
 ("canalisation_ep", "ass_canalisation", ["type_reseau=assaep"], "eaux_pluviales", D, "La liste « contenu » de StaR-Eau n'a pas de valeur pour le pluvial : le type de réseau suffit."),
 ("canalisation", "ass_canalisation", [], "non_precise", P, "Le type de réseau est obligatoire dans StaR-Eau et on ne le connaît pas."),
 ("tranchee_drainante", "ass_canalisation", ["fonction_canalisation=drain"], "tranchee_drainante", P, "Convient si la tranchée retire l'eau du sol."),
 ("drain_ep", "ass_canalisation", ["type_reseau=assaep", "fonction_canalisation=drain"], "drain_ep", P, "Même code StaR-Eau que la tranchée drainante ; le type de réseau fait la différence."),
 ("epandage_ep", "ass_gestion_epl_ligne", ["type_gestion_epl=tranchee_infiltration"], "epandage_ep", P, "StaR-Eau en fait une technique alternative pluviale, pas une canalisation."),
 ("tranchee_filtrante_traitement", "", [], "tranchee_filtrante_traitement", A, "Type gardé comme dans Septik (décidé le 26/12/2026)."),
 ("tranchee_filtrante", "", [], "tranchee_filtrante", A, "Usage à préciser avec toi."),
 ("ventilation", "", [], "ventilation", A, "StaR-Eau ne décrit pas les conduites d'air."),
 ("gaine_electrique", "", [], "gaine_electrique", X, "Relève de StaR-Elec."),
 ("gaine_alimentation", "", [], "gaine_alimentation", X, "Sens à confirmer : alimentation électrique ?"),
]
REGARDS = [
 ("regard", "ass_regard", ["type_regard=visite"], "visite", D, "Réseau « mixte » dans Septik : type_regard = mixte."),
 ("regard_controle", "ass_regard", ["type_regard=visite"], "controle", P, "Se lit comme un regard de visite ; la précision reste dans le type ANC."),
 ("regard_repartition", "ass_regard", [], "repartition", P, "L'objet existe, pas le type."),
 ("regard_bouclage", "ass_regard", [], "bouclage", P, "L'objet existe, pas le type."),
 ("regard_collecte", "ass_regard", [], "collecte", P, "L'objet existe, pas le type."),
 ("regard_prelevement", "ass_point_prelevement", ["type_point_prelevement=manuel"], "prelevement", P, "StaR-Eau décrit le point de prélèvement, pas le regard."),
 ("te_de_visite", "ass_piece", ["type_piece=te"], "te_visite", D, "Défini comme « pièce de visite ou d'accès »."),
 ("descente_toiture_regard", "ass_regard", ["type_reseau=assaep"], "descente_toiture", P, "Le regard existe, pas la descente de toiture."),
 ("siphon", "ass_ouvrage_special_point", ["type_ouvrage_special=siphon"], "siphon", P, "Dans StaR-Eau, c'est un siphon de réseau (vases communicants)."),
 ("siphon_de_sol", "", [], "siphon_sol", A, "Équipement de la maison."),
 ("grille_ep", "ass_engouffrement_point", ["type_engouffrement=grille"], "grille", D, "StaR-Eau distingue grille, avaloir et grille-avaloir."),
 ("caniveau", "ass_engouffrement_point", ["type_engouffrement=caniveau"], "caniveau", D, "Existe aussi en ligne dans StaR-Eau."),
 ("collecteur_pluvial", "ass_canalisation", ["type_reseau=assaep", "fonction_canalisation=collecte"], "collecteur_pluvial", P, "Point dans Septik, ligne dans StaR-Eau."),
 ("vanne", "ass_equipement", ["type_equipement=vanne"], "vanne", D, ""),
 ("pompe_relevage", "ass_pompage", ["type_pompage=relevement", "fonction_pompage=relevage"], "pompe_relevage", D, "Le nombre de pompes est obligatoire dans StaR-Eau."),
 ("chasse_a_auger", "ass_ouvrage_special_point", ["type_ouvrage_special=chasse"], "chasse_auget", D, "Défini comme un « lâcher d'un volume d'eau »."),
]
EVACUATION = [
 ("rejet", "ass_exutoire", ["destination=naturel", "destination=artificiel"], "rejet", D, "Cours d'eau : naturel. Fossé ou réseau pluvial : artificiel."),
 ("puits_infiltration", "ass_ouvrage_special_point", [], "puits_infiltration", P, "Cité dans la définition de l'objet, mais absent de sa liste de valeurs."),
 ("puits_perdu", "", [], "puits_perdu", A, "Ancien ouvrage, à distinguer du puits d'infiltration."),
 ("puits_perdu_ep", "ass_gestion_epl_point", ["type_gestion_epl=puits"], "puits_pluvial", P, "Existe pour le pluvial, sous le nom de puits d'infiltration."),
 ("tranchees_infiltration", "", [], "tranchees_infiltration", A, "Existe dans StaR-Eau, mais pour le pluvial seulement."),
 ("lit_infiltration", "", [], "lit_infiltration", A, ""),
 ("zone_infiltration", "", [], "zone_infiltration", A, ""),
 ("infiltration_graviers", "", [], "infiltration_graviers", A, ""),
 ("evacuation_attente", "", [], "en_attente", A, "Plutôt un état qu'un ouvrage."),
]
VENTIL = [
 ("ventilation_primaire", "", [], "primaire", A, "Rien sur l'air dans StaR-Eau."),
 ("ventilation_secondaire", "", [], "secondaire", A, "Rien sur l'air dans StaR-Eau."),
 ("ventilation", "", [], "epandage_ou_autre", A, "Rien sur l'air dans StaR-Eau."),
]
PRETRAIT = [
 ("fte", "", [], "fosse_toutes_eaux", A, "L'ouvrage principal de l'ANC, absent de StaR-Eau."),
 ("fte_prefiltre", "", [], "fosse_toutes_eaux_prefiltre", A, "Type gardé à part (décidé le 26/12/2026)."),
 ("fte_decolloideur", "", [], "fosse_toutes_eaux_decolloideur", A, "Type gardé à part (décidé le 26/12/2026)."),
 ("fosse_septique", "", [], "fosse_septique", A, "Eaux-vannes seules."),
 ("fosse_etanche", "", [], "fosse_etanche", A, "Accumulation, sans rejet."),
 ("fosse_artisanale", "", [], "fosse_artisanale", A, ""),
 ("fosse_generique", "", [], "fosse_non_precisee", A, ""),
 ("decanteur_digesteur", "", [], "decanteur_digesteur", A, "Le « décanteur » de StaR-Eau retient seulement les sables et particules."),
 ("bac_decantation", "ass_pretraitement", ["type_pretraitement=decanteur"], "bac_decantation", P, ""),
 ("bac_a_graisse", "ass_pretraitement", ["type_pretraitement=separateur_graisse"], "bac_a_graisse", D, ""),
 ("debourbeur", "ass_pretraitement", ["type_pretraitement=debourbeur"], "debourbeur", D, ""),
 ("separateur_hydrocarbure", "ass_pretraitement", ["type_pretraitement=separateur_hydrocarbure"], "separateur_hydrocarbure", D, ""),
 ("prefiltre", "", [], "prefiltre", A, ""),
 ("filtre_pouzzolane", "", [], "filtre_pouzzolane", A, "Type gardé à part (décidé le 26/12/2026)."),
 ("filtre_pra", "", [], "filtre_pra", A, "Terme à préciser avec toi."),
]
_ANC = "Ancien ouvrage : terme à préciser avec toi."
TRAITEMENT = [
 ("tranchees_d_epandage", "", [], "tranchees_epandage", A, "Toutes tailles, dont 5 x 12 m et 6 x 11 m : nombre, longueur et largeur vont dans les champs."),
 ("lit_epandage", "", [], "lit_epandage", A, ""),
 ("epandage", "", [], "epandage_non_precise", A, ""),
 ("fsvd", "", [], "filtre_sable_vertical_draine", A, ""),
 ("fsvnd", "", [], "filtre_sable_vertical_non_draine", A, ""),
 ("fshd", "", [], "filtre_sable_horizontal_draine", A, ""),
 ("fsh", "", [], "filtre_sable_horizontal", A, ""),
 ("filtre_sable_septodiffuseurs", "", [], "filtre_sable_septodiffuseurs", A, ""),
 ("septodiffuseurs", "", [], "septodiffuseurs", A, ""),
 ("filtre_zeolite", "", [], "filtre_zeolite", A, ""),
 ("tertre_draine", "", [], "tertre_draine", A, ""),
 ("tertre_non_draine", "", [], "tertre_infiltration", A, ""),
 ("drains", "", [], "drains", A, "À rapprocher des tranchées d'épandage ?"),
 ("patte_d_araignee", "", [], "patte_d_araignee", A, "Ancienne forme d'épandage."),
 ("filtre_epurateur", "", [], "filtre_epurateur", A, _ANC),
 ("filtre_epurateur_cheminement", "", [], "filtre_epurateur_cheminement", A, _ANC),
 ("filtre_bacterien", "", [], "filtre_bacterien", A, _ANC),
 ("filtre_cheminement_lent", "", [], "filtre_cheminement_lent", A, _ANC),
 ("plateau_bacterien", "", [], "plateau_bacterien", A, _ANC),
 ("plateau_absorbant", "", [], "plateau_absorbant", A, _ANC),
]
AGREE = [
 ("micro_station", "", [], "microstation", A, "Cultures fixées ou libres : à distinguer dans un champ ?"),
 ("filtre_compact", "", [], "filtre_compact", A, ""),
 ("filtre_coco", "", [], "filtre_coco", A, "Type gardé à part (décidé le 26/12/2026)."),
 ("filtre_plante", "", [], "filtre_plante", A, ""),
]
# ce qui entoure l'installation (décidé le 27/12/2026) : toute la famille « Autour » de Septik
AUTOUR = [(k, "", [], k, A, n) for k, n in (("habitation", ""), ("mobile_home", ""), ("puits", "Le champ « eau_consommation » dit si l'eau est bue."), ("source", "Même champ que le puits."), ("mare", ""), ("piscine", ""),
 ("citerne_ep", ""), ("reserve_d_eau", ""), ("retention_ep", ""), ("fosse_a_purin", ""), ("aire_compostage", ""), ("arbre", ""), ("wc", ""), ("wc_exterieur_chimique", ""), ("toilette_seche", ""), ("douche", ""),
 ("baignoire", ""), ("sanibroyeur", ""), ("evier", ""), ("lave_linge", ""),
 ("sens_ecoulement", "Repère de dessin."), ("traces_eu", ""), ("priorite", ""))]
# redites de Septik, sans ligne à elles : type Septik -> type Septik qui les regroupe
REDITES = {"tranchees_d_epandage_5x12m": "tranchees_d_epandage", "tranchees_d_epandage_6x11m": "tranchees_d_epandage"}
GROUPES = [
 ("conduites", "Conduites", "anc_canalisation", CONDUITES, "On suit StaR-Eau pour les canalisations ; ventilation et épandage restent propres à l'ANC."),
 ("regards", "Regards et relevage", "anc_regard", REGARDS, "On suit StaR-Eau, avec une liste de types ANC en plus. StaR-Eau répartit ces ouvrages dans plusieurs objets."),
 ("evacuation", "Évacuation", "anc_evacuation", EVACUATION, "Le rejet correspond ; l'infiltration des eaux usées traitées n'existe pas dans StaR-Eau."),
 ("ventilation", "Ventilation", "anc_ventilation", VENTIL, ""),
 ("pretraitement", "Prétraitement", "anc_pretraitement", PRETRAIT, "Table propre à l'ANC, même pour les ouvrages qui ont un équivalent."),
 ("traitement", "Traitement", "anc_traitement", TRAITEMENT, "Rien à reprendre : le « traitement » de StaR-Eau est la station d'épuration."),
 ("agree", "Dispositifs agréés", "anc_dispositif_agree", AGREE, "Propres à l'ANC, identifiés par leur numéro d'agrément."),
 ("autour", "Autour de l'installation", "anc_environnement", AUTOUR, "Ce ne sont pas des ouvrages d'assainissement, mais ils aident à lire le plan : la maison, le puits, les arbres."),
]
# (information, champ Septik, champ StaR-Eau, champ Flash-ANC, statut, remarque)
CHAMPS = [
 ("Identifiant", "id", "id_canalisation, id_noeud_reseau", "id", D, "Identifiant unique, conservé d'un logiciel à l'autre."),
 ("Rattachement à la filière", "id_filiere", "", "id_filiere", A, "Le lien central de l'ANC."),
 ("Nature du plan", "type_plan", "origine_creation", "nature_plan", P, "Schéma indicatif par défaut, ou récolement. Dans StaR-Eau, le code « croquis » s'en approche."),
 ("Précision XY et Z", "", "precision_xy, precision_z", "precision_xy, precision_z", P, "Obligatoire dans StaR-Eau. Vide pour un schéma indicatif, demandée seulement pour un récolement."),
 ("Réseau", "reseau", "type_reseau", "type_reseau", D, "eu : assaeu ; ep : assaep ; mixte : assaru."),
 ("Constat sur place", "etat", "", "constat", A, "Vu ou supposé."),
 ("État de service", "etat", "etat_service", "etat_service", P, "« Hors service » : abandon. Sinon : en_service, à confirmer."),
 ("Sens de l'eau", "sens", "noeudinitial, noeudterminal", "sens", P, "StaR-Eau le donne par les nœuds de début et de fin."),
 ("Commune", "idu", "insee_commune", "insee_commune", D, "Les 5 premiers caractères de la parcelle."),
 ("Parcelle", "idu", "", "idu", A, "Permet de remonter au propriétaire : à trancher (question Q5)."),
 ("Maître d'ouvrage", "", "maitre_ouvrage", "maitre_ouvrage", P, "Obligatoire dans StaR-Eau. Écrire « privé », jamais un nom."),
 ("Exploitant", "", "exploitant", "exploitant", P, "Obligatoire dans StaR-Eau. Écrire « privé »."),
 ("Matériau", "materiau", "materiau", "materiau", D, "Béton : beton ; polyéthylène : pe ; polyester : prv ; maçonné : mac ; inconnu : inc."),
 ("Volume", "volume_l", "volume", "volume_m3", D, "Litres dans Septik, m³ dans StaR-Eau : diviser par 1 000."),
 ("Année de pose", "annee_pose", "an_pose_sup, an_pose_inf", "annee_pose", D, "StaR-Eau accepte une période : la même année dans les deux champs."),
 ("Diamètre de conduite", "", "diametre_equivalent", "diametre_mm", P, "Obligatoire dans StaR-Eau, absent de Septik : facultatif ici."),
 ("Écoulement", "", "mode_circulation", "mode_circulation", P, "Gravitaire ou refoulement. Obligatoire dans StaR-Eau, absent de Septik."),
 ("Fil d'eau", "", "altitude_fil_eau_amont, altitude_fil_eau_aval", "fil_eau_amont, fil_eau_aval", P, "Pour un récolement seulement."),
 ("Surface, longueur, largeur", "surface_m2, longueur_m, largeur_m", "", "surface_m2, longueur_m, largeur_m", A, "Dimensions du traitement."),
 ("Capacité (EH)", "capacite_eh", "capacite_nominale", "capacite_eh", P, "Même unité, mais sur la station d'épuration dans StaR-Eau."),
 ("Fabricant, modèle, agrément", "fabricant, modele, num_agrement", "", "fabricant, modele, num_agrement", A, ""),
 ("Milieu de rejet", "milieu", "destination", "milieu", P, "Septik est plus détaillé (cinq milieux) que StaR-Eau (deux)."),
 ("Fonction de la ventilation", "fonction", "", "type", A, "Portée par le type : primaire, secondaire, épandage ou autre."),
 ("Eau bue ou non", "eau_consommation", "", "eau_consommation", A, "Pour un puits ou une source."),
 ("Remarque", "remarque", "commentaire", "commentaire", D, "Texte libre : à relire avant diffusion, il peut contenir un nom."),
]

# ---------------------------------------------------------------- StaR-Elec
# famille -> {type Septik: (classe StaR-Elec, [attribut=valeur], statut, remarque)} ; les types Flash-ANC viennent des listes ci-dessus
_CH, _CO, _NO, _RE = "Cheminement", "Conteneur", "NoeudReseau", "Regard"
_c = lambda note="": (_CO, [], P, note)
_n = lambda note="": (_NO, [], P, note)
_r = lambda f, note="": (_RE, ["Fonction=" + f], D, note)
ELEC = {
 "conduites": {
  "canalisation_eu": (_CH, [], P, "On reprend tracé, matériau et profondeur. Le mot « eaux usées » vient de StaR-Eau."),
  "canalisation_ep": (_CH, [], P, "Même principe, pour le pluvial."),
  "canalisation": (_CH, [], P, "Même principe, réseau non précisé."),
  "tranchee_drainante": (_CH, [], P, ""), "drain_ep": (_CH, [], P, ""), "epandage_ep": (_CH, [], P, ""),
  "tranchee_filtrante_traitement": ("", [], A, "Type gardé comme dans Septik (décidé le 26/12/2026)."),
  "tranchee_filtrante": ("", [], A, "Usage à préciser avec toi."),
  "ventilation": (_CH, [], P, "La structure accepte une conduite d'air, avec un type ANC."),
  "gaine_electrique": ("Fourreau", ["DiametreDuFourreau"], D, "Le câble qu'elle contient peut être décrit à part (CableElectrique)."),
  "gaine_alimentation": ("Fourreau", ["DiametreDuFourreau"], D, "Si c'est bien une alimentation électrique : à confirmer."),
 },
 "regards": {
  "regard": (_RE, [], D, "Défini comme un point de jonction et un accès pour l'entretien."),
  "regard_controle": _r("contrôle", "La fonction est un texte libre : tous nos types y entrent."),
  "regard_repartition": _r("répartition"), "regard_bouclage": _r("bouclage"), "regard_collecte": _r("collecte"), "regard_prelevement": _r("prélèvement"),
  "te_de_visite": _n(), "descente_toiture_regard": _n(), "siphon": _n(), "siphon_de_sol": _n(), "grille_ep": _n("Point d'entrée de l'eau."),
  "caniveau": (_CH, [], P, "Ligne dans StaR-Elec, point dans Septik."), "collecteur_pluvial": (_CH, [], P, "Ligne dans StaR-Elec, point dans Septik."),
  "vanne": _n(), "pompe_relevage": _n("Fabricant et modèle dans l'objet « Materiel »."), "chasse_a_auger": _c(),
 },
 "evacuation": {
  "rejet": _n("Extrémité du réseau."), "puits_infiltration": _c(), "puits_perdu": _c(), "puits_perdu_ep": _c(), "tranchees_infiltration": _c("Emprise possible en contour."),
  "lit_infiltration": _c("Emprise possible en contour."), "zone_infiltration": _c("Emprise possible en contour."), "infiltration_graviers": _c("Emprise possible en contour."),
  "evacuation_attente": ("", [], A, "Plutôt un état qu'un ouvrage."),
 },
 "ventilation": {t: _n("Extrémité d'une conduite d'air.") for t, *_ in VENTIL},
 "pretraitement": {**{t: _c() for t, *_ in PRETRAIT}, "fte": _c("Une cuve avec un matériau et un point au centre."), "filtre_pra": _c("Terme à préciser avec toi.")},
 "traitement": {**{t: _c() for t, *_ in TRAITEMENT}, "tranchees_d_epandage": _c("Toutes tailles, dont 5 x 12 m et 6 x 11 m : dimensions dans les champs. Emprise possible en contour."), "lit_epandage": _c("Emprise possible en contour."),
  "fsvd": _c("Emprise possible en contour."), "tertre_draine": _c("Emprise possible en contour.")},
 "agree": {t: ("Conteneur + Materiel", ["Fabricant", "Modele"], P, n) for t, n in (("micro_station", "Fabricant et modèle sont déjà prévus."), ("filtre_compact", ""), ("filtre_coco", ""), ("filtre_plante", "Emprise possible en contour."))},
 "autour": {t: ("", [], A, "Emprise possible en contour." if t == "habitation" else "") for t, *_ in AUTOUR},
}
INTROS_ELEC = {
 "conduites": "La structure convient : un tracé avec un matériau et une profondeur. Les gaines électriques y sont telles quelles.",
 "regards": "Le regard de StaR-Elec convient mieux que celui de StaR-Eau : sa fonction est libre.",
 "evacuation": "Un point au centre, un contour si on le connaît.", "ventilation": "",
 "pretraitement": "Même structure pour toutes les cuves ; les types viennent de l'ANC.",
 "traitement": "Même structure pour tous ; les types viennent de l'ANC.",
 "agree": "L'enveloppe d'un côté, le matériel de l'autre : le découpage de StaR-Elec va bien aux dispositifs agréés.",
 "autour": "Rien à reprendre : StaR-Elec ne décrit que les réseaux.",
}
# (idée, dans StaR-Elec, ce que Flash-ANC en ferait, statut, remarque)
PRINCIPES = [
 ("Un socle commun, adapté par chacun", "", "Les règles communes d'un côté, la liste des types ANC de l'autre", D, "StaR-Elec prévoit des « spécialisations » pour ses exploitants. Flash-ANC s'en inspirerait, sans en être une officielle."),
 ("Une filière regroupe ses ouvrages", "ReseauUtilite", "anc_filiere", P, "Nom et responsable y sont ; il manque la parcelle et la position."),
 ("Un ouvrage est un point, avec un contour si besoin", "Conteneur, GeometrieSupplementaire", "Point obligatoire, contour facultatif", D, "Répond à ta demande de rester schématique, et à la question Q4."),
 ("La précision est facultative", "PrecisionXY, PrecisionZ", "nature_plan, puis classe facultative", D, "Un schéma indicatif y est admis sans classe. Dans StaR-Eau, la classe est obligatoire."),
 ("Une conduite relie deux ouvrages", "NoeudReseau", "id_debut, id_fin", D, "Donne le sens de l'eau et le parcours de la filière. Dans Septik, à déduire du dessin."),
 ("L'ouvrage et le matériel sont séparés", "Materiel", "anc_dispositif_agree", P, "Le numéro d'agrément et la capacité en EH sont à ajouter."),
 ("Des documents peuvent être liés", "Document", "anc_document", D, "Étude de sol, plan de masse. Facultatif, et jamais avec un nom."),
 ("Un point peut être levé", "PointLeveOuvrageReseau", "Seulement pour un récolement", D, "Pas utilisé chez nous."),
 ("Le format du fichier", "", "GeoPackage", A, "StaR-Elec impose le GML : avec un GeoPackage, on suit son modèle sans pouvoir se dire conforme."),
 ("Les mots de l'eau", "", "Repris de StaR-Eau", A, "Eaux usées, eaux pluviales, écoulement, rejet : rien dans StaR-Elec."),
]
CHAMPS_ELEC = {
 "Identifiant": ("GUID, Code", D, "GUID pour les échanges, Code pour le numéro interne."),
 "Rattachement à la filière": ("ReseauUtilite", P, "Chaque ouvrage est lié à son réseau."),
 "Nature du plan": ("", A, "La précision facultative le permet ; la mention reste à ajouter."),
 "Précision XY et Z": ("PrecisionXY, PrecisionZ", D, "Facultatives : vides pour un schéma indicatif."),
 "Réseau": ("Theme", P, "Liste limitée aux réseaux électriques : à remplacer par EU et EP."),
 "Constat sur place": ("", A, "Vu ou supposé."),
 "État de service": ("Statut", D, "Hors service : Decommissioned. En service : Functional."),
 "Sens de l'eau": ("", A, "À déduire des ouvrages de début et de fin."),
 "Commune": ("", A, ""), "Parcelle": ("", A, "Question Q5."),
 "Maître d'ouvrage": ("UtilityHierarchy", P, "La valeur « Private » existe pour un câble : bonne façon de dire « privé » sans nom."),
 "Exploitant": ("Responsable", P, "Écrire « privé », jamais un nom."),
 "Matériau": ("Materiau", D, "Béton : Concrete ; polyéthylène : PE ; polyester : FRP ; maçonné : Masonry. Pas de valeur « inconnu »."),
 "Volume": ("", A, ""), "Année de pose": ("DateConstruction", P, "Une date dans StaR-Elec, une année dans Septik."),
 "Diamètre de conduite": ("DiametreDuFourreau", P, "Pour les fourreaux, en mm."),
 "Écoulement": ("", A, ""), "Fil d'eau": ("ProfondeurMinNonReg, ProfondeurMinReg", P, "StaR-Elec donne des profondeurs, pas des altitudes de fil d'eau."),
 "Surface, longueur, largeur": ("Surface2D", P, "Le contour donne la surface ; les dimensions restent des champs ANC."),
 "Capacité (EH)": ("", A, ""), "Fabricant, modèle, agrément": ("Fabricant, Modele, NumeroSerieLot", P, "Le numéro d'agrément est à ajouter."),
 "Milieu de rejet": ("", A, ""), "Fonction de la ventilation": ("", A, ""),
 "Eau bue ou non": ("", A, ""),
 "Remarque": ("Commentaire", D, "Texte libre : à relire avant diffusion, il peut contenir un nom."),
}

def controle_elec(chemin):
    t = pathlib.Path(chemin).read_text("utf-8"); noms = set(re.findall(r"Nom ?: ?\n?([A-Za-z0-9.]+)", t)); n, err = 0, []
    cites = [c for g in ELEC.values() for o, v, *_ in g.values() for c in o.split(" + ") + [x.split("=")[0] for x in v] if c]
    cites += [c for l in PRINCIPES for c in l[1].split(", ") if c] + [c for l in CHAMPS_ELEC.values() for c in l[0].split(", ") if c]
    for c in cites:
        n += 1
        if c not in noms: err.append(c)
    for c in "Decommissioned Functional Private Concrete PE FRP Masonry".split():
        n += 1
        if not re.search(r"^%s\s*$" % c, t, re.M): err.append(c)
    for cle, _n2, _t, lignes, _i in GROUPES: assert {l[0] for l in lignes} == set(ELEC[cle]), cle
    assert {l[0] for l in CHAMPS} == set(CHAMPS_ELEC)
    print("noms StaR-Elec vérifiés :", n, "; introuvables :", sorted(set(err)) or "aucun")

def nom(t, conduite):
    if conduite: return next(c["libelle"] for c in CAT["conduites"] if c["cle"] == t)
    return CAT["symboles"][t]["nom"]

def image(t, conduite):
    if conduite:
        traits = next(c["traits"] for c in CAT["conduites"] if c["cle"] == t)
        s = "".join('<line x1="1" y1="8" x2="33" y2="8" stroke="%s" stroke-width="%.1f"%s/>' % (x["couleur"], x["largeur_mm"] * 2.4,
            ' stroke-dasharray="%s"' % " ".join("%.1f" % (v * 2.4) for v in x["tirets_mm"]) if x["tirets_mm"] else "") for x in traits)
        return '<svg class="sym" viewBox="0 0 34 16" aria-hidden="true">%s</svg>' % s
    b = base64.b64encode((WEB / CAT["symboles"][t]["svg"]).read_bytes()).decode()
    return '<img class="sym" alt="" src="data:image/svg+xml;base64,%s">' % b

def controle(depot):
    md = [p.read_text("utf-8") for p in pathlib.Path(depot).glob("Documentation/*/Star-Eau_v2024/03.9*/*.md")]
    t = "\n".join(md); assert len(md) > 4, "fichiers StaR-Eau introuvables"
    sql = "\n".join(p.read_text("utf-8") for p in pathlib.Path(depot).glob("Fichiers techniques/base postgis/0*.sql"))
    listes = {m[1]: m[2] for m in re.finditer(r"Nom ?: ?(\w+)\n(.*?)(?=\n## |\Z)", t, re.S)}
    lst = {"type_reseau": "com_type_reseau", "destination": "ass_destination"}
    n, err = 0, []
    for _c, _n, _t, lignes, _i in GROUPES:
        for ty, obj, vals, *_ in lignes:
            if obj:
                n += 1
                if not re.search(r"^\| Nom \| %s \|" % obj, t, re.M): err.append(obj)
            for v in vals:
                champ, code = v.split("="); n += 1
                if not re.search(r"^\| %s \|" % code, listes.get(lst.get(champ, "ass_" + champ), ""), re.M): err.append(v)
    for l in CHAMPS:
        for c in filter(None, l[2].split(", ")):
            n += 1
            if not re.search(r"^\| %s \|" % c, t, re.M) and not re.search(r"^\s*%s text" % c, sql, re.M): err.append(c)
    for li, codes in (("com_materiau", "beton pe prv mac inc"), ("com_type_reseau", "assaeu assaep assaru"), ("com_etat_service", "abandon en_service"), ("com_origine", "croquis")):
        for c in codes.split():
            n += 1
            if not re.search(r"^\| %s \|" % c, listes.get(li, ""), re.M): err.append(li + ":" + c)
    print("codes StaR-Eau vérifiés :", n, "; introuvables :", err or "aucun")

def exhaustif():
    vus = {t for _c, _n, _t, l, _i in GROUPES[1:] for t, *_ in l}
    tous = {t for f in CAT["familles"] for t in f["types"]}
    for g in GROUPES: assert len({l[3] for l in g[3]}) == len(g[3]), "un code Flash-ANC par type : " + g[0]
    c = {t for t, *_ in CONDUITES}; tc = {x["cle"] for x in CAT["conduites"]}
    assert not vus & set(REDITES) and set(REDITES.values()) <= vus, "redites"
    vus |= set(REDITES)
    assert vus == tous and c == tc, (tous ^ vus, c ^ tc)

e = html.escape
def code(s): return "".join('<code>%s</code>' % e(x) for x in s.split(", ") if x) if s else ""
def pastille(s, lib=STATUTS): return '<span class="st st-%s">%s</span>' % (s, lib[s])

def page(elec):
    lib = dict(STATUTS, partiel="Par analogie") if elec else STATUTS
    n = {s: 0 for s in STATUTS}; corps = []; std = "StaR-Elec" if elec else "StaR-Eau"
    for cle, titre, table, lignes, intro in GROUPES:
        if elec: lignes = [(l[0], *ELEC[cle][l[0]][:2], l[3], *ELEC[cle][l[0]][2:]) for l in lignes]; intro = INTROS_ELEC[cle]
        corps.append('<tbody data-g="%s"><tr class="gr"><th colspan="5" scope="rowgroup"><span class="gt">%s</span> <code>%s</code>%s</th></tr>' % (
            cle, e(titre), table, ' <span class="gi">%s</span>' % e(intro) if intro else ""))
        for ty, obj, vals, anc, st, note in lignes:
            n[st] += 1; c = cle == "conduites"
            star = ('<code>%s</code>' % obj + "".join('<span class="val">%s</span>' % e(v.replace("=", " = ")) for v in vals)) if obj else '<span class="nul">%s</span>' % ("StaR-Elec" if st == X else "aucun équivalent")
            corps.append('<tr data-s="%s"><td class="c1"><span class="ob">%s<span>%s</span></span></td><td>%s</td><td><code class="anc">%s</code></td><td>%s</td><td class="note">%s</td></tr>' % (
                st, image(ty, c), e(nom(ty, c)), star, e(anc), pastille(st, lib), e(note)))
        corps.append("</tbody>")
    lch = [(i, a, CHAMPS_ELEC[i][0], c, *CHAMPS_ELEC[i][1:]) for i, a, b, c, st, r in CHAMPS] if elec else CHAMPS
    champs = "".join('<tr data-s="%s"><td class="c1">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="note">%s</td></tr>' % (
        st, e(i), code(a) or '<span class="nul">absent</span>', code(b) or '<span class="nul">aucun équivalent</span>', code(c).replace("<code>", '<code class="anc">'), pastille(st, lib), e(r)) for i, a, b, c, st, r in lch)
    tot = sum(n.values()); act = [s for s in STATUTS if n[s]]
    btn = '<button type="button" data-f="" aria-pressed="true">Tout <b>%d</b></button>' % tot + "".join(
        '<button type="button" data-f="%s" aria-pressed="false"><i class="pt st-%s"></i>%s <b>%d</b></button>' % (s, s, lib[s], n[s]) for s in act)
    opts = '<option value="">Toutes les familles</option>' + "".join('<option value="%s">%s</option>' % (g[0], e(g[1])) for g in GROUPES)
    leg = {D: "L'objet et la valeur existent dans StaR-Eau.", P: "L'objet existe, mais il manque la valeur, ou le sens est seulement voisin.",
           A: "Rien dans StaR-Eau : Flash-ANC le définit.", X: "Ni eau ni assainissement : voir StaR-Elec."}
    if elec: leg = {D: "La classe de StaR-Elec convient telle quelle.", P: "La structure convient (un point, un tracé, un matériau…), mais le sens est électrique : les mots sont à remplacer.", A: "Rien à reprendre : Flash-ANC le définit."}
    legende = "".join('<dt>%s</dt><dd>%s</dd>' % (pastille(s, lib), e(leg[s])) for s in act)
    if elec:
        chapo = "StaR-Elec apporte une bonne structure, pas les mots de l'assainissement. Sur %d types de Septik, %d y trouvent leur place tels quels, %d par analogie et %d n'ont rien à y reprendre. Proposition de travail du 25/12/2026, rien n'est arrêté." % (tot, n[D], n[P], n[A])
        pr = "".join('<tr><td class="c1">%s</td><td>%s</td><td>%s</td><td>%s</td><td class="note">%s</td></tr>' % (e(i), code(o) or '<span class="nul">%s</span>' % ("spécialisations" if st == D else "GML seulement" if "format" in i else "aucun équivalent"), e(a), pastille(st, lib), e(r)) for i, o, a, st, r in PRINCIPES)
        avant = """<h2>Ce que je propose</h2><p class="intro">Prendre le squelette de StaR-Elec (filière, ouvrages en points, contour et précision facultatifs, matériel à part) et les mots de StaR-Eau pour les conduites et les réseaux. Les types de prétraitement et de traitement restent propres à l'ANC. StaR-Elec est bâti sur StaR-DT, qui a déjà une canalisation d'assainissement (eaux usées, pluviales, unitaire) : cela aide à relier les deux.</p>
<h2 id="principes">Les idées à reprendre</h2><p class="intro">C'est là que StaR-Elec est le plus utile, plus que dans la liste des ouvrages.</p><div class="cadre"><table><thead><tr><th scope="col" style="width:22%">Idée</th><th scope="col" style="width:20%">Dans StaR-Elec</th><th scope="col" style="width:22%">Dans Flash-ANC</th><th scope="col">Lien</th><th scope="col" style="width:27%">Remarque</th></tr></thead><tbody>""" + pr + "</tbody></table></div>"
        source = "Source des classes et attributs : Géostandard StaR-Elec v1.02 du 24/11/2022, CNIG."
    else:
        chapo = "Sur %d types d'ouvrages et de conduites de Septik, %d ont un équivalent direct dans StaR-Eau, %d s'en approchent, %d sont propres à l'ANC et %d relèvent d'un autre standard. Proposition de travail du 25/12/2026, rien n'est arrêté." % (tot, n[D], n[P], n[A], n[X])
        avant = ""; source = "Source des objets et codes : Géostandard StaR-Eau v2024, Astee et CNIG, dépôt du 23/06/2026, Licence Ouverte Etalab 2.0."
    nav = "".join('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if x == elec else "", l) for f, l, x in (("correspondances.html", "StaR-Eau", False), ("correspondances_star_elec.html", "StaR-Elec", True)))
    t = MODELE
    for k, v in {"@@CORPS@@": "".join(corps), "@@CHAMPS@@": champs, "@@BTN@@": btn, "@@OPTS@@": opts, "@@LEG@@": legende, "@@CHAPO@@": e(chapo), "@@AVANT@@": avant, "@@SRC@@": source, "@@NAV@@": nav, "@@STD@@": std}.items(): t = t.replace(k, v)
    f = "correspondances_star_elec.html" if elec else "correspondances.html"
    (ICI / f).write_text(t, "utf-8"); print(f, ":", tot, n, "; champs :", len(CHAMPS))

MODELE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@STD@@ et Flash-ANC : correspondances</title>
<style>
:root{--fond:#f4f6f5;--carte:#fff;--encre:#1b2a2f;--doux:#56676c;--trait:#d8dfdd;--tete:#17424d;--code:#eef2f1;
--d:#1d6b3a;--df:#e1f2e6;--p:#8a5200;--pf:#fdeed3;--a:#1f4f94;--af:#e2ecfa;--x:#4d5559;--xf:#e8ebec}
*{box-sizing:border-box}body{margin:0;background:var(--fond);color:var(--encre);font:15px/1.45 "Segoe UI",system-ui,sans-serif}
main,header .in{max-width:1320px;margin:0 auto;padding:0 20px}
header{background:var(--tete);color:#fff;padding:20px 0 18px}h1{margin:0 0 6px;font-size:25px;font-weight:600;text-wrap:balance}
header p{margin:0;max-width:85ch;color:#dbe7e9}
h2{font-size:19px;margin:30px 0 4px;scroll-margin-top:64px}.intro{margin:0 0 12px;color:var(--doux);max-width:90ch}
.barre{position:sticky;top:0;z-index:5;background:var(--fond);border-bottom:1px solid var(--trait);padding:9px 0}
.barre .in{max-width:1320px;margin:0 auto;padding:0 20px;display:flex;gap:7px;flex-wrap:wrap;align-items:center}
button,select,input{font:inherit;color:inherit;background:var(--carte);border:1px solid #b6c2c0;border-radius:6px;padding:5px 11px;min-height:34px}
button{cursor:pointer}button:hover{border-color:var(--tete)}button[aria-pressed=true]{background:var(--tete);border-color:var(--tete);color:#fff}
button b{font-weight:600;margin-left:3px}input{flex:1 1 170px;min-width:140px;max-width:280px}
:focus-visible{outline:3px solid #e39a1b;outline-offset:1px}
.pt{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;border:1px solid #fff}
.pt.st-direct{background:var(--d)}.pt.st-partiel{background:#c98210}.pt.st-anc{background:var(--a)}.pt.st-autre{background:var(--x)}
.cadre{background:var(--carte);border:1px solid var(--trait);border-radius:8px;overflow-x:auto}
table{border-collapse:collapse;width:100%;min-width:980px}
th,td{padding:7px 12px;text-align:left;vertical-align:middle;border-top:1px solid var(--trait)}
thead th{border-top:0;color:var(--doux);font-weight:600;font-size:14px}
.gr th{background:#e7edeb;font-weight:400;padding:9px 12px}.gt{font-weight:600;font-size:16px;margin-right:6px}.gi{color:var(--doux);margin-left:8px}
.c1{font-weight:600}.ob{display:flex;align-items:center;gap:11px}.sym{width:34px;height:34px;flex:none;object-fit:contain}svg.sym{height:16px}
code{font:13px/1.4 Consolas,monospace;background:var(--code);border-radius:4px;padding:1px 6px;margin-right:4px;display:inline-block;overflow-wrap:anywhere}
code.anc{background:var(--af);color:#173c70}.val{display:block;font:13px/1.5 Consolas,monospace;color:var(--doux);padding-left:6px}
.nul{color:var(--doux);font-style:italic}.note{color:#3a4b50;font-size:14px;max-width:38ch}
.st{display:inline-block;white-space:nowrap;border-radius:12px;padding:2px 10px;font-size:13px;font-weight:600}
.st-direct.st{background:var(--df);color:var(--d)}.st-partiel.st{background:var(--pf);color:var(--p)}.st-anc.st{background:var(--af);color:var(--a)}.st-autre.st{background:var(--xf);color:var(--x)}
nav{display:flex;gap:6px;margin:0 0 14px}nav a{color:#fff;text-decoration:none;border:1px solid #7fa0a7;border-radius:6px;padding:5px 14px}nav a:hover{background:#245964}nav a[aria-current]{background:#fff;color:var(--tete);font-weight:600}
dl{display:grid;grid-template-columns:max-content 1fr;gap:7px 14px;margin:0 0 14px;align-items:baseline}dd{margin:0}dt{margin:0}
.vide{display:none;padding:18px;color:var(--doux)}.pied{color:var(--doux);font-size:14px;margin:26px 0 40px;max-width:95ch}
[hidden]{display:none!important}
@media print{.barre{display:none}.cadre{overflow:visible;border:0}table{min-width:0}tr{break-inside:avoid}}
</style></head><body>
<header><div class="in"><nav aria-label="Standard comparé">@@NAV@@</nav><h1>Correspondances entre @@STD@@ et Flash-ANC</h1>
<p>@@CHAPO@@</p></div></header>
<div class="barre"><div class="in" role="group" aria-label="Filtres">@@BTN@@<select id="fam" aria-label="Famille">@@OPTS@@</select><input id="q" type="search" placeholder="Chercher un mot" aria-label="Chercher un mot"></div></div>
<main>
@@AVANT@@
<h2 id="ouvrages">Ouvrages et conduites</h2><p class="intro">Chaque ligne est un type de Septik. La table Flash-ANC proposée est écrite à côté du nom de la famille.</p>
<dl>@@LEG@@</dl>
<div class="cadre"><table id="t1"><thead><tr><th scope="col" style="width:23%">Dans Septik</th><th scope="col" style="width:24%">Dans @@STD@@</th><th scope="col" style="width:19%">Type dans Flash-ANC</th><th scope="col">Lien</th><th scope="col" style="width:26%">Remarque</th></tr></thead>@@CORPS@@</table><p class="vide">Aucune ligne ne correspond à ces filtres.</p></div>
<h2 id="champs">Champs</h2><p class="intro">Les informations portées par les ouvrages. « Absent » : Septik ne l'enregistre pas aujourd'hui.</p>
<div class="cadre"><table id="t2"><thead><tr><th scope="col" style="width:16%">Information</th><th scope="col">Septik</th><th scope="col">@@STD@@</th><th scope="col">Flash-ANC</th><th scope="col">Lien</th><th scope="col" style="width:27%">Remarque</th></tr></thead><tbody>@@CHAMPS@@</tbody></table><p class="vide">Aucune ligne ne correspond à ces filtres.</p></div>
<p class="pied">Hors du modèle : étiquettes, textes et cotes de Septik, contrôles, rapports, photos, vidanges, facturation et personnes.<br>
@@SRC@@ Flash-ANC est un nom de travail, pas un standard du CNIG.</p>
</main><script>
(function(){var f="",g=document.getElementById("fam"),q=document.getElementById("q"),b=[].slice.call(document.querySelectorAll("[data-f]"));
function n(s){return s.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase()}
function maj(){var m=n(q.value.trim());["t1","t2"].forEach(function(id){var t=document.getElementById(id),tot=0;
[].forEach.call(t.tBodies,function(c){var k=0,okg=!g.value||id==="t2"||c.dataset.g===g.value;
[].forEach.call(c.rows,function(r){if(r.className==="gr")return;var ok=okg&&(!f||r.dataset.s===f)&&(!m||n(r.textContent).indexOf(m)>=0);r.hidden=!ok;if(ok)k++});
c.hidden=!k;tot+=k});t.parentNode.querySelector(".vide").style.display=tot?"none":"block"})}
b.forEach(function(x){x.onclick=function(){f=x.dataset.f;b.forEach(function(y){y.setAttribute("aria-pressed",y===x)});maj()}});g.onchange=maj;q.oninput=maj})();
</script></body></html>
"""
exhaustif()
if __name__ == "__main__":
    if len(sys.argv) > 1: controle(sys.argv[1])
    if len(sys.argv) > 2: controle_elec(sys.argv[2])
    page(False); page(True)
