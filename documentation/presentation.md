# Présentation

## Pourquoi ce projet

Autour d'une même installation, plusieurs métiers dessinent la même chose. Le bureau d'études dessine la filière qu'il conçoit. Le prestataire dessine celle qu'il contrôle, entretient ou répare. Le SPANC suit toutes celles de son territoire.

Souvent, ce dessin circule en PDF ou sur papier. Celui qui le reçoit doit alors **le redessiner et ressaisir les données**. Et sans langue commune, un même ouvrage peut porter un nom, un code et un symbole différents d'un métier à l'autre.

Les réseaux publics ont leurs standards de données. StaR-Eau décrit l'eau potable, l'assainissement collectif et les eaux pluviales. StaR-Elec décrit les réseaux électriques. StaR-DT sert aux déclarations de travaux. **L'assainissement non collectif n'y est pas.** Nous n'en avons trouvé aucune mention dans le standard StaR-Eau v2024. Notre recherche d'un autre standard de données ANC, courte, n'a rien donné non plus.

Flash-ANC met donc trois choses sur la table :

- **une codification** : un code unique pour chaque type d'ouvrage et de conduite ;
- **un dessin commun** : une icône par ouvrage, un trait par conduite ;
- **deux fichiers principaux** : un GeoPackage pour travailler dans QGIS, et un GML pour échanger entre logiciels. Un GeoJSON et des CSV s'y ajoutent, pour consulter.

**Flash-ANC se place dans la même ligne que StaR-Eau et StaR-Elec** : une description commune, documentée et ouverte, que chacun peut réutiliser. C'est pourquoi il est publié sous [Licence Ouverte Etalab 2.0](../LICENSE.md), comme le dépôt de StaR-Eau. Celui de StaR-Elec est aussi sous une licence ouverte (MIT).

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

Ces échanges sont **visés**, pas encore en service entre logiciels métier : aucun logiciel métier publié ne lit le format à ce jour. L'adoption commence avec [SchémANC](https://github.com/Cartoyoyo/SchemANC), un plugin QGIS qui le lit et l'écrit : voir [Tester le modèle](../README.md#tester-le-modèle).

## Un exemple d'échange

1. Le SPANC envoie au prestataire le GML des installations à visiter.
2. Le prestataire l'ouvre dans QGIS, après conversion en GeoPackage.
3. Sur place, il corrige le schéma : un regard oublié, un épandage mal placé.
4. Sur chaque ouvrage ou conduite qu'il change, il note **son organisme et la date**.
5. Il renvoie un GML. Le SPANC vérifie avec le schéma XSD que le fichier est bien rempli.
6. Le SPANC compare avec ses données, puis décide de ce qu'il garde.

Ainsi, on sait toujours qui a dessiné, et quand. Dans le fichier d'exemple, le « SPANC fictif » a dessiné la filière `EX-1` le 10/03/2026. Une « Entreprise fictive » a ajouté le regard de collecte le 02/06/2026 : ce regard porte son nom et sa date.

## Les fichiers livrés

| Fichier ou dossier | Contenu |
|---|---|
| [`modeles/flash_anc_modele.gpkg`](../modeles/flash_anc_modele.gpkg) | Le modèle vide, à remplir. Les icônes et les listes de choix sont déjà dedans |
| [`exemples/geopackage/flash_anc_exemple.gpkg`](../exemples/geopackage/flash_anc_exemple.gpkg) | Trois filières entièrement fictives |
| [`exemples/geopackage/flash_anc_demonstration.gpkg`](../exemples/geopackage/flash_anc_demonstration.gpkg) | Les 30 filières fictives des [exemples de filières](exemples_de_filieres.md) |
| [`exemples/gml/`](../exemples/gml), [`exemples/geojson/`](../exemples/geojson), [`exemples/csv/`](../exemples/csv) | Les trois mêmes filières en GML, GeoJSON et CSV |
| [`schemas/1.0/`](../schemas/1.0) | Le schéma XSD du GML et les listes de valeurs en CSV |
| [`symbologie/`](../symbologie) | Les icônes SVG, le [catalogue des codes](../symbologie/catalogue.csv) et les styles QGIS |
| [`outils/conversion/`](../outils/conversion) | Les convertisseurs entre GeoPackage, GML, GeoJSON et CSV |
| [`outils/validation/`](../outils/validation) | Le contrôle d'un fichier et le lanceur des essais |
| [`tests/`](../tests/README.md) | Les fichiers d'essai et le résultat attendu |
| [`identite_visuelle/`](../identite_visuelle/README.md) | Logos, badges et chartes |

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
