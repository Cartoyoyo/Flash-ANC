# Modèle conceptuel

Ce que Flash-ANC décrit, et comment les objets se relient.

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
    P & T & A & E & N & R & V -.-> K["<b>anc_contour</b><br>emprise, facultative"]
```

- **`id_filiere`** rattache chaque ouvrage à sa filière.
- **`id_debut` et `id_fin`** disent quels ouvrages une canalisation relie. On peut ainsi suivre l'eau, de la maison jusqu'au rejet. Ces liens désignent un ouvrage, ou un objet d'`anc_environnement` comme la maison. Ils ne désignent jamais une conduite.
- **`anc_contour`** donne l'emprise réelle d'un ouvrage, quand on la connaît.
- **`anc_environnement`** décrit ce qui entoure l'installation : la maison, le puits, les arbres. Ce ne sont pas des ouvrages d'assainissement, mais ils aident à lire le plan. Pour un puits ou une source, `eau_consommation` dit si l'eau est bue.
- **`anc_liste_valeurs`** contient tous les codes. Le fichier s'explique donc tout seul.

## Exemple de lecture

Dans la filière `EX-1` du fichier d'exemple, le chemin principal de l'eau se lit ainsi. La filière contient aussi un bac à graisse avant le regard de visite, une ventilation, un puits et un arbre.

| Étape | Table | Code |
|---|---|---|
| Regard de visite | `anc_regard` | `visite` |
| Fosse toutes eaux de 3 m³ | `anc_pretraitement` | `fosse_toutes_eaux` |
| Regard de répartition | `anc_regard` | `repartition` |
| Filtre à sable vertical drainé de 25 m² | `anc_traitement` | `filtre_sable_vertical_draine` |
| Regard de collecte | `anc_regard` | `collecte` |
| Rejet au fossé | `anc_evacuation` | `rejet`, avec `milieu` = `fosse` |
