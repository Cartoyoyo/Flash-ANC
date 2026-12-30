# Flash-ANC : champs, listes de valeurs et correspondance

Version 1.0. [Retour au README](README.md)

- [Tous les champs, table par table](#tous-les-champs-table-par-table)
- [Toutes les listes de valeurs](#toutes-les-listes-de-valeurs)
- [Les métiers](#les-métiers)
- [Des champs aux éléments](#des-champs-aux-éléments)

## Tous les champs, table par table

Cliquez sur une table pour l'ouvrir. La colonne `fid`, présente partout, est un numéro interne de QGIS.

<!-- AUTO:CHAMPS -->
<details>
<summary><b><code>anc_filiere</code></b> · point · 10 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `numero` | texte |  |  | Numéro interne du service |
| `nature_plan` | texte | oui | `nature_plan` | Schéma indicatif ou récolement |
| `dessine_par` | texte |  | `dessine_par` | Qui a dessiné le schéma : le métier, jamais un nom de personne |
| `organisme` | texte | oui |  | Organisme ou entreprise qui a dessiné, jamais un nom de technicien |
| `date_dessin` | texte | oui |  | Date du dessin sur place ou à l'étude, écrite AAAA-MM-JJ |
| `insee_commune` | texte | oui |  | Code INSEE de la commune, sur 5 caractères |
| `idu` | texte |  |  | Parcelle, facultative (identifiant cadastral de 14 caractères) |
| `capacite_eh` | entier |  |  | Capacité de la filière, en équivalents-habitants |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_canalisation</code></b> · ligne · 19 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Conduites » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `type_reseau` | texte |  | `type_reseau` | Eaux usées, pluviales ou mixte |
| `sens` | texte |  | `sens` | Sens de l'eau |
| `id_debut` | texte |  |  | Ouvrage de départ |
| `id_fin` | texte |  |  | Ouvrage d'arrivée |
| `materiau` | texte |  | `materiau_conduite` | Matériau |
| `diametre_mm` | entier |  |  | Diamètre, en mm |
| `mode_circulation` | texte |  | `mode_circulation` | Gravitaire ou refoulement |
| `fil_eau_amont` | décimal |  |  | Altitude, pour un récolement |
| `fil_eau_aval` | décimal |  |  | Altitude, pour un récolement |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | ligne | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_regard</code></b> · point · 14 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Regards et relevage » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `type_reseau` | texte |  | `type_reseau` | Eaux usées, pluviales ou mixte |
| `volume_m3` | décimal |  |  | Volume, pour le relevage |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_evacuation</code></b> · point · 15 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Évacuation » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `milieu` | texte |  | `milieu` | Milieu qui reçoit l'eau |
| `surface_m2` | décimal |  |  | Surface |
| `nb_tranchees` | entier |  |  | Nombre de tranchées |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_ventilation</code></b> · point · 12 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Ventilation » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_pretraitement</code></b> · point · 15 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Prétraitement » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `volume_m3` | décimal |  |  | Volume, en m³ |
| `materiau` | texte |  | `materiau` | Matériau |
| `annee_pose` | entier |  |  | Année de pose |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_traitement</code></b> · point · 19 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Traitement » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `surface_m2` | décimal |  |  | Surface |
| `longueur_m` | décimal |  |  | Longueur |
| `largeur_m` | décimal |  |  | Largeur |
| `nb_tranchees` | entier |  |  | Nombre de tranchées |
| `tranchee_long_m` | décimal |  |  | Longueur d'une tranchée |
| `tranchee_larg_m` | décimal |  |  | Largeur d'une tranchée |
| `annee_pose` | entier |  |  | Année de pose |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_dispositif_agree</code></b> · point · 17 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Dispositifs agréés » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `fabricant` | texte |  |  | Fabricant |
| `modele` | texte |  |  | Modèle |
| `num_agrement` | texte |  |  | Numéro d'agrément |
| `capacite_eh` | entier |  |  | Capacité, en équivalents-habitants |
| `annee_pose` | entier |  |  | Année de pose |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_environnement</code></b> · point · 13 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_filiere` | texte | oui |  | Filière de rattachement |
| `type` | texte | oui | les types de la famille « Autour de l'installation » | Code du type (liste de la table) |
| `constat` | texte |  | `constat` | Vu ou supposé |
| `etat_service` | texte |  | `etat_service` | Projeté, en service ou hors service |
| `organisme` | texte |  |  | Organisme qui a dessiné ou modifié cet objet en dernier, jamais un nom de technicien. Vide : celui de la filière |
| `date_dessin` | texte |  |  | Date de ce dernier dessin, écrite AAAA-MM-JJ. Vide : celle de la filière |
| `eau_consommation` | texte |  | `eau_consommation` | Pour un puits ou une source : l'eau est-elle bue ? |
| `rotation` | décimal |  |  | Rotation de l'icône, en degrés, sens horaire |
| `taille_m` | décimal |  |  | Côté de l'icône, en mètres ; vide = taille du catalogue |
| `precision_xy` | texte |  | `precision` | Classe de précision, pour un récolement seulement |
| `precision_z` | texte |  | `precision` | Classe de précision en altitude, pour un récolement seulement |
| `commentaire` | texte |  |  | Texte libre, sans nom ni adresse |
| `geom` | point | oui |  | Position, en Lambert 93 |

</details>

<details>
<summary><b><code>anc_contour</code></b> · surface · 3 champs</summary>

| Champ | Type | Obligatoire | Liste de valeurs | Contenu |
|---|---|:---:|---|---|
| `id` | texte | oui |  | Identifiant unique (GUID) |
| `id_ouvrage` | texte | oui |  | Ouvrage dont c'est le contour |
| `commentaire` | texte |  |  | Texte libre |
| `geom` | surface | oui |  | Position, en Lambert 93 |

</details>
<!-- FIN:CHAMPS -->

## Toutes les listes de valeurs

Les listes des types sont dans [Les codes et les icônes](README.md#les-codes-et-les-icônes).

<!-- AUTO:VALEURS -->
| Liste | Valeurs |
|---|---|
| `nature_plan` | `schema_indicatif` (Schéma indicatif), `recolement` (Plan de récolement) |
| `dessine_par` | `spanc` (SPANC), `delegataire` (Délégataire de service public), `bureau_etudes` (Bureau d'études), `maitre_oeuvre` (Architecte ou maître d'œuvre), `constructeur` (Constructeur), `installateur` (Installateur), `fabricant` (Fabricant), `entretien` (Entretien ou vidange), `geometre` (Géomètre), `collectivite` (Collectivité), `particulier` (Particulier), `prestataire` (Prestataire), `autre` (Autre) |
| `constat` | `vu` (Vu sur place), `suppose` (Supposé) |
| `etat_service` | `projete` (Projeté), `en_service` (En service), `abandon` (Hors service) |
| `type_reseau` | `assaeu` (Eaux usées), `assaep` (Eaux pluviales), `assaru` (Mixte) |
| `materiau` | `beton` (Béton), `pe` (Polyéthylène), `prv` (Polyester (PRV)), `mac` (Maçonné), `inc` (Inconnu) |
| `materiau_conduite` | `pvc` (PVC), `pvc_annele` (PVC annelé), `pe` (Polyéthylène (PE)), `pp` (Polypropylène (PP)), `fonte` (Fonte), `acier` (Acier), `gres` (Grès), `terre_cuite` (Terre cuite), `beton` (Béton), `fibrociment` (Fibrociment), `inc` (Inconnu) |
| `mode_circulation` | `gravitaire` (Gravitaire), `refoulement` (Refoulement) |
| `sens` | `trace` (Dans le sens du tracé), `inconnu` (Inconnu) |
| `milieu` | `fosse` (Fossé), `cours_eau` (Cours d'eau), `reseau_pluvial` (Réseau pluvial), `sol` (Sol (infiltration)), `autre` (Autre) |
| `eau_consommation` | `oui` (Oui), `non` (Non) |
| `precision` | `A` (Classe A), `B` (Classe B), `C` (Classe C) |
<!-- FIN:VALEURS -->

## Les métiers

`dessine_par` dit le métier de celui qui a dessiné la filière. Le nom du service ou de l'entreprise s'écrit dans `organisme`.

| Code | Métier | Qui c'est |
|---|---|---|
| `spanc` | SPANC | Le service public, quand la collectivité le gère elle-même |
| `delegataire` | Délégataire de service public | L'entreprise qui gère le service à la place de la collectivité, avec un contrat de délégation |
| `bureau_etudes` | Bureau d'études | Il conçoit la filière |
| `maitre_oeuvre` | Architecte ou maître d'œuvre | Il dessine le projet de la maison |
| `constructeur` | Constructeur | Il construit la maison, filière comprise |
| `installateur` | Installateur | Le terrassier ou l'entreprise qui pose la filière |
| `fabricant` | Fabricant | Il fabrique la cuve ou le dispositif agréé |
| `entretien` | Entretien ou vidange | Le vidangeur, l'entreprise de maintenance |
| `geometre` | Géomètre | Il relève le plan après les travaux |
| `collectivite` | Collectivité | La commune ou son service SIG, hors SPANC |
| `particulier` | Particulier | Le propriétaire dessine lui-même. Écrire « Particulier » dans `organisme`, jamais son nom |
| `prestataire` | Prestataire | Une autre entreprise, par exemple celle qui contrôle pour le SPANC |
| `autre` | Autre | Aucun métier de cette liste |

## Des champs aux éléments

Les lignes suivent l'ordre du GML. La dernière colonne donne le nom de l'attribut le plus proche dans StaR-Elec. Un tiret veut dire qu'il n'y en a pas.

<!-- AUTO:CORRESPONDANCE -->
<details>
<summary><b><code>anc_filiere</code> → <code>Filiere</code></b> · inspiré de ReseauUtilite</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `numero` | `Numero` | texte |  | `Nom` |
| `nature_plan` | `NaturePlan` | code de la liste `nature_plan` | oui | — |
| `dessine_par` | `DessinePar` | code de la liste `dessine_par` |  | — |
| `organisme` | `Organisme` | texte | oui | — |
| `date_dessin` | `DateDessin` | date | oui | — |
| `insee_commune` | `CodeInsee` | texte | oui | — |
| `capacite_eh` | `CapaciteEH` | nombre entier |  | — |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | — |
| `idu` | — | **non transmis** |  | — |

</details>

<details>
<summary><b><code>anc_canalisation</code> → <code>Canalisation</code></b> · inspiré de Cheminement</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `id_debut` | `ouvragedebut` | lien `xlink:href` |  | `CableElectrique_NoeudReseau` |
| `id_fin` | `ouvragefin` | lien `xlink:href` |  | `CableElectrique_NoeudReseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | — |
| `type_reseau` | `TypeReseau` | code de la liste `type_reseau` |  | — |
| `sens` | `Sens` | code de la liste `sens` |  | — |
| `materiau` | `Materiau` | code de la liste `materiau_conduite` |  | `Materiau` |
| `diametre_mm` | `Diametre` | nombre entier, `uom="mm"` |  | `DiametreDuFourreau` |
| `mode_circulation` | `ModeCirculation` | code de la liste `mode_circulation` |  | — |
| `fil_eau_amont` | `FilEauAmont` | nombre, `uom="m"` |  | — |
| `fil_eau_aval` | `FilEauAval` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:LineString` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_regard</code> → <code>Regard</code></b> · inspiré de Regard</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | `Fonction` |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `type_reseau` | `TypeReseau` | code de la liste `type_reseau` |  | — |
| `volume_m3` | `Volume` | nombre, `uom="m3"` |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | `Commentaire` |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_evacuation</code> → <code>Evacuation</code></b> · inspiré de Conteneur ou NoeudReseau</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `surface_m2` | `Superficie` | nombre, `uom="m2"` |  | — |
| `nb_tranchees` | `NombreTranchees` | nombre entier |  | — |
| `milieu` | `Milieu` | code de la liste `milieu` |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_ventilation</code> → <code>Ventilation</code></b> · inspiré de NoeudReseau</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_pretraitement</code> → <code>Pretraitement</code></b> · inspiré de Conteneur</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `materiau` | `Materiau` | code de la liste `materiau` |  | — |
| `volume_m3` | `Volume` | nombre, `uom="m3"` |  | — |
| `annee_pose` | `AnneePose` | nombre entier |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_traitement</code> → <code>Traitement</code></b> · inspiré de Conteneur</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `annee_pose` | `AnneePose` | nombre entier |  | — |
| `surface_m2` | `Superficie` | nombre, `uom="m2"` |  | — |
| `longueur_m` | `Longueur` | nombre, `uom="m"` |  | — |
| `largeur_m` | `Largeur` | nombre, `uom="m"` |  | — |
| `nb_tranchees` | `NombreTranchees` | nombre entier |  | — |
| `tranchee_long_m` | `LongueurTranchee` | nombre, `uom="m"` |  | — |
| `tranchee_larg_m` | `LargeurTranchee` | nombre, `uom="m"` |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_dispositif_agree</code> → <code>DispositifAgree</code></b> · inspiré de Conteneur et Materiel</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `capacite_eh` | `CapaciteEH` | nombre entier |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `annee_pose` | `AnneePose` | nombre entier |  | — |
| `fabricant` | `Fabricant` | texte |  | `Materiel.Fabricant` |
| `modele` | `Modele` | texte |  | `Materiel.Modele` |
| `num_agrement` | `NumeroAgrement` | texte |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_environnement</code> → <code>Environnement</code></b> · propre à l'ANC</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_filiere` | `filiere` | lien `xlink:href` | oui | `reseau` |
| `organisme` | `Organisme` | texte |  | — |
| `date_dessin` | `DateDessin` | date |  | — |
| `type` | `Type` | code de type | oui | — |
| `constat` | `Constat` | code de la liste `constat` |  | — |
| `etat_service` | `Statut` | code de la liste `etat_service` |  | `Statut` |
| `eau_consommation` | `EauConsommation` | code de la liste `eau_consommation` |  | — |
| `rotation` | `Rotation` | nombre, `uom="deg"` |  | — |
| `taille_m` | `Taille` | nombre, `uom="m"` |  | — |
| `precision_xy` | `PrecisionXY` | code de la liste `precision` |  | `PrecisionXY` |
| `precision_z` | `PrecisionZ` | code de la liste `precision` |  | `PrecisionZ` |
| `commentaire` | `Commentaire` | texte |  | — |
| `geom` | `Geometrie` | `gml:Point` | oui | `Geometrie` |

</details>

<details>
<summary><b><code>anc_contour</code> → <code>GeometrieSupplementaire</code></b> · inspiré de GeometrieSupplementaire</summary>

| GeoPackage | GML | Forme dans le GML | Obligatoire | StaR-Elec |
|---|---|---|:---:|---|
| `id` | `gml:id` | attribut : `id` suivi du GUID | oui | `gml:id` |
| `id_ouvrage` | `geometriesupplementaire` | lien inversé : écrit dans l'ouvrage, vers son contour | oui | `geometriesupplementaire` |
| `commentaire` | `Commentaire` | texte |  | `Commentaire` |
| `geom` | `Surface2D` | `gml:Polygon` | oui | `Surface2.5D` |

</details>
<!-- FIN:CORRESPONDANCE -->

[Retour au README](README.md#la-table-de-correspondance)
