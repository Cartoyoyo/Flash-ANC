# -*- coding: utf-8 -*-
"""Table des correspondances Septik / StaR-Eau / StaR-Elec / Flash-ANC, lue par fabrique_modele.py.

Usage : C:\\Python312\\python.exe -X utf8 fabrique_correspondances.py [dossier du dépôt StaR-Eau] [texte du PDF StaR-Elec v1.02]
Avec ces sources, chaque objet, champ et code cité est vérifié dans les textes officiels. Lecture seule sur Septik.
"""
import json, pathlib, re, sys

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

exhaustif()
if __name__ == "__main__":
    if len(sys.argv) > 1: controle(sys.argv[1])
    if len(sys.argv) > 2: controle_elec(sys.argv[2])
