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

Notation UML. `[1]` : obligatoire ; `[0..1]` : facultatif ; `0..n` : autant que voulu. `ObjetPlace` n'existe pas dans les fichiers : il regroupe les champs communs aux objets placés par un point. Dans le GeoPackage, chaque classe est une table `anc_…`.

[Version A3 à imprimer](modele_conceptuel.pdf)

<!-- AUTO:MCD -->
### 1. Vue d'ensemble

Les classes et leurs liens. `Metadonnees` existe une fois par fichier GML. Les 7 sortes d'`ObjetPlace` sont dans la vue 2.

```mermaid
classDiagram
    direction LR
    Metadonnees "1" ..> "0..n" Filiere : décrit le fichier
    Filiere "1" *-- "0..n" ObjetPlace : contient
    Filiere "1" *-- "0..n" Canalisation : contient
    Canalisation "0..n" --> "0..1" ObjetPlace : début
    Canalisation "0..n" --> "0..1" ObjetPlace : fin
    ObjetPlace "1" *-- "0..n" Contour : emprise
```

Chaque trait est porté par un champ, qui contient l'`id` de l'objet visé.

| Trait | Champ | Porté par | Désigne | Obligatoire |
|---|---|---|---|:---:|
| contient | `id_filiere` | chaque ouvrage, chaque conduite | une `Filiere` | oui |
| début | `id_debut` | `Canalisation` | un `ObjetPlace` | non |
| fin | `id_fin` | `Canalisation` | un `ObjetPlace` | non |
| emprise | `id_ouvrage` | `Contour` | un `ObjetPlace` | oui |

### 2. Les classes et leurs attributs

**La filière et le fichier**

`Metadonnees` est un élément du GML. Le GeoPackage garde le nom du modèle et sa version dans la table `anc_metadonnees`.

```mermaid
classDiagram
    direction LR
    class Filiere {
        id : identifiant [1]
        numero : texte [0..1]
        nature_plan : NaturePlan [1]
        dessine_par : DessinePar [0..1]
        organisme : texte [1]
        date_dessin : date [1]
        insee_commune : texte [1]
        idu : texte [0..1] jamais transmis
        capacite_eh : entier en EH [0..1]
        commentaire : texte [0..1]
        géométrie : point [1]
    }
    class Metadonnees {
        DateCreation : date [1]
        Producteur : texte [0..1]
        VersionModele : texte [1]
        SRS : texte [1]
    }
```

**Les objets placés par un point** : les champs communs d'abord, puis les champs propres à chaque classe.

```mermaid
classDiagram
    direction LR
    class ObjetPlace {
        <<abstraite>>
        id : identifiant [1]
        type : liste de la classe [1]
        constat : Constat [0..1]
        etat_service : EtatService [0..1]
        organisme : texte [0..1]
        date_dessin : date [0..1]
        rotation : décimal en degrés [0..1]
        taille_m : décimal [0..1]
        precision_xy : Precision [0..1]
        precision_z : Precision [0..1]
        commentaire : texte [0..1]
        géométrie : point [1]
    }
    class Regard {
        type : TypeRegard [1]
        type_reseau : TypeReseau [0..1]
        volume_m3 : décimal [0..1]
    }
    class Evacuation {
        type : TypeEvacuation [1]
        milieu : Milieu [0..1]
        surface_m2 : décimal [0..1]
        nb_tranchees : entier [0..1]
    }
    class Ventilation {
        type : TypeVentilation [1]
    }
    class Pretraitement {
        type : TypePretraitement [1]
        volume_m3 : décimal [0..1]
        materiau : Materiau [0..1]
        annee_pose : entier [0..1]
    }
    class Traitement {
        type : TypeTraitement [1]
        surface_m2 : décimal [0..1]
        longueur_m : décimal [0..1]
        largeur_m : décimal [0..1]
        nb_tranchees : entier [0..1]
        tranchee_long_m : décimal [0..1]
        tranchee_larg_m : décimal [0..1]
        annee_pose : entier [0..1]
    }
    class DispositifAgree {
        type : TypeDispositifAgree [1]
        fabricant : texte [0..1]
        modele : texte [0..1]
        num_agrement : texte [0..1]
        capacite_eh : entier en EH [0..1]
        annee_pose : entier [0..1]
    }
    class Environnement {
        type : TypeEnvironnement [1]
        eau_consommation : EauConsommation [0..1]
    }
    ObjetPlace <|-- Regard
    ObjetPlace <|-- Evacuation
    ObjetPlace <|-- Ventilation
    ObjetPlace <|-- Pretraitement
    ObjetPlace <|-- Traitement
    ObjetPlace <|-- DispositifAgree
    ObjetPlace <|-- Environnement
```

**Les conduites et les contours** : `Contour` est la table `anc_contour`, et l'élément `GeometrieSupplementaire` du GML.

```mermaid
classDiagram
    direction LR
    class Canalisation {
        id : identifiant [1]
        type : TypeCanalisation [1]
        constat : Constat [0..1]
        etat_service : EtatService [0..1]
        organisme : texte [0..1]
        date_dessin : date [0..1]
        type_reseau : TypeReseau [0..1]
        sens : Sens [0..1]
        materiau : MateriauConduite [0..1]
        diametre_mm : entier [0..1]
        mode_circulation : ModeCirculation [0..1]
        fil_eau_amont : décimal en m [0..1]
        fil_eau_aval : décimal en m [0..1]
        precision_xy : Precision [0..1]
        precision_z : Precision [0..1]
        commentaire : texte [0..1]
        géométrie : ligne [1]
    }
    class Contour {
        id : identifiant [1]
        commentaire : texte [0..1]
        géométrie : surface [1]
    }
```

### 3. Les listes de valeurs

Un attribut dont le type est une liste contient l'un de ces codes. Dans le GeoPackage, la table `anc_liste_valeurs` les contient tous : le fichier s'explique tout seul.

| Liste | Codes | Employée par |
|---|---|---|
| `Constat` | `vu`, `suppose` | Canalisation, Regard, Evacuation, Ventilation, Pretraitement, Traitement, DispositifAgree, Environnement |
| `DessinePar` | `spanc`, `delegataire`, `bureau_etudes`, `maitre_oeuvre`, `constructeur`, `installateur`, `fabricant`, `entretien`, `geometre`, `collectivite`, `particulier`, `prestataire`, `autre` | Filiere |
| `EauConsommation` | `oui`, `non` | Environnement |
| `EtatService` | `projete`, `en_service`, `abandon` | Canalisation, Regard, Evacuation, Ventilation, Pretraitement, Traitement, DispositifAgree, Environnement |
| `Materiau` | `beton`, `pe`, `prv`, `mac`, `inc` | Pretraitement |
| `MateriauConduite` | `pvc`, `pvc_annele`, `pe`, `pp`, `fonte`, `acier`, `gres`, `terre_cuite`, `beton`, `fibrociment`, `inc` | Canalisation |
| `Milieu` | `fosse`, `cours_eau`, `reseau_pluvial`, `sol`, `autre` | Evacuation |
| `ModeCirculation` | `gravitaire`, `refoulement` | Canalisation |
| `NaturePlan` | `schema_indicatif`, `recolement` | Filiere |
| `Precision` | `A`, `B`, `C` | Canalisation, Regard, Evacuation, Ventilation, Pretraitement, Traitement, DispositifAgree, Environnement |
| `Sens` | `trace`, `inconnu` | Canalisation |
| `TypeReseau` | `assaeu`, `assaep`, `assaru` | Canalisation, Regard |
| `TypeCanalisation` | 11 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Canalisation |
| `TypeDispositifAgree` | 4 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | DispositifAgree |
| `TypeEnvironnement` | 23 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Environnement |
| `TypeEvacuation` | 9 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Evacuation |
| `TypePretraitement` | 15 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Pretraitement |
| `TypeRegard` | 16 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Regard |
| `TypeTraitement` | 20 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Traitement |
| `TypeVentilation` | 3 types : [voir le dictionnaire](dictionnaire.md#les-codes-et-les-icônes) | Ventilation |

### 4. Les règles topologiques

Comment les objets se relient dans l'espace. « Contrôlé » dit si un outil refuse le fichier quand la règle n'est pas suivie.

| N° | Règle | Contrôlé |
|---|---|:---:|
| T1 | `id_filiere` désigne une filière du fichier | **oui** |
| T2 | `id_debut` et `id_fin` désignent un ouvrage ou un objet d'`anc_environnement`, jamais une conduite, une filière ni un contour | **oui** |
| T3 | `id_ouvrage` d'un contour désigne un objet entouré, présent dans le fichier | **oui** |
| T4 | Un ouvrage est un point, une conduite une ligne d'au moins deux sommets, un contour un polygone fermé | **oui** |
| T5 | Les positions sont en Lambert 93, en France métropolitaine | **oui** |
| T6 | La conduite est dessinée de l'amont vers l'aval quand `sens` = `trace` | non |
| T7 | Une conduite qui se branche sur une autre finit sur un sommet de celle-ci (piquage). Aucun champ ne les relie | non |
| T8 | Les bouts d'une conduite reliée finissent sur les points d'accroche | non |

Les outils **avertissent** sans refuser quand une conduite relie deux filières, part de l'objet qu'elle rejoint ou a une longueur nulle, et quand un contour se croise.

**Les points d'accroche**

`id_debut` et `id_fin` disent **ce que** relie une conduite. Les points d'accroche disent **où la dessiner**. C'est une règle de dessin : un bout placé ailleurs n'est pas refusé, et le lien fait foi.

| Conduite | Où finit un bout relié |
|---|---|
| Canalisations d'eau, gaine d'alimentation | Sur une entrée ou une sortie de l'objet |
| Ventilation, gaine électrique | Sur une entrée ou une sortie, ou n'importe où sur le bord du dessin |

Un ouvrage de ventilation et une descente de toiture n'ont qu'un point, au centre : toute conduite y finit.

Les entrées et sorties de chaque symbole sont dans [`symbologie/catalogue.csv`](../symbologie/catalogue.csv), colonne `entrees_sorties`. Exemple : `E:6.0,50.0 S:94.0,50.0`.

- **La lettre** : `E` pour une entrée, `S` pour une sortie, `R` pour un autre raccordement d'un regard.
- **Les deux nombres** : la position sur un carré de 100 de côté. `0,0` est en haut à gauche, `50,50` au centre, et le second nombre descend.
- **La taille** : le côté du carré mesure `taille_m` mètres. Si le champ est vide, prendre la colonne `taille_m` du catalogue.
- **La rotation** : le carré tourne autour de son centre de `rotation` degrés, dans le sens des aiguilles d'une montre.

Un point `S:94.0,50.0` d'un objet de 2 m non tourné est à 0,88 m à droite du centre. Avec une rotation de 90°, il est à 0,88 m au-dessous.
<!-- FIN:MCD -->

### 5. Les autres règles

Colonne « Contrôlé » : « oui », un outil refuse le fichier qui ne suit pas la règle ; « à l'export », l'export GML s'en charge.

| N° | Règle | Contrôlé |
|---|---|:---:|
| R1 | Chaque objet a un identifiant unique, qui ne change jamais ([identifiants](identifiants.md)) | en partie |
| R2 | `insee_commune` compte 5 caractères ; `date_dessin` s'écrit AAAA-MM-JJ | oui |
| R3 | Les nombres sont positifs, sauf la rotation et les fils d'eau (de -1000 à 5000 m) ; l'année de pose va de 1800 à 2100 | oui |
| R4 | Un champ à liste contient un code de sa liste. Un fichier d'une version 1.x plus récente n'est pas refusé pour un code nouveau ([compatibilité](conformite.md)) | oui |
| R5 | La parcelle (`idu`) reste dans le GeoPackage : le GML ne la transmet pas | à l'export |
| R6 | Aucun nom, aucune adresse, aucun téléphone dans un commentaire | non |
| R7 | Sur un ouvrage ou une conduite, `organisme` et `date_dessin` vides valent ceux de la filière | non |

Le détail est dans la [topologie](topologie.md) et les [règles métier](regles_metier.md).

`anc_environnement` décrit ce qui entoure l'installation : la maison, le puits, les arbres. Ce ne sont pas des ouvrages d'assainissement, mais ils aident à lire le plan.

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
