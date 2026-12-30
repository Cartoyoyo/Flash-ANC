# Modèle conceptuel

Ce que Flash-ANC décrit, et comment les objets se relient.

## Les principes

| Principe | Ce que cela veut dire |
|---|---|
| **La filière est au centre** | Chaque ouvrage et chaque conduite appartient à une filière. |
| **Rester schématique** | Un ouvrage est un point. Son contour est facultatif. |
| **Dire ce que vaut le plan** | Chaque filière indique si c'est un schéma indicatif ou un plan de récolement. |
| **Ne pas inventer de précision** | Un schéma indicatif n'a pas de classe de précision. Une classe laisserait croire à une mesure. |
| **Partir du terrain** | Les types et les familles viennent de Septik ANC, un logiciel pour les SPANC. |
| **Aucune donnée personnelle** | Ni nom, ni adresse, ni téléphone. La parcelle permet de retrouver le propriétaire : facultative dans le GeoPackage, elle n'est **jamais transmise** dans le GML. |

## Le modèle

Diagramme de classes. Le point **•** marque un champ obligatoire. `ObjetPlace` n'existe pas dans les fichiers : il regroupe les champs communs aux objets placés par un point.

<!-- AUTO:MCD -->
```mermaid
classDiagram
    direction TB
    class Filiere {
        texte id •
        texte numero
        texte nature_plan •
        texte dessine_par
        texte organisme •
        date date_dessin •
        texte insee_commune •
        texte idu - jamais transmis
        entier capacite_eh
        texte commentaire
        géométrie point
    }
    class ObjetPlace {
        <<abstraite>>
        texte id •
        texte type •
        texte constat
        texte etat_service
        texte organisme
        date date_dessin
        décimal rotation
        décimal taille_m
        texte precision_xy
        texte precision_z
        texte commentaire
        géométrie point
    }
    class Canalisation {
        texte id •
        texte type •
        texte constat
        texte etat_service
        texte organisme
        date date_dessin
        texte type_reseau
        texte sens
        texte materiau
        entier diametre_mm
        texte mode_circulation
        décimal fil_eau_amont
        décimal fil_eau_aval
        texte precision_xy
        texte precision_z
        texte commentaire
        géométrie ligne
    }
    class GeometrieSupplementaire {
        texte id •
        texte commentaire
        géométrie surface
    }
    Filiere "1" *-- "0..n" ObjetPlace : contient
    Filiere "1" *-- "0..n" Canalisation : contient
    Canalisation "0..n" --> "0..1" ObjetPlace : début
    Canalisation "0..n" --> "0..1" ObjetPlace : fin
    ObjetPlace "1" *-- "0..n" GeometrieSupplementaire : emprise
```

Les sortes d'objets placés, chacune avec ses champs propres :

```mermaid
classDiagram
    direction LR
    class ObjetPlace {
        <<abstraite>>
    }
    class Regard {
        texte type_reseau
        décimal volume_m3
    }
    class Evacuation {
        texte milieu
        décimal surface_m2
        entier nb_tranchees
    }
    class Ventilation {
    }
    class Pretraitement {
        décimal volume_m3
        texte materiau
        entier annee_pose
    }
    class Traitement {
        décimal surface_m2
        décimal longueur_m
        décimal largeur_m
        entier nb_tranchees
        décimal tranchee_long_m
        décimal tranchee_larg_m
        entier annee_pose
    }
    class DispositifAgree {
        texte fabricant
        texte modele
        texte num_agrement
        entier capacite_eh
        entier annee_pose
    }
    class Environnement {
        texte eau_consommation
    }
    ObjetPlace <|-- Regard
    ObjetPlace <|-- Evacuation
    ObjetPlace <|-- Ventilation
    ObjetPlace <|-- Pretraitement
    ObjetPlace <|-- Traitement
    ObjetPlace <|-- DispositifAgree
    ObjetPlace <|-- Environnement
```
<!-- FIN:MCD -->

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
