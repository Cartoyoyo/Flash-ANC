<div align="center">

# Flash-ANC

**Une proposition pour ouvrir le débat : quel format d'échange pour l'assainissement non collectif (ANC),<br>entre les bureaux d'études, les prestataires et les SPANC ?**

**Version 0.3** · à discuter

![Version](https://img.shields.io/badge/version-0.3-blue)
![Licence](https://img.shields.io/badge/licence-Etalab%202.0-green)
![Statut](https://img.shields.io/badge/statut-proposition%20en%20discussion-orange)
![Formats](https://img.shields.io/badge/formats-GeoPackage%20%7C%20GML%20%7C%20GeoJSON%20%7C%20CSV-blue)
![Projection](https://img.shields.io/badge/projection-Lambert%2093-blue)
![Types](https://img.shields.io/badge/types-101-green)

</div>

> [!IMPORTANT]
> **Ce dépôt ouvre une discussion. Il ne fixe pas de règle, sauf pour ceux qui voudraient la suivre :)** La version 0.3 est une base concrète, faite pour être essayée, critiquée et corrigée. Rien n'y est définitif : ni les codes, ni les champs, ni les icônes, ni le nom.
>
> Flash-ANC n'est **pas un standard du CNIG**.

## Télécharger

| Fichier | Pour quoi faire |
|---|---|
| **[Modèle GeoPackage](https://github.com/Cartoyoyo/Flash-ANC/raw/main/telechargement/flash_anc_modele.gpkg)** | Saisir vos filières dans QGIS |
| **[Schéma GML](telechargement/flash_anc.xsd)** | Contrôler un fichier d'échange |
| **[Exemple GML](telechargement/flash_anc_exemple.gml)** | Voir à quoi ressemble un fichier d'échange |
| **[Exemple GeoJSON](telechargement/flash_anc_exemple.geojson)** | Voir les filières d'exemple sur une carte |
| **[Exemple CSV](telechargement/flash_anc_exemple_csv)** | Ouvrir les données dans un tableur |

Le modèle se télécharge en un clic. Pour les autres, utilisez le bouton de téléchargement de la page. Tous les fichiers sont dans le dossier [`telechargement`](telechargement), avec deux GeoPackage d'exemples.

## Sommaire

1. [Pourquoi ce projet](#pourquoi-ce-projet)
2. [Qui échange quoi](#qui-échange-quoi)
3. [Les principes](#les-principes)
4. [Le modèle](#le-modèle)
5. [Les codes et les icônes](#les-codes-et-les-icônes)
6. [Exemples de filières](#exemples-de-filières)
7. [Le GeoPackage](#le-geopackage)
8. [Le GML d'échange](#le-gml-déchange)
9. [Le GeoJSON et le CSV](#le-geojson-et-le-csv)
10. [La table de correspondance](#la-table-de-correspondance)
11. [Les fichiers livrés](#les-fichiers-livrés)
12. [Comment le modèle a été construit](#comment-le-modèle-a-été-construit)
13. [Limites de la version 0.3](#limites-de-la-version-03)
14. [Ouvrir le débat](#ouvrir-le-débat)
15. [Les versions](#les-versions)
16. [Glossaire](#glossaire)

---

## Pourquoi ce projet

Autour d'une même installation, plusieurs métiers dessinent la même chose. Le bureau d'études dessine la filière qu'il conçoit. Le prestataire dessine celle qu'il contrôle, entretient ou répare. Le SPANC suit toutes celles de son territoire.

Souvent, ce dessin circule en PDF ou sur papier. Celui qui le reçoit doit alors **le redessiner et ressaisir les données**. Et sans langue commune, un même ouvrage peut porter un nom, un code et un symbole différents d'un métier à l'autre.

Les réseaux publics ont leurs standards de données. StaR-Eau décrit l'eau potable, l'assainissement collectif et les eaux pluviales. StaR-Elec décrit les réseaux électriques. StaR-DT sert aux déclarations de travaux. **L'assainissement non collectif n'y est pas.** Nous n'en avons trouvé aucune mention dans le standard StaR-Eau v2024. Notre recherche d'un autre standard de données ANC, courte, n'a rien donné non plus.

Flash-ANC met donc trois choses sur la table :

- **une codification** : un code unique pour chaque type d'ouvrage et de conduite ;
- **un dessin commun** : une icône par ouvrage, un trait par conduite ;
- **deux fichiers principaux** : un GeoPackage pour travailler dans QGIS, et un GML pour échanger entre logiciels. Un GeoJSON et des CSV s'y ajoutent, pour consulter.

**Flash-ANC se place dans la même ligne que StaR-Eau et StaR-Elec** : une description commune, documentée et ouverte, que chacun peut réutiliser. C'est pourquoi il est publié sous [Licence Ouverte Etalab 2.0](LICENSE.md), comme le dépôt de StaR-Eau. Celui de StaR-Elec est aussi sous une licence ouverte (MIT).

Son nom est un clin d'œil à ces « StaR » : après l'étoile, l'éclair. Il dit aussi le but, un échange rapide et efficace.

La question posée est simple : **sur quoi pouvons-nous nous mettre d'accord ?**

## Qui échange quoi

```mermaid
flowchart LR
    BE["<b>Bureau d'études</b><br>conçoit la filière"]
    PR["<b>Prestataire</b><br>contrôle, entretient,<br>réalise les travaux"]
    SP["<b>SPANC</b><br>suit les installations<br>du territoire"]
    BE <-->|GML| SP
    PR <-->|GML| SP
    BE <-->|GML| PR
```

| Acteur | Ce qu'il peut envoyer | Ce qu'il peut recevoir | Ce qu'il y gagne |
|---|---|---|---|
| **Bureau d'études** | Le schéma de la filière étudiée | Le schéma de l'installation en place | Partir de l'existant, sans tout redessiner |
| **Prestataire** | Le schéma relevé sur le terrain ou après travaux | Le schéma connu du SPANC, avant sa visite | Savoir où sont les ouvrages, et rendre un travail directement utilisable |
| **SPANC** | Le schéma qu'il possède | Les schémas des bureaux d'études et des prestataires | Une base homogène, sans ressaisie |

Ces échanges sont **visés**, pas encore en service : aucun logiciel métier ne lit le format à ce jour.

### Un exemple d'échange

1. Le SPANC envoie au prestataire le GML des installations à visiter.
2. Le prestataire l'ouvre dans QGIS, après conversion en GeoPackage.
3. Sur place, il corrige le schéma : un regard oublié, un épandage mal placé.
4. Il renvoie un GML. Le SPANC vérifie avec le schéma XSD que le fichier est bien rempli.
5. Le SPANC compare avec ses données, puis décide de ce qu'il garde.

### Les règles proposées pour bien échanger

| Règle | Pourquoi |
|---|---|
| **Garder les identifiants reçus** | Le destinataire retrouve ses objets, même déplacés ou corrigés. |
| **Donner un nouvel identifiant à chaque nouvel ouvrage** | Deux ouvrages ne se confondent jamais. |
| **Indiquer qui a dessiné le schéma** | Le métier et l'organisme : le destinataire sait à qui poser une question. |
| **Signer seulement ce que l'on change** | Un regard ajouté par une entreprise porte son organisme et sa date. Le reste du schéma garde ceux du premier dessin. |
| **Indiquer la date du dessin** | Il sait de quand date le schéma. La date du fichier, elle, change à chaque envoi. |
| **Noter `projete` pour une filière à l'étude** | Personne ne la prend pour une installation construite. |
| **Noter `vu` ou `suppose`** | Le destinataire sait ce qui a été constaté sur place. |
| **Indiquer le producteur du fichier** | On sait quel service ou quel logiciel l'a fabriqué. |
| **Relire les commentaires avant l'envoi** | Ils partent tels quels et ne doivent contenir aucune donnée personnelle. |

**Le GML décrit l'installation, rien d'autre.** Le rapport de contrôle, l'avis du SPANC, l'étude de sol et le devis suivent leur propre chemin.

## Les principes

| Principe | Ce que cela veut dire |
|---|---|
| **La filière est au centre** | Chaque ouvrage et chaque conduite appartient à une filière. |
| **Rester schématique** | Un ouvrage est un point. Son contour est facultatif. |
| **Dire ce que vaut le plan** | Chaque filière indique si c'est un schéma indicatif ou un plan de récolement. |
| **Ne pas inventer de précision** | Un schéma indicatif n'a pas de classe de précision. Une classe laisserait croire à une mesure. |
| **Réutiliser l'existant** | L'organisation vient de StaR-Elec. Les mots des réseaux viennent de StaR-Eau. |
| **Aucune donnée personnelle** | Ni nom, ni adresse, ni téléphone. La parcelle permet de retrouver le propriétaire : facultative dans le GeoPackage, elle n'est **jamais transmise** dans le GML. |

## Le modèle

```mermaid
flowchart LR
    F(["<b>anc_filiere</b><br>une installation"])
    F --> P["<b>anc_pretraitement</b><br>fosse, bac à graisse…"]
    F --> T["<b>anc_traitement</b><br>filtre à sable, épandage…"]
    F --> A["<b>anc_dispositif_agree</b><br>micro-station, filtre compact…"]
    F --> R["<b>anc_regard</b><br>regard, vanne, pompe…"]
    F --> E["<b>anc_evacuation</b><br>rejet, infiltration…"]
    F --> V["<b>anc_ventilation</b><br>primaire, secondaire…"]
    F --> C["<b>anc_canalisation</b><br>relie deux ouvrages"]
    F --> N["<b>anc_environnement</b><br>maison, puits, arbre…"]
    P & T & A & E & N -.-> K["<b>anc_contour</b><br>emprise, facultative"]
```

- **`id_filiere`** rattache chaque ouvrage à sa filière.
- **`id_debut` et `id_fin`** disent quels ouvrages une canalisation relie. On peut ainsi suivre l'eau, de la maison jusqu'au rejet.
- **`anc_contour`** donne l'emprise réelle d'un ouvrage, quand on la connaît.
- **`anc_environnement`** décrit ce qui entoure l'installation : la maison, le puits, les arbres. Ce ne sont pas des ouvrages d'assainissement, mais ils aident à lire le plan. Pour un puits ou une source, `eau_consommation` dit si l'eau est bue.
- **`anc_liste_valeurs`** contient tous les codes. Le fichier s'explique donc tout seul.

### Exemple de lecture

La filière `EX-1` du fichier d'exemple se lit ainsi :

| Étape | Table | Code |
|---|---|---|
| Regard de visite | `anc_regard` | `visite` |
| Fosse toutes eaux de 3 m³ | `anc_pretraitement` | `fosse_toutes_eaux` |
| Regard de répartition | `anc_regard` | `repartition` |
| Filtre à sable vertical drainé de 25 m² | `anc_traitement` | `filtre_sable_vertical_draine` |
| Regard de collecte | `anc_regard` | `collecte` |
| Rejet au fossé | `anc_evacuation` | `rejet`, avec `milieu` = `fosse` |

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
| <img src="icones/apercu/conduites__eaux_usees.png" height="24" alt=""> | Canalisation EU | `eaux_usees` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__eaux_pluviales.png" height="24" alt=""> | Canalisation EP | `eaux_pluviales` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__non_precise.png" height="24" alt=""> | Canalisation (sans précision) | `non_precise` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__tranchee_drainante.png" height="24" alt=""> | Tranchée drainante | `tranchee_drainante` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__drain_ep.png" height="24" alt=""> | Drain EP | `drain_ep` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__epandage_ep.png" height="24" alt=""> | Épandage EP | `epandage_ep` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__tranchee_filtrante_traitement.png" height="24" alt=""> | Tranchée filtrante de traitement (épandage) | `tranchee_filtrante_traitement` | trait | propre à l'ANC |
| <img src="icones/apercu/conduites__tranchee_filtrante.png" height="24" alt=""> | Tranchée filtrante | `tranchee_filtrante` | trait | propre à l'ANC |
| <img src="icones/apercu/conduites__ventilation.png" height="24" alt=""> | Conduite de ventilation | `ventilation` | trait | `Cheminement` |
| <img src="icones/apercu/conduites__gaine_electrique.png" height="24" alt=""> | Gaine électrique | `gaine_electrique` | trait | `Fourreau` |
| <img src="icones/apercu/conduites__gaine_alimentation.png" height="24" alt=""> | Gaine d'alimentation | `gaine_alimentation` | trait | `Fourreau` |

</details>

<details>
<summary><b>Regards et relevage</b> · <code>anc_regard</code> · 16 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/regard__visite.png" height="40" alt=""> | Regard | `visite` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__controle.png" height="40" alt=""> | Regard de contrôle | `controle` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__repartition.png" height="40" alt=""> | Regard de répartition | `repartition` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__bouclage.png" height="40" alt=""> | Regard de bouclage | `bouclage` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__collecte.png" height="40" alt=""> | Regard de collecte | `collecte` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__prelevement.png" height="40" alt=""> | Regard de prélèvement | `prelevement` | 1,5 m | `Regard` |
| <img src="icones/apercu/regard__te_visite.png" height="40" alt=""> | Té de visite | `te_visite` | 2,0 m | `NoeudReseau` |
| <img src="icones/apercu/regard__descente_toiture.png" height="40" alt=""> | Descente de toiture (DC) | `descente_toiture` | 2,0 m | `NoeudReseau` |
| <img src="icones/apercu/regard__siphon.png" height="40" alt=""> | Siphon | `siphon` | 1,5 m | `NoeudReseau` |
| <img src="icones/apercu/regard__siphon_sol.png" height="40" alt=""> | Siphon de sol | `siphon_sol` | 1,5 m | `NoeudReseau` |
| <img src="icones/apercu/regard__grille.png" height="40" alt=""> | Grille / avaloir EP | `grille` | 1,5 m | `NoeudReseau` |
| <img src="icones/apercu/regard__caniveau.png" height="40" alt=""> | Caniveau (grille à lamelles) | `caniveau` | 3,51 m | `Cheminement` |
| <img src="icones/apercu/regard__collecteur_pluvial.png" height="40" alt=""> | Collecteur / caniveau pluvial | `collecteur_pluvial` | 2,0 m | `Cheminement` |
| <img src="icones/apercu/regard__vanne.png" height="40" alt=""> | Vanne bidirectionnelle | `vanne` | 1,5 m | `NoeudReseau` |
| <img src="icones/apercu/regard__pompe_relevage.png" height="40" alt=""> | Pompe de relevage | `pompe_relevage` | 2,0 m | `NoeudReseau` |
| <img src="icones/apercu/regard__chasse_auget.png" height="40" alt=""> | Chasse à auger | `chasse_auget` | 2,66 m | `Conteneur` |

</details>

<details>
<summary><b>Évacuation</b> · <code>anc_evacuation</code> · 9 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/evacuation__rejet.png" height="40" alt=""> | Rejet | `rejet` | 2,0 m | `NoeudReseau` |
| <img src="icones/apercu/evacuation__puits_infiltration.png" height="40" alt=""> | Puits d'infiltration | `puits_infiltration` | 2,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__puits_perdu.png" height="40" alt=""> | Puits perdu | `puits_perdu` | 2,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__puits_pluvial.png" height="40" alt=""> | Puits perdu eaux pluviales | `puits_pluvial` | 2,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__tranchees_infiltration.png" height="40" alt=""> | Tranchées d'infiltration | `tranchees_infiltration` | 17,23 m | `Conteneur` |
| <img src="icones/apercu/evacuation__lit_infiltration.png" height="40" alt=""> | Lit d'infiltration | `lit_infiltration` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__zone_infiltration.png" height="40" alt=""> | Zone d'infiltration | `zone_infiltration` | 2,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__infiltration_graviers.png" height="40" alt=""> | Infiltration par graviers / galets | `infiltration_graviers` | 2,0 m | `Conteneur` |
| <img src="icones/apercu/evacuation__en_attente.png" height="40" alt=""> | Évacuation en attente | `en_attente` | 2,0 m | propre à l'ANC |

</details>

<details>
<summary><b>Ventilation</b> · <code>anc_ventilation</code> · 3 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/ventilation__primaire.png" height="40" alt=""> | Ventilation primaire | `primaire` | 1,18 m | `NoeudReseau` |
| <img src="icones/apercu/ventilation__secondaire.png" height="40" alt=""> | Ventilation secondaire | `secondaire` | 1,18 m | `NoeudReseau` |
| <img src="icones/apercu/ventilation__epandage_ou_autre.png" height="40" alt=""> | Ventilation (épandage ou autre) | `epandage_ou_autre` | 1,18 m | `NoeudReseau` |

</details>

<details>
<summary><b>Prétraitement</b> · <code>anc_pretraitement</code> · 15 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/pretraitement__fosse_toutes_eaux.png" height="40" alt=""> | Fosse toutes eaux (FTE) | `fosse_toutes_eaux` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_toutes_eaux_prefiltre.png" height="40" alt=""> | FTE avec préfiltre incorporé | `fosse_toutes_eaux_prefiltre` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_toutes_eaux_decolloideur.png" height="40" alt=""> | FTE avec décolloïdeur | `fosse_toutes_eaux_decolloideur` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_septique.png" height="40" alt=""> | Fosse septique | `fosse_septique` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_etanche.png" height="40" alt=""> | Fosse étanche | `fosse_etanche` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_artisanale.png" height="40" alt=""> | Fosse artisanale | `fosse_artisanale` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__fosse_non_precisee.png" height="40" alt=""> | Fosse (sans précision) | `fosse_non_precisee` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__decanteur_digesteur.png" height="40" alt=""> | Décanteur-digesteur | `decanteur_digesteur` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__bac_decantation.png" height="40" alt=""> | Bac de décantation | `bac_decantation` | 3,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__bac_a_graisse.png" height="40" alt=""> | Bac à graisse | `bac_a_graisse` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__debourbeur.png" height="40" alt=""> | Débourbeur | `debourbeur` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__separateur_hydrocarbure.png" height="40" alt=""> | Séparateur à hydrocarbures | `separateur_hydrocarbure` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__prefiltre.png" height="40" alt=""> | Préfiltre | `prefiltre` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__filtre_pouzzolane.png" height="40" alt=""> | Filtre à pouzzolane | `filtre_pouzzolane` | 3,43 m | `Conteneur` |
| <img src="icones/apercu/pretraitement__filtre_pra.png" height="40" alt=""> | Filtre « PRA » | `filtre_pra` | 3,33 m | `Conteneur` |

</details>

<details>
<summary><b>Traitement</b> · <code>anc_traitement</code> · 20 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/traitement__tranchees_epandage.png" height="40" alt=""> | Tranchées d'épandage | `tranchees_epandage` | 17,23 m | `Conteneur` |
| <img src="icones/apercu/traitement__lit_epandage.png" height="40" alt=""> | Lit d'épandage | `lit_epandage` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__epandage_non_precise.png" height="40" alt=""> | Épandage | `epandage_non_precise` | 17,05 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_sable_vertical_draine.png" height="40" alt=""> | Filtre à sable vertical drainé (FSVD) | `filtre_sable_vertical_draine` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_sable_vertical_non_draine.png" height="40" alt=""> | Filtre à sable vertical non drainé (FSVND) | `filtre_sable_vertical_non_draine` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_sable_horizontal_draine.png" height="40" alt=""> | Filtre à sable horizontal drainé (FSHD) | `filtre_sable_horizontal_draine` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_sable_horizontal.png" height="40" alt=""> | Filtre à sable horizontal (FSH) | `filtre_sable_horizontal` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_sable_septodiffuseurs.png" height="40" alt=""> | Filtre à sable par septodiffuseurs | `filtre_sable_septodiffuseurs` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__septodiffuseurs.png" height="40" alt=""> | Septodiffuseurs | `septodiffuseurs` | 4,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_zeolite.png" height="40" alt=""> | Filtre à zéolite | `filtre_zeolite` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__tertre_draine.png" height="40" alt=""> | Tertre drainé | `tertre_draine` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__tertre_infiltration.png" height="40" alt=""> | Tertre non drainé / d'infiltration | `tertre_infiltration` | 8,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__drains.png" height="40" alt=""> | Drains | `drains` | 22,7 m | `Conteneur` |
| <img src="icones/apercu/traitement__patte_d_araignee.png" height="40" alt=""> | Patte d'araignée | `patte_d_araignee` | 22,72 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_epurateur.png" height="40" alt=""> | Filtre épurateur | `filtre_epurateur` | 3,65 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_epurateur_cheminement.png" height="40" alt=""> | Filtre épurateur à cheminement | `filtre_epurateur_cheminement` | 3,21 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_bacterien.png" height="40" alt=""> | Filtre bactérien | `filtre_bacterien` | 3,21 m | `Conteneur` |
| <img src="icones/apercu/traitement__filtre_cheminement_lent.png" height="40" alt=""> | Filtre à cheminement lent | `filtre_cheminement_lent` | 3,44 m | `Conteneur` |
| <img src="icones/apercu/traitement__plateau_bacterien.png" height="40" alt=""> | Plateau bactérien | `plateau_bacterien` | 3,0 m | `Conteneur` |
| <img src="icones/apercu/traitement__plateau_absorbant.png" height="40" alt=""> | Plateau absorbant | `plateau_absorbant` | 5,67 m | `Conteneur` |

</details>

<details>
<summary><b>Dispositifs agréés</b> · <code>anc_dispositif_agree</code> · 4 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/agree__microstation.png" height="40" alt=""> | Micro-station | `microstation` | 6,25 m | `Conteneur` + `Materiel` |
| <img src="icones/apercu/agree__filtre_compact.png" height="40" alt=""> | Filtre compact | `filtre_compact` | 5,8 m | `Conteneur` + `Materiel` |
| <img src="icones/apercu/agree__filtre_coco.png" height="40" alt=""> | Filtre à coco | `filtre_coco` | 5,8 m | `Conteneur` + `Materiel` |
| <img src="icones/apercu/agree__filtre_plante.png" height="40" alt=""> | Filtre planté | `filtre_plante` | 8,0 m | `Conteneur` + `Materiel` |

</details>

<details>
<summary><b>Autour de l'installation</b> · <code>anc_environnement</code> · 23 types</summary>

| Icône | Type | Code | Taille par défaut | Classe StaR-Elec |
|:---:|---|---|---:|---|
| <img src="icones/apercu/environnement__habitation.png" height="40" alt=""> | Habitation | `habitation` | 17,05 m | propre à l'ANC |
| <img src="icones/apercu/environnement__mobile_home.png" height="40" alt=""> | Mobil-home | `mobile_home` | 10,64 m | propre à l'ANC |
| <img src="icones/apercu/environnement__puits.png" height="40" alt=""> | Puits | `puits` | 2,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__source.png" height="40" alt=""> | Source | `source` | 1,7 m | propre à l'ANC |
| <img src="icones/apercu/environnement__mare.png" height="40" alt=""> | Mare | `mare` | 8,06 m | propre à l'ANC |
| <img src="icones/apercu/environnement__piscine.png" height="40" alt=""> | Piscine | `piscine` | 10,07 m | propre à l'ANC |
| <img src="icones/apercu/environnement__citerne_ep.png" height="40" alt=""> | Citerne / récupération d'eau pluviale | `citerne_ep` | 1,73 m | propre à l'ANC |
| <img src="icones/apercu/environnement__reserve_d_eau.png" height="40" alt=""> | Réserve d'eau | `reserve_d_eau` | 2,39 m | propre à l'ANC |
| <img src="icones/apercu/environnement__retention_ep.png" height="40" alt=""> | Rétention EP | `retention_ep` | 3,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__fosse_a_purin.png" height="40" alt=""> | Fosse à purin | `fosse_a_purin` | 3,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__aire_compostage.png" height="40" alt=""> | Aire de compostage | `aire_compostage` | 3,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__arbre.png" height="40" alt=""> | Arbre | `arbre` | 4,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__wc.png" height="40" alt=""> | WC | `wc` | 1,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__wc_exterieur_chimique.png" height="40" alt=""> | WC extérieur / chimique | `wc_exterieur_chimique` | 1,5 m | propre à l'ANC |
| <img src="icones/apercu/environnement__toilette_seche.png" height="40" alt=""> | Toilette sèche | `toilette_seche` | 1,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__douche.png" height="40" alt=""> | Douche | `douche` | 1,5 m | propre à l'ANC |
| <img src="icones/apercu/environnement__baignoire.png" height="40" alt=""> | Baignoire | `baignoire` | 1,93 m | propre à l'ANC |
| <img src="icones/apercu/environnement__sanibroyeur.png" height="40" alt=""> | Sanibroyeur | `sanibroyeur` | 1,5 m | propre à l'ANC |
| <img src="icones/apercu/environnement__evier.png" height="40" alt=""> | Évier | `evier` | 2,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__lave_linge.png" height="40" alt=""> | Lave-linge | `lave_linge` | 2,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__sens_ecoulement.png" height="40" alt=""> | Sens de l'écoulement | `sens_ecoulement` | 0,6 m | propre à l'ANC |
| <img src="icones/apercu/environnement__traces_eu.png" height="40" alt=""> | Traces EU | `traces_eu` | 2,0 m | propre à l'ANC |
| <img src="icones/apercu/environnement__priorite.png" height="40" alt=""> | Priorité 1 | `priorite` | 2,0 m | propre à l'ANC |

</details>
<!-- FIN:CODES -->

## Exemples de filières

Ces 30 filières fictives montrent les 67 icônes des ouvrages et les 11 conduites, assemblées comme sur un plan. Cliquez sur une image pour l'agrandir.

> [!IMPORTANT]
> Ce sont des **exemples de dessin**, pas des filières conseillées ni conformes. Certaines montrent d'anciens ouvrages, que l'on rencontre encore sur le terrain.

### Filtres à sable

<sub>Filières D-01 à D-06</sub>

[![Filtres à sable](images/filieres_1_filtres_a_sable.png)](images/filieres_1_filtres_a_sable.png)

### Épandages et tertres

<sub>Filières D-07 à D-10, D-12 et D-13</sub>

[![Épandages et tertres](images/filieres_2_epandages_et_tertres.png)](images/filieres_2_epandages_et_tertres.png)

### Filtre à zéolite et dispositifs agréés

<sub>Filières D-11 et D-14 à D-17</sub>

[![Filtre à zéolite et dispositifs agréés](images/filieres_3_zeolite_et_agrees.png)](images/filieres_3_zeolite_et_agrees.png)

### Fosses sans traitement et anciens ouvrages

<sub>Filières D-18 à D-27</sub>

[![Fosses sans traitement et anciens ouvrages](images/filieres_4_fosses_seules_et_anciens.png)](images/filieres_4_fosses_seules_et_anciens.png)

### Eaux pluviales et eaux d'un garage

<sub>Filières D-28 à D-30</sub>

[![Eaux pluviales et eaux d'un garage](images/filieres_5_eaux_pluviales.png)](images/filieres_5_eaux_pluviales.png)

### Lire un schéma

| Dessin | Ce qu'il représente |
|---|---|
| Carré avec des lettres | Un regard : `R` visite, `RR` répartition, `RC` collecte, `RB` bouclage, `RP` prélèvement, `RCt` contrôle. Le siphon (`SI`) suit le même principe. |
| Trait rouge | Eaux usées |
| Trait bleu | Eaux pluviales |
| Trait gris | Ventilation |
| Trait vert | Tranchée filtrante |

Les icônes sont des **symboles** : leur taille n'est pas l'emprise au sol. Chaque type a une taille par défaut, que le champ `taille_m` peut remplacer. Dans ces schémas, quelques petits ouvrages sont agrandis et quelques grands sont réduits, pour rester lisibles. L'emprise réelle se dessine dans `anc_contour`.

Pour les ouvrir dans QGIS : [`flash_anc_demonstration.gpkg`](telechargement/flash_anc_demonstration.gpkg).

## Le GeoPackage

Le GeoPackage est le **fichier de travail**. Un seul fichier contient les tables, les listes de valeurs, les icônes et les formulaires. On l'ouvre dans QGIS, sans installer de logiciel ni de serveur.

### Ce qu'il contient

| Table | Géométrie | Rôle |
|---|---|---|
| `anc_filiere` | point | L'installation. Tout s'y rattache. |
| `anc_regard` | point | Les regards, les siphons, les vannes, la pompe de relevage, la collecte des eaux de surface |
| `anc_pretraitement` | point | Les fosses, les bacs, les préfiltres |
| `anc_traitement` | point | Les filtres, les épandages, les tertres |
| `anc_dispositif_agree` | point | Les micro-stations et les filtres agréés |
| `anc_evacuation` | point | Les rejets et les infiltrations |
| `anc_ventilation` | point | Les ventilations |
| `anc_environnement` | point | Ce qui entoure l'installation : maison, puits, source, arbre, piscine… |
| `anc_canalisation` | ligne | Les conduites, les drains et les gaines |
| `anc_contour` | surface | L'emprise réelle d'un ouvrage, facultative |
| `anc_liste_valeurs` | aucune | Tous les codes, avec leur libellé, leur classe StaR-Elec et leur icône |
| `layer_styles` | aucune | Les styles de QGIS : icônes, traits et listes déroulantes |

### Les règles

| Règle | Détail |
|---|---|
| **Projection** | Lambert 93 (EPSG:2154), en deux dimensions |
| **Identifiants** | Chaque objet a un `id` unique, de type GUID. Il ne change jamais, même si l'objet est déplacé. |
| **Rattachement** | Chaque ouvrage et chaque conduite porte l'`id` de sa filière dans `id_filiere`. |
| **Champs obligatoires** | `id`, `id_filiere`, `type`, `nature_plan`, `insee_commune`, `id_ouvrage` pour un contour, et sur la filière `organisme` et `date_dessin`. Si l'un d'eux est vide, QGIS affiche une erreur et n'enregistre pas l'objet. Tous les autres champs peuvent rester vides. |
| **Qui a dessiné** | Sur la filière : le métier dans `dessine_par`, le nom du service ou de l'entreprise dans `organisme` (**obligatoire**). Ne pas écrire le nom du technicien. Si le propriétaire a dessiné lui-même, écrire « Particulier ». |
| **Date du dessin** | **Obligatoire.** Dans `date_dessin`, écrite AAAA-MM-JJ : `2026-12-27`. C'est le jour où le schéma a été dessiné, pas celui de l'envoi. |
| **Schéma repris par un autre** | La filière garde l'organisme et la date du premier dessin. L'ouvrage ou la conduite ajouté ou modifié prend l'organisme et la date de celui qui l'a changé. Le reste garde les siens. Sur un ouvrage ou une conduite, ces deux champs peuvent rester vides : ce sont alors ceux de la filière. |
| **Filière à l'étude** | Mettre `etat_service` = `projete` sur chaque ouvrage et chaque conduite, et laisser `constat` vide : il n'y a encore rien à voir. |
| **Valeur inconnue** | Laisser le champ vide. Ne pas écrire 0 ni « inconnu », sauf si la liste le prévoit. |
| **Précision** | Pour un `schema_indicatif`, laisser `precision_xy` et `precision_z` vides. Elles servent aux plans de récolement. |
| **Sens de l'eau** | Dessiner la conduite de l'amont vers l'aval, puis choisir `sens` = `trace`. `id_debut` est l'ouvrage amont, `id_fin` l'ouvrage aval. |
| **Textes libres** | Aucun nom, aucune adresse, aucun téléphone dans `commentaire`. |

> [!NOTE]
> Le GeoPackage ne vérifie pas tout. Les listes déroulantes de QGIS guident la saisie, mais le fichier accepte un code inconnu écrit par un autre logiciel. Il ne vérifie pas non plus que `id_filiere`, `id_debut` et `id_fin` désignent des objets présents, ni que chaque objet a une position. Les outils de conversion et le schéma XSD font ces contrôles.

### Saisir une filière

1. Copiez `flash_anc_modele.gpkg` et ouvrez la copie dans QGIS.
2. Créez le point de la filière dans `anc_filiere`. Donnez-lui un `id` avec l'expression `uuid('WithoutBraces')`.
3. Placez les ouvrages, chacun dans sa table. Choisissez le type dans la liste : l'icône s'affiche.
4. Tracez les conduites d'un ouvrage à l'autre, dans le sens de l'eau.
5. Recopiez l'`id` de la filière dans `id_filiere`, et les `id` des deux ouvrages dans `id_debut` et `id_fin`.

### Tous les champs, table par table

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
| `materiau` | texte |  | `materiau` | Matériau |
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

### Toutes les listes de valeurs

Les listes des types sont dans [Les codes et les icônes](#les-codes-et-les-icônes).

<!-- AUTO:VALEURS -->
| Liste | Valeurs |
|---|---|
| `nature_plan` | `schema_indicatif` (Schéma indicatif), `recolement` (Plan de récolement) |
| `dessine_par` | `bureau_etudes` (Bureau d'études), `prestataire` (Prestataire), `spanc` (SPANC), `autre` (Autre) |
| `constat` | `vu` (Vu sur place), `suppose` (Supposé) |
| `etat_service` | `projete` (Projeté), `en_service` (En service), `abandon` (Hors service) |
| `type_reseau` | `assaeu` (Eaux usées), `assaep` (Eaux pluviales), `assaru` (Mixte) |
| `materiau` | `beton` (Béton), `pe` (Polyéthylène), `prv` (Polyester (PRV)), `mac` (Maçonné), `inc` (Inconnu) |
| `mode_circulation` | `gravitaire` (Gravitaire), `refoulement` (Refoulement) |
| `sens` | `trace` (Dans le sens du tracé), `inconnu` (Inconnu) |
| `milieu` | `fosse` (Fossé), `cours_eau` (Cours d'eau), `reseau_pluvial` (Réseau pluvial), `sol` (Sol (infiltration)), `autre` (Autre) |
| `eau_consommation` | `oui` (Oui), `non` (Non) |
| `precision` | `A` (Classe A), `B` (Classe B), `C` (Classe C) |
<!-- FIN:VALEURS -->

## Le GML d'échange

Le GML est le **fichier d'échange**. Il passe d'un logiciel à l'autre. Un schéma, [`flash_anc.xsd`](telechargement/flash_anc.xsd), permet au logiciel qui le reçoit de le contrôler avant de l'importer.

| | GeoPackage | GML |
|---|---|---|
| **Usage** | Travailler | Échanger |
| **Icônes et formulaires** | Oui | Non |
| **Contrôle par un schéma** | Non | Oui |
| **Parcelle** | Facultative | Jamais |

### Ce qui est transmis, et ce qui ne l'est pas

| Transmis | Jamais transmis |
|---|---|
| Les filières, leur commune et le métier de celui qui a dessiné | La parcelle |
| Les ouvrages, leur type et leurs caractéristiques. La maison, les puits et les arbres dessinés autour | Les noms, adresses et téléphones |
| Les conduites et leurs liens | Les rapports de contrôle, avis, conformités et dates de visite |
| Les contours, s'ils existent | Les photos et les documents |
| La rotation et la taille des icônes, si elles sont renseignées | Les factures et les redevances |

**Le GML décrit l'installation, pas son contrôle.** Le modèle n'a aucun champ pour un rapport, un avis ou une personne.

> [!WARNING]
> Un GML n'est pas anonyme : ses coordonnées situent l'installation. Le champ `commentaire` est transmis tel quel. Relisez-le avant l'envoi.

### La structure du fichier

Un fichier GML contient un bloc de métadonnées, puis un bloc par objet. Voici un fichier complet et valide, avec une filière et une fosse :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<gml:FeatureCollection gml:id="Flash-ANC"
    xmlns:gml="http://www.opengis.net/gml/3.2"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    xmlns:anc="https://github.com/Cartoyoyo/Flash-ANC/gml/0.3">

  <gml:featureMember>
    <anc:Metadonnees gml:id="Metadonnees">
      <anc:DateCreation>2026-12-27</anc:DateCreation>
      <anc:Producteur>Exemple fictif</anc:Producteur>
      <anc:VersionModele>0.3</anc:VersionModele>
      <anc:SRS>EPSG:2154</anc:SRS>
    </anc:Metadonnees>
  </gml:featureMember>

  <gml:featureMember>
    <anc:Filiere gml:id="id-filiere">
      <anc:Numero>EX-1</anc:Numero>
      <anc:NaturePlan>schema_indicatif</anc:NaturePlan>
      <anc:DessinePar>spanc</anc:DessinePar>
      <anc:Organisme>SPANC fictif</anc:Organisme>
      <anc:DateDessin>2026-03-10</anc:DateDessin>
      <anc:CodeInsee>00000</anc:CodeInsee>
      <anc:CapaciteEH>5</anc:CapaciteEH>
      <anc:Geometrie>
        <gml:Point gml:id="id-filiere.geom" srsName="EPSG:2154" srsDimension="2">
          <gml:pos>699996.0 6600000.0</gml:pos>
        </gml:Point>
      </anc:Geometrie>
    </anc:Filiere>
  </gml:featureMember>

  <gml:featureMember>
    <anc:Pretraitement gml:id="id-fosse">
      <anc:filiere xlink:href="#id-filiere"/>
      <anc:Type>fosse_toutes_eaux</anc:Type>
      <anc:Constat>vu</anc:Constat>
      <anc:Statut>en_service</anc:Statut>
      <anc:Materiau>pe</anc:Materiau>
      <anc:Volume uom="m3">3.0</anc:Volume>
      <anc:AnneePose>2012</anc:AnneePose>
      <anc:Geometrie>
        <gml:Point gml:id="id-fosse.geom" srsName="EPSG:2154" srsDimension="2">
          <gml:pos>700006.0 6600000.0</gml:pos>
        </gml:Point>
      </anc:Geometrie>
    </anc:Pretraitement>
  </gml:featureMember>
</gml:FeatureCollection>
```

Les identifiants sont raccourcis et la commune est fictive.

### Les métadonnées

Elles décrivent **le fichier**, pas les installations.

| Élément | Obligatoire | Contenu |
|---|:---:|---|
| `DateCreation` | oui | Date de création du fichier |
| `Producteur` |  | Service ou logiciel qui a produit le fichier |
| `VersionModele` | oui | Version de Flash-ANC : `0.3` |
| `SRS` | oui | Système de coordonnées : `EPSG:2154` |

### Les règles d'écriture

| Sujet | Règle |
|---|---|
| **Classes** | Une classe par famille, comme les tables du GeoPackage |
| **Identifiants** | `gml:id` = `id` suivi du GUID, car un identifiant XML ne peut pas commencer par un chiffre |
| **Liens** | `xlink:href="#…"` vers le `gml:id` d'un objet du même fichier |
| **Ordre** | Les éléments suivent l'ordre du schéma : les liens, les attributs, puis la géométrie |
| **Champ vide** | L'élément n'est pas écrit |
| **Mesures** | L'unité est toujours donnée, dans `uom` : `m`, `mm`, `m2`, `m3` ou `deg` |
| **Codes** | Les mêmes que dans le GeoPackage |
| **Géométries** | En 2D : point pour un ouvrage, ligne pour une conduite, surface pour un contour |
| **Coordonnées** | En Lambert 93, X puis Y, au millimètre |

### Produire un GML

Avec le Python de QGIS :

```
python-qgis-ltr.bat outils\gpkg_vers_gml.py mes_filieres.gpkg mes_filieres.gml "Mon service"
```

Le GeoPackage est lu sans être modifié. La conversion :

- s'arrête si un ouvrage renvoie à une filière ou à un ouvrage absent ;
- s'arrête si un identifiant est en double ;
- retire les parcelles et affiche leur nombre.

### Relire un GML

L'outil inverse remplit un nouveau GeoPackage, avec les icônes et les listes de choix :

```
python-qgis-ltr.bat outils\gml_vers_gpkg.py mes_filieres.gml mes_filieres.gpkg
```

Il contrôle tout le fichier avant d'écrire : champs obligatoires, codes, nombres, unités, projection, liens et identifiants. S'il trouve une erreur, il affiche la liste complète et ne crée aucun fichier. Il ne remplace jamais un fichier existant.

Un GeoPackage converti en GML, puis relu, redonne les mêmes objets, sauf la parcelle, qui n'est pas transmise. Les coordonnées sont arrondies au millimètre.

### Contrôler un GML avec le schéma

Le schéma XSD est la **grille de contrôle** du GML, comme un formulaire qui refuse l'envoi s'il manque une case obligatoire. Il vérifie la forme du fichier. Il ne dit pas si l'installation est conforme.

Tout outil qui valide un XML avec un schéma XSD convient. Pour que le fichier soit accepté :

| Le schéma vérifie | Il ne vérifie pas |
|---|---|
| Les champs obligatoires | Que les liens mènent à un objet présent |
| Les codes des types et des listes | Que le code INSEE existe |
| Les nombres, les dates et la présence d'une unité | Que l'unité est la bonne |
| L'ordre des éléments | La logique de la filière |
| L'absence d'élément inconnu, dont la parcelle | Le contenu des commentaires |

### Ce que le GML doit à StaR-Elec

Sa structure s'en inspire : un objet par élément, un rattachement au réseau, un contour à part, des mesures avec leur unité. **Deux écarts :**

- **Les conduites.** StaR-Elec relie les ouvrages par les câbles. L'ANC n'en a pas : la canalisation désigne donc directement ses deux ouvrages.
- **Les coordonnées.** Elles sont en deux dimensions, car un schéma indicatif n'a pas d'altitude.

## Le GeoJSON et le CSV

Deux formats plus simples accompagnent le GML. Ils servent à **consulter** les données, sans logiciel de cartographie.

| | GeoJSON | CSV |
|---|---|---|
| **Pour qui** | Une carte sur Internet, un développeur | Un tableur, comme Excel ou LibreOffice |
| **Fichiers** | Un seul, avec tous les objets | Un par table |
| **Coordonnées** | WGS 84, longitude puis latitude, au centimètre près | Lambert 93, dans la colonne `wkt` |
| **Noms des champs** | Ceux du GeoPackage | Ceux du GeoPackage |
| **Table d'origine** | Dans la propriété `table` | Dans le nom du fichier |
| **Nombres** | Point décimal | Virgule décimale, colonnes séparées par un point-virgule |

Avec le Python de QGIS :

```
python-qgis-ltr.bat outils\gpkg_vers_geojson_csv.py mes_filieres.gpkg mes_filieres.geojson
python-qgis-ltr.bat outils\gpkg_vers_geojson_csv.py mes_filieres.gpkg mes_filieres_csv
```

La première ligne crée un fichier GeoJSON. La seconde crée un dossier de fichiers CSV. L'outil ne remplace jamais une sortie existante.

**Dans Excel, attention aux codes INSEE.** Un double-clic sur le CSV transforme `03001` en `3001`. Passez par **Données > À partir d'un fichier texte/CSV** et déclarez la colonne `insee_commune` en texte.

> [!NOTE]
> **Le GML reste le format d'échange.** Lui seul est contrôlé par un schéma et peut être reconverti en GeoPackage. Comme dans le GML, la parcelle n'est jamais transmise, et les coordonnées situent l'installation.

## La table de correspondance

### Des tables aux classes

| Table du GeoPackage | Classe du GML | Classe StaR-Elec qui l'inspire |
|---|---|---|
| `anc_filiere` | `Filiere` | `ReseauUtilite` |
| `anc_regard` | `Regard` | `Regard` |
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

### Des champs aux éléments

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
| `materiau` | `Materiau` | code de la liste `materiau` |  | `Materiau` |
| `diametre_mm` | `Diametre` | nombre, `uom="mm"` |  | `DiametreDuFourreau` |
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

### Des types et des valeurs

Les codes ne changent pas d'un format à l'autre : `fosse_toutes_eaux` s'écrit `fosse_toutes_eaux` dans le GML. La correspondance de chaque type avec les classes de StaR-Elec est dans [Les codes et les icônes](#les-codes-et-les-icônes).

## Les fichiers livrés

| Fichier | Contenu |
|---|---|
| [`telechargement/flash_anc_modele.gpkg`](telechargement/flash_anc_modele.gpkg) | Le modèle vide, à remplir. Les icônes et les listes de choix sont déjà dedans. |
| [`telechargement/flash_anc_exemple.gpkg`](telechargement/flash_anc_exemple.gpkg) | Trois filières entièrement fictives, pour voir le résultat. |
| [`telechargement/flash_anc_demonstration.gpkg`](telechargement/flash_anc_demonstration.gpkg) | Les 30 filières fictives de la section [Exemples de filières](#exemples-de-filières). [Vue d'ensemble en une image](images/demonstration.png). |
| [`telechargement/flash_anc.xsd`](telechargement/flash_anc.xsd) | Le schéma du GML d'échange, version 0.3. |
| [`telechargement/flash_anc_exemple.gml`](telechargement/flash_anc_exemple.gml) | Les trois mêmes filières fictives, en GML. |
| [`outils/gpkg_vers_gml.py`](outils/gpkg_vers_gml.py) | Le convertisseur du GeoPackage vers le GML. |
| [`outils/gml_vers_gpkg.py`](outils/gml_vers_gpkg.py) | L'outil inverse, du GML vers le GeoPackage. |
| [`outils/gpkg_vers_geojson_csv.py`](outils/gpkg_vers_geojson_csv.py) | Le convertisseur du GeoPackage vers le GeoJSON et le CSV. |
| [`telechargement/flash_anc_exemple.geojson`](telechargement/flash_anc_exemple.geojson) | Les trois filières fictives, en GeoJSON. |
| [`telechargement/flash_anc_exemple_csv/`](telechargement/flash_anc_exemple_csv) | Les trois filières fictives, en CSV : un fichier par table. |
| [`icones/`](icones) | 90 icônes SVG, rangées par famille et nommées par leur code. |
| [`icones/catalogue.csv`](icones/catalogue.csv) | La liste des codes : libellé, classe StaR-Elec, taille, points d'entrée et de sortie. |

### Essayer dans QGIS

1. Téléchargez `flash_anc_exemple.gpkg`.
2. Glissez le fichier dans QGIS et ajoutez toutes les couches.
3. Les icônes s'affichent seules : elles sont enregistrées dans le fichier.
4. Pour vos données, faites la même chose avec une copie de `flash_anc_modele.gpkg`.

## Comment le modèle a été construit

**1. Partir du terrain.** Le point de départ est le modèle de **Septik ANC**, un logiciel conçu pour les services d'assainissement non collectif (SPANC). Il range les ouvrages par familles, les relie à une filière et les dessine sur la photo aérienne.

**2. Comparer avec les standards.** Chaque type de Septik a été comparé à StaR-Eau, puis à StaR-Elec :

| Sur 101 types | Correspondance directe | Partielle ou par analogie | Propre à l'ANC | Autre standard |
|---|:---:|:---:|:---:|:---:|
| **StaR-Eau** | 13 | 15 | 71 | 2 |
| **StaR-Elec** | 8 | 67 | 26 | 0 |

**3. Prendre le meilleur de chacun.**

| Source | Ce que Flash-ANC reprend |
|---|---|
| **Septik ANC** | Les types d'ouvrages et les familles |
| **StaR-Elec** | L'organisation : ouvrage en point, rattachement à un réseau, contour et précision facultatifs |
| **StaR-Eau** | Les mots des réseaux : `assaeu`, `assaep`, matériaux, état de service |

StaR-Eau connaît les canalisations et les regards, mais pas la fosse toutes eaux ni le filtre à sable. StaR-Elec ne connaît pas les mots de l'eau, mais sa structure convient à presque tous les ouvrages.

**4. Écarter ce qui ne s'échange pas.** Les contrôles, avis, rapports, photos, factures et personnes restent dans le logiciel de chaque service.

**5. Supprimer les redites.** Septik a 103 types dans ces familles. Deux tailles de tranchées d'épandage (5 × 12 m et 6 × 11 m) sont regroupées sous `tranchees_epandage`, car les dimensions ont leurs champs.

## Limites de la version 0.3

- **Compatible ne veut pas dire conforme.** Flash-ANC s'inspire de StaR-Eau et de StaR-Elec. Un fichier Flash-ANC n'est conforme ni à l'un ni à l'autre, même en GML.
- **Pas de suivi des changements.** Un fichier donne un état complet. Il ne dit pas quels ouvrages ont été ajoutés, modifiés ou supprimés.
- **Pas de données d'étude.** La perméabilité du sol, le dimensionnement et la nappe n'ont pas de champ.
- **Pas encore d'échange direct avec un logiciel métier**, Septik compris. Les outils livrés convertissent le GeoPackage en GML, et inversement.
- **Le numéro de version est dans le GML, pas dans le GeoPackage.**
- **Des termes restent à définir**, surtout pour les anciens ouvrages : `filtre_pra`, `filtre_epurateur`, `filtre_bacterien`, `plateau_absorbant`, `tranchee_filtrante`…
- **La norme NF DTU 64.1 n'a pas été consultée** pour ce travail.
- **Un seul point de vue.** Cette version part de la pratique d'un service. Les bureaux d'études et les prestataires n'ont pas encore été consultés.

## Ouvrir le débat

Ces questions n'ont pas de bonne réponse écrite d'avance. Elles attendent l'avis de ceux qui échangent.

**Pour les bureaux d'études**

1. L'état « projeté » suffit-il, ou faut-il suivre toutes les étapes : étude, travaux, mise en service ?
2. Quelles données de l'étude doivent voyager avec le schéma, et lesquelles doivent rester dans le rapport ?
3. Le GeoPackage convient-il, ou faut-il aussi un export DXF ou DWG ?

**Pour les prestataires**

4. Quels champs pouvez-vous vraiment remplir sur le terrain ?
5. Un schéma indicatif suffit-il, ou relevez-vous déjà les ouvrages au GPS ?
6. Comment signaler un ouvrage introuvable, supprimé ou remplacé ?

**Pour les SPANC**

7. Quels types d'ouvrages manquent dans votre département ?
8. Quels champs devraient être obligatoires pour accepter un fichier ?
9. Votre logiciel sait-il importer un GML ou un GeoPackage ?

**Pour les éditeurs de logiciels**

10. Le schéma XSD est-il assez clair pour écrire un import et un export ?
11. Le GeoJSON et le CSV sont fournis pour consulter. Faut-il aussi pouvoir les relire, pour importer ?

**Pour tous**

12. Les codes et les icônes se comprennent-ils sans explication ?
13. Le contour des ouvrages doit-il rester facultatif ?
14. Qui devrait porter ce format à l'avenir : un groupe de travail, une association, le CNIG ?

### Comment participer

- Ouvrez une [discussion dans les « Issues »](https://github.com/Cartoyoyo/Flash-ANC/issues), avec le numéro de la question.
- Essayez le modèle sur une filière fictive et dites ce qui bloque.
- Proposez un type manquant : son nom, son rôle et un croquis vu de dessus.

> [!WARNING]
> Ne publiez jamais une vraie installation dans une discussion : ni plan, ni adresse, ni coordonnées, ni parcelle. Utilisez un exemple inventé.

## Les versions

| Version | Date | Contenu |
|---|---|---|
| **0.3** | 27/12/2026 | La filière, chaque ouvrage et chaque conduite disent quel organisme les a dessinés et à quelle date : champs `organisme` et `date_dessin`, obligatoires sur la filière. Les fichiers 0.1 et 0.2 restent lisibles ; il faut alors compléter ces deux champs avant de renvoyer la filière. |
| **0.2** | 27/12/2026 | Ajout de ce qui entoure l'installation : table `anc_environnement`, 23 types (maison, puits, source, arbre…), champ `eau_consommation`. Le format compte 101 types et 90 icônes. Les fichiers 0.1 restent lisibles. |
| **0.1** | 27/12/2026 | Première proposition : 78 types, 67 icônes, GeoPackage modèle, schéma GML, convertisseurs dans les deux sens, sorties GeoJSON et CSV |

Tant que la version commence par 0, **tout peut changer**, y compris les codes. Chaque version du GML a sa propre adresse (`…/gml/0.3`) : un logiciel sait donc toujours quelle version il lit.

## Glossaire

| Terme | Sens |
|---|---|
| **ANC** | Assainissement non collectif : une installation qui traite les eaux usées d'un immeuble non raccordé au réseau public |
| **Filière** | L'ensemble des ouvrages d'une installation, du premier regard jusqu'au rejet ou à l'infiltration |
| **SPANC** | Service public d'assainissement non collectif |
| **BE** | Bureau d'études |
| **Prestataire** | Entreprise qui intervient sur l'installation : contrôle pour le compte du SPANC, entretien, vidange ou travaux |
| **FTE** | Fosse toutes eaux |
| **EH** | Équivalent-habitant, l'unité de capacité d'une installation |
| **GeoPackage** | Fichier de données géographiques, lisible par QGIS (`.gpkg`) |
| **GML** | Format d'échange géographique, écrit en XML |
| **GeoJSON** | Format géographique simple, courant sur Internet |
| **CSV** | Tableau en texte, lisible par un tableur |
| **WKT** | Façon d'écrire une géométrie en texte, par exemple `POINT (700000 6600000)` |
| **XSD** | Schéma qui décrit ce qu'un fichier XML doit contenir |
| **GUID** | Identifiant unique, créé par l'ordinateur |
| **Récolement** | Plan relevé après les travaux, avec des positions mesurées |
| **Lambert 93** | Système de coordonnées officiel de la France métropolitaine (EPSG:2154) |
| **CNIG** | Conseil national de l'information géolocalisée |
| **StaR-Eau, StaR-Elec, StaR-DT** | Géostandards existants pour l'eau, l'électricité et les déclarations de travaux |

## Sources

- [StaR-Eau](https://github.com/cnigfr/StaR-Eau), géostandard v2024, Astee et CNIG, Licence Ouverte Etalab 2.0
- [StaR-Elec](https://cnig.gouv.fr/IMG/pdf/cnig_star-elec_v1_02.pdf), géostandard v1.02 du 24/11/2022, CNIG
- [StaR-DT](https://github.com/cnigfr/StaR-DT), CNIG

## Licence

Flash-ANC est publié sous [**Licence Ouverte Etalab 2.0**](LICENSE.md). Vous pouvez le copier, le modifier et l'utiliser, même dans un produit payant, à condition de citer la source :

> Flash-ANC, version 0.3, Yoan Laloux, 27/12/2026

La licence couvre tout le dépôt : le modèle, les codes, les icônes, les exemples et les outils.

## Auteur

<div align="center">

**Yoan Laloux**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ylaloux-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ylaloux/)
[![GitHub](https://img.shields.io/badge/GitHub-Cartoyoyo-black?logo=github)](https://github.com/Cartoyoyo)

</div>
