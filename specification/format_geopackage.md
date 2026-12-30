# Le GeoPackage

Le GeoPackage est le **fichier de travail**. Un seul fichier contient les tables, les listes de valeurs, les icônes et les formulaires. On l'ouvre dans QGIS, sans installer de logiciel ni de serveur.

## Ce qu'il contient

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
| `anc_liste_valeurs` | aucune | Tous les codes, avec leur libellé et leur icône (la colonne technique `classe_star_elec` est gardée pour la compatibilité) |
| `layer_styles` | aucune | Les styles de QGIS : icônes, traits et listes déroulantes |

## Les règles

La saisie et les obligations sont dans les [règles métier](regles_metier.md).

## Saisir une filière

Les formulaires de QGIS sont en français. QGIS remplit seul chaque identifiant : on peut le copier, pas le changer.

1. Copiez `flash_anc_modele.gpkg`, puis ouvrez la copie dans QGIS avec toutes les couches.
2. Créez le point de la filière dans `anc_filiere`. Remplissez l'organisme qui a dessiné, la date du dessin, le code INSEE de la commune et la nature du plan. QGIS propose la date du jour et « Schéma indicatif » : corrigez-les si besoin.
3. Copiez l'identifiant de la filière, depuis sa table attributaire.
4. Placez les ouvrages, chacun dans sa table. Collez l'identifiant de la filière et choisissez le type : l'icône s'affiche. Dans chaque table, QGIS repropose ensuite cet identifiant. Pour une autre filière, collez le nouveau.
5. Tracez les conduites dans le sens de l'eau. Collez l'identifiant de la filière et choisissez le type.
6. Pour relier une conduite, copiez l'identifiant de l'ouvrage de départ et collez-le dans son champ. Faites de même pour l'ouvrage d'arrivée.

Un logiciel compatible, comme le plugin [SchémANC](../README.md#les-logiciels-compatibles), remplit ces liens tout seul, sans copier d'identifiants.

## Les champs et les listes de valeurs

Le [dictionnaire](dictionnaire.md) décrit [tous les champs, table par table](dictionnaire.md#tous-les-champs-table-par-table), et [toutes les listes de valeurs](dictionnaire.md#toutes-les-listes-de-valeurs).
