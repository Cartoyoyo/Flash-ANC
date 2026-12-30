# Dictionnaire

Les types d'ouvrages et de conduites, les champs, les listes de valeurs et la correspondance avec StaR-Elec. Les tableaux entre repères sont produits par les outils.

1. [Objets et annotations](#objets-et-annotations)
2. [Les codes et les icônes](#les-codes-et-les-icônes)
3. [Tous les champs, table par table](#tous-les-champs-table-par-table)
4. [Toutes les listes de valeurs](#toutes-les-listes-de-valeurs)
5. [Les métiers](#les-métiers)
6. [Des tables aux classes](#des-tables-aux-classes)
7. [Des champs aux éléments](#des-champs-aux-éléments)

## Objets et annotations

Tout ce qui est dessiné n'est pas un ouvrage d'assainissement.

| Sorte | Où | Exemples | Rôle |
|---|---|---|---|
| **Ouvrages et conduites** | `anc_regard`, `anc_pretraitement`, `anc_traitement`, `anc_dispositif_agree`, `anc_evacuation`, `anc_ventilation`, `anc_canalisation` | Fosse, filtre à sable, regard, conduite | Ils composent la filière |
| **Objets autour** | `anc_environnement` | Maison, puits, source, mare, piscine, arbre, WC, évier | Des choses réelles qui aident à lire le plan. Elles peuvent recevoir une conduite |
| **Repères** | `anc_environnement` : `sens_ecoulement`, `priorite`, `traces_eu` | Flèche de sens, repère de priorité, traces d'eaux usées | Des indications posées sur le plan, pas des équipements |
| **Représentation** | `anc_contour`, `rotation`, `taille_m`, `commentaire` | Emprise d'un ouvrage, orientation de l'icône, texte libre | Ce qui décrit le dessin d'un objet, pas un objet de plus |

## Les codes et les icônes

101 types : 67 ouvrages et 23 éléments autour de l'installation avec une icône, et 11 conduites avec un trait. Les icônes sont des plans simplifiés, presque toujours vus de dessus.

La dernière colonne donne la **classe StaR-Elec** la plus proche. Elle sert à structurer les données. Elle ne veut pas dire que l'ouvrage est électrique.

- `Conteneur` : une enveloppe placée par son centre, comme une fosse ou un filtre.
- `NoeudReseau` : un point du réseau, comme une vanne ou un rejet.
- `Regard` : un accès, avec une fonction libre.
- `Cheminement` et `Fourreau` : un tracé en ligne.
- `Materiel` : le fabricant et le modèle.

Cliquez sur une famille pour l'ouvrir.

<!-- AUTO:CODES -->
<details>
<summary><b>Conduites</b> · <code>anc_canalisation</code> · 11 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/conduites__eaux_usees.png" height="24" alt=""> | Canalisation EU | `eaux_usees` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__eaux_pluviales.png" height="24" alt=""> | Canalisation EP | `eaux_pluviales` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__non_precise.png" height="24" alt=""> | Canalisation (sans précision) | `non_precise` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__tranchee_drainante.png" height="24" alt=""> | Tranchée drainante | `tranchee_drainante` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__drain_ep.png" height="24" alt=""> | Drain EP | `drain_ep` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__epandage_ep.png" height="24" alt=""> | Épandage EP | `epandage_ep` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__tranchee_filtrante_traitement.png" height="24" alt=""> | Tranchée filtrante de traitement (épandage) | `tranchee_filtrante_traitement` | trait | propre à l'ANC |
| <img src="../symbologie/apercu/conduites__tranchee_filtrante.png" height="24" alt=""> | Tranchée filtrante | `tranchee_filtrante` | trait | propre à l'ANC |
| <img src="../symbologie/apercu/conduites__ventilation.png" height="24" alt=""> | Conduite de ventilation | `ventilation` | trait | `Cheminement` |
| <img src="../symbologie/apercu/conduites__gaine_electrique.png" height="24" alt=""> | Gaine électrique | `gaine_electrique` | trait | `Fourreau` |
| <img src="../symbologie/apercu/conduites__gaine_alimentation.png" height="24" alt=""> | Gaine d'alimentation | `gaine_alimentation` | trait | `Fourreau` |

</details>

<details>
<summary><b>Regards et relevage</b> · <code>anc_regard</code> · 16 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/regard__visite.png" height="40" alt=""> | Regard | `visite` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__controle.png" height="40" alt=""> | Regard de contrôle | `controle` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__repartition.png" height="40" alt=""> | Regard de répartition | `repartition` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__bouclage.png" height="40" alt=""> | Regard de bouclage | `bouclage` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__collecte.png" height="40" alt=""> | Regard de collecte | `collecte` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__prelevement.png" height="40" alt=""> | Regard de prélèvement | `prelevement` | 1,5 m | `Regard` |
| <img src="../symbologie/apercu/regard__te_visite.png" height="40" alt=""> | Té de visite | `te_visite` | 2,0 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__descente_toiture.png" height="40" alt=""> | Descente de toiture (DC) | `descente_toiture` | 2,0 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__siphon.png" height="40" alt=""> | Siphon | `siphon` | 1,5 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__siphon_sol.png" height="40" alt=""> | Siphon de sol | `siphon_sol` | 1,5 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__grille.png" height="40" alt=""> | Grille / avaloir EP | `grille` | 1,5 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__caniveau.png" height="40" alt=""> | Caniveau (grille à lamelles) | `caniveau` | 3,51 m | `Cheminement` |
| <img src="../symbologie/apercu/regard__collecteur_pluvial.png" height="40" alt=""> | Collecteur / caniveau pluvial | `collecteur_pluvial` | 2,0 m | `Cheminement` |
| <img src="../symbologie/apercu/regard__vanne.png" height="40" alt=""> | Vanne bidirectionnelle | `vanne` | 1,5 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__pompe_relevage.png" height="40" alt=""> | Pompe de relevage | `pompe_relevage` | 2,0 m | `NoeudReseau` |
| <img src="../symbologie/apercu/regard__chasse_auget.png" height="40" alt=""> | Chasse à auget | `chasse_auget` | 2,66 m | `Conteneur` |

</details>

<details>
<summary><b>Évacuation</b> · <code>anc_evacuation</code> · 9 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/evacuation__rejet.png" height="40" alt=""> | Rejet | `rejet` | 2,0 m | `NoeudReseau` |
| <img src="../symbologie/apercu/evacuation__puits_infiltration.png" height="40" alt=""> | Puits d'infiltration | `puits_infiltration` | 2,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__puits_perdu.png" height="40" alt=""> | Puits perdu | `puits_perdu` | 2,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__puits_pluvial.png" height="40" alt=""> | Puits perdu eaux pluviales | `puits_pluvial` | 2,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__tranchees_infiltration.png" height="40" alt=""> | Tranchées d'infiltration | `tranchees_infiltration` | 17,23 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__lit_infiltration.png" height="40" alt=""> | Lit d'infiltration | `lit_infiltration` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__zone_infiltration.png" height="40" alt=""> | Zone d'infiltration | `zone_infiltration` | 2,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__infiltration_graviers.png" height="40" alt=""> | Infiltration par graviers / galets | `infiltration_graviers` | 2,0 m | `Conteneur` |
| <img src="../symbologie/apercu/evacuation__en_attente.png" height="40" alt=""> | Évacuation en attente | `en_attente` | 2,0 m | propre à l'ANC |

</details>

<details>
<summary><b>Ventilation</b> · <code>anc_ventilation</code> · 3 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/ventilation__primaire.png" height="40" alt=""> | Ventilation primaire | `primaire` | 1,18 m | `NoeudReseau` |
| <img src="../symbologie/apercu/ventilation__secondaire.png" height="40" alt=""> | Ventilation secondaire | `secondaire` | 1,18 m | `NoeudReseau` |
| <img src="../symbologie/apercu/ventilation__epandage_ou_autre.png" height="40" alt=""> | Ventilation (épandage ou autre) | `epandage_ou_autre` | 1,18 m | `NoeudReseau` |

</details>

<details>
<summary><b>Prétraitement</b> · <code>anc_pretraitement</code> · 15 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/pretraitement__fosse_toutes_eaux.png" height="40" alt=""> | Fosse toutes eaux (FTE) | `fosse_toutes_eaux` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_toutes_eaux_prefiltre.png" height="40" alt=""> | FTE avec préfiltre incorporé | `fosse_toutes_eaux_prefiltre` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_toutes_eaux_decolloideur.png" height="40" alt=""> | FTE avec décolloïdeur | `fosse_toutes_eaux_decolloideur` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_septique.png" height="40" alt=""> | Fosse septique | `fosse_septique` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_etanche.png" height="40" alt=""> | Fosse étanche | `fosse_etanche` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_artisanale.png" height="40" alt=""> | Fosse artisanale | `fosse_artisanale` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__fosse_non_precisee.png" height="40" alt=""> | Fosse (sans précision) | `fosse_non_precisee` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__decanteur_digesteur.png" height="40" alt=""> | Décanteur-digesteur | `decanteur_digesteur` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__bac_decantation.png" height="40" alt=""> | Bac de décantation | `bac_decantation` | 3,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__bac_a_graisse.png" height="40" alt=""> | Bac à graisse | `bac_a_graisse` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__debourbeur.png" height="40" alt=""> | Débourbeur | `debourbeur` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__separateur_hydrocarbure.png" height="40" alt=""> | Séparateur à hydrocarbures | `separateur_hydrocarbure` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__prefiltre.png" height="40" alt=""> | Préfiltre | `prefiltre` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__filtre_pouzzolane.png" height="40" alt=""> | Filtre à pouzzolane | `filtre_pouzzolane` | 3,43 m | `Conteneur` |
| <img src="../symbologie/apercu/pretraitement__filtre_pra.png" height="40" alt=""> | Filtre « PRA » | `filtre_pra` | 3,33 m | `Conteneur` |

</details>

<details>
<summary><b>Traitement</b> · <code>anc_traitement</code> · 20 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/traitement__tranchees_epandage.png" height="40" alt=""> | Tranchées d'épandage | `tranchees_epandage` | 17,23 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__lit_epandage.png" height="40" alt=""> | Lit d'épandage | `lit_epandage` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__epandage_non_precise.png" height="40" alt=""> | Épandage | `epandage_non_precise` | 17,05 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_sable_vertical_draine.png" height="40" alt=""> | Filtre à sable vertical drainé (FSVD) | `filtre_sable_vertical_draine` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_sable_vertical_non_draine.png" height="40" alt=""> | Filtre à sable vertical non drainé (FSVND) | `filtre_sable_vertical_non_draine` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_sable_horizontal_draine.png" height="40" alt=""> | Filtre à sable horizontal drainé (FSHD) | `filtre_sable_horizontal_draine` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_sable_horizontal.png" height="40" alt=""> | Filtre à sable horizontal (FSH) | `filtre_sable_horizontal` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_sable_septodiffuseurs.png" height="40" alt=""> | Filtre à sable par septodiffuseurs | `filtre_sable_septodiffuseurs` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__septodiffuseurs.png" height="40" alt=""> | Septodiffuseurs | `septodiffuseurs` | 4,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_zeolite.png" height="40" alt=""> | Filtre à zéolite | `filtre_zeolite` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__tertre_draine.png" height="40" alt=""> | Tertre drainé | `tertre_draine` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__tertre_infiltration.png" height="40" alt=""> | Tertre non drainé / d'infiltration | `tertre_infiltration` | 8,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__drains.png" height="40" alt=""> | Drains | `drains` | 22,7 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__patte_d_araignee.png" height="40" alt=""> | Patte d'araignée | `patte_d_araignee` | 22,72 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_epurateur.png" height="40" alt=""> | Filtre épurateur | `filtre_epurateur` | 3,65 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_epurateur_cheminement.png" height="40" alt=""> | Filtre épurateur à cheminement | `filtre_epurateur_cheminement` | 3,21 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_bacterien.png" height="40" alt=""> | Filtre bactérien | `filtre_bacterien` | 3,21 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__filtre_cheminement_lent.png" height="40" alt=""> | Filtre à cheminement lent | `filtre_cheminement_lent` | 3,44 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__plateau_bacterien.png" height="40" alt=""> | Plateau bactérien | `plateau_bacterien` | 3,0 m | `Conteneur` |
| <img src="../symbologie/apercu/traitement__plateau_absorbant.png" height="40" alt=""> | Plateau absorbant | `plateau_absorbant` | 5,67 m | `Conteneur` |

</details>

<details>
<summary><b>Dispositifs agréés</b> · <code>anc_dispositif_agree</code> · 4 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/agree__microstation.png" height="40" alt=""> | Micro-station | `microstation` | 6,25 m | `Conteneur` + `Materiel` |
| <img src="../symbologie/apercu/agree__filtre_compact.png" height="40" alt=""> | Filtre compact | `filtre_compact` | 5,8 m | `Conteneur` + `Materiel` |
| <img src="../symbologie/apercu/agree__filtre_coco.png" height="40" alt=""> | Filtre à coco | `filtre_coco` | 5,8 m | `Conteneur` + `Materiel` |
| <img src="../symbologie/apercu/agree__filtre_plante.png" height="40" alt=""> | Filtre planté | `filtre_plante` | 8,0 m | `Conteneur` + `Materiel` |

</details>

<details>
<summary><b>Autour de l'installation</b> · <code>anc_environnement</code> · 23 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="../symbologie/apercu/environnement__habitation.png" height="40" alt=""> | Habitation | `habitation` | 17,05 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__mobile_home.png" height="40" alt=""> | Mobil-home | `mobile_home` | 10,64 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__puits.png" height="40" alt=""> | Puits | `puits` | 2,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__source.png" height="40" alt=""> | Source | `source` | 1,7 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__mare.png" height="40" alt=""> | Mare | `mare` | 8,06 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__piscine.png" height="40" alt=""> | Piscine | `piscine` | 10,07 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__citerne_ep.png" height="40" alt=""> | Citerne / récupération d'eau pluviale | `citerne_ep` | 1,73 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__reserve_d_eau.png" height="40" alt=""> | Réserve d'eau | `reserve_d_eau` | 2,39 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__retention_ep.png" height="40" alt=""> | Rétention EP | `retention_ep` | 3,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__fosse_a_purin.png" height="40" alt=""> | Fosse à purin | `fosse_a_purin` | 3,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__aire_compostage.png" height="40" alt=""> | Aire de compostage | `aire_compostage` | 3,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__arbre.png" height="40" alt=""> | Arbre | `arbre` | 4,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__wc.png" height="40" alt=""> | WC | `wc` | 1,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__wc_exterieur_chimique.png" height="40" alt=""> | WC extérieur / chimique | `wc_exterieur_chimique` | 1,5 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__toilette_seche.png" height="40" alt=""> | Toilette sèche | `toilette_seche` | 1,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__douche.png" height="40" alt=""> | Douche | `douche` | 1,5 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__baignoire.png" height="40" alt=""> | Baignoire | `baignoire` | 1,93 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__sanibroyeur.png" height="40" alt=""> | Sanibroyeur | `sanibroyeur` | 1,5 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__evier.png" height="40" alt=""> | Évier | `evier` | 2,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__lave_linge.png" height="40" alt=""> | Lave-linge | `lave_linge` | 2,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__sens_ecoulement.png" height="40" alt=""> | Sens de l'écoulement | `sens_ecoulement` | 0,6 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__traces_eu.png" height="40" alt=""> | Traces EU | `traces_eu` | 2,0 m | propre à l'ANC |
| <img src="../symbologie/apercu/environnement__priorite.png" height="40" alt=""> | Priorité 1 | `priorite` | 2,0 m | propre à l'ANC |

</details>
<!-- FIN:CODES -->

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

Les listes des types sont dans [Les codes et les icônes](#les-codes-et-les-icônes).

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

## Des tables aux classes

| Table du GeoPackage | Classe du GML | Classe StaR-Elec qui l'inspire |
|---|---|---|
| `anc_filiere` | `Filiere` | `ReseauUtilite` |
| `anc_regard` | `Regard` | `Regard`, `NoeudReseau`, `Cheminement` ou `Conteneur`, selon le type |
| `anc_pretraitement` | `Pretraitement` | `Conteneur` |
| `anc_traitement` | `Traitement` | `Conteneur` |
| `anc_dispositif_agree` | `DispositifAgree` | `Conteneur` et `Materiel` |
| `anc_evacuation` | `Evacuation` | `Conteneur` ou `NoeudReseau` |
| `anc_ventilation` | `Ventilation` | `NoeudReseau` |
| `anc_environnement` | `Environnement` | — |
| `anc_canalisation` | `Canalisation` | `Cheminement` |
| `anc_contour` | `GeometrieSupplementaire` | `GeometrieSupplementaire` |
| `anc_liste_valeurs` | listes du schéma XSD | — |
| `layer_styles` | non transmis | — |
| — | `Metadonnees` | — |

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

[Retour au README](../README.md)

## Des types et des valeurs

Les codes ne changent pas d'un format à l'autre : `fosse_toutes_eaux` s'écrit `fosse_toutes_eaux` dans le GML. La correspondance de chaque type avec les classes de StaR-Elec est dans [Les codes et les icônes](#les-codes-et-les-icônes).
