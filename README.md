<div align="center">

<h1>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="identite_visuelle/logos/flash_anc_fond_sombre.svg">
  <img src="identite_visuelle/logos/flash_anc_horizontal.svg" alt="Flash-ANC" width="560">
</picture>
</h1>

**Modèle géographique standardisé d'échange de données d'assainissement non collectif (ANC) ouvert,<br>entre les bureaux d'études, les prestataires et les SPANC.**

**Modèle 1.0**, outils 1.01 · ouvert aux contributions

![Format](https://img.shields.io/badge/format-1.0-blue)
![Licence](https://img.shields.io/badge/licence-Etalab%202.0-green)
![Statut](https://img.shields.io/badge/statut-ouvert%20aux%20contributions-orange)
![Formats](https://img.shields.io/badge/formats-GeoPackage%20%7C%20GML%20%7C%20GeoJSON%20%7C%20CSV-blue)
![Projection](https://img.shields.io/badge/projection-Lambert%2093-blue)
![Types](https://img.shields.io/badge/types-101-green)

</div>

> [!IMPORTANT]
> **Flash-ANC est une initiative indépendante, ouverte et d'application volontaire.** Elle constitue une proposition de modèle géographique standard métier, destiné à évoluer avec les professionnels de l'ANC. Elle ne bénéficie actuellement d'aucune reconnaissance officielle du CNIG.
>
> Ce dépôt est un espace de travail ouvert à tous les acteurs de l'assainissement non collectif. La version 1.0 constitue une base fonctionnelle, appelée à évoluer selon les besoins exprimés par les utilisateurs qui souhaitent contribuer. Chaque évolution donne lieu à une nouvelle version numérotée.

![Une filière d'exemple, entièrement fictive](documentation/images/exemple.png)

## Le problème

Autour d'une même installation, le bureau d'études, le prestataire et le SPANC dessinent la même chose. Ce dessin circule en PDF ou sur papier : celui qui le reçoit **le redessine et ressaisit les données**. Un même ouvrage porte un nom et un symbole différents d'un métier à l'autre. Les géostandards StaR décrivent les réseaux publics, pas l'assainissement non collectif.

## La solution

- **Une codification** : un code unique par type d'ouvrage et de conduite.
- **Un dessin commun** : une icône par ouvrage, un trait par conduite.
- **Deux fichiers** : un GeoPackage pour travailler dans QGIS, un GML pour échanger entre logiciels. Un GeoJSON et des CSV servent à consulter.

Pour en savoir plus : [présentation](documentation/presentation.md).

## Télécharger

| Fichier | Pour quoi faire |
|---|---|
| **[Modèle GeoPackage](https://github.com/Cartoyoyo/Flash-ANC/raw/main/modeles/flash_anc_modele.gpkg)** | Saisir vos filières dans QGIS |
| **[Schéma GML](schemas/1.0/flash_anc.xsd)** | Contrôler un fichier d'échange |
| **[Exemple GML](exemples/gml/flash_anc_exemple.gml)** | Voir à quoi ressemble un fichier d'échange |
| **[Exemple GeoJSON](exemples/geojson/flash_anc_exemple.geojson)** | Voir les filières d'exemple sur une carte |
| **[Exemple CSV](exemples/csv)** | Ouvrir les données dans un tableur |

Pour tout prendre : bouton « Code », puis « Download ZIP ».

## Tester le modèle

**Sans extension :** glissez [`flash_anc_exemple.gpkg`](exemples/geopackage/flash_anc_exemple.gpkg) dans QGIS et ajoutez toutes les couches. Les icônes s'affichent seules.

**Avec l'implémentation libre :** [**SchémANC**](https://plugins.qgis.org/plugins/SchemANC/) est une extension gratuite et libre (GPL v3) pour QGIS 3.44 et 4, disponible dans le dépôt officiel de QGIS.

**Son rôle :** dessiner le schéma d'une filière directement sur la carte, l'imprimer et le transmettre, sans que le destinataire ait à le redessiner. Il s'adresse aux SPANC, aux bureaux d'études, aux constructeurs et aux installateurs. Vous posez des ouvrages dessinés vus de dessus, vous les reliez par des conduites, et SchémANC enregistre le tout dans le modèle Flash-ANC.

Pour l'essayer :

1. Dans QGIS, ouvrez *Extensions → Installer/Gérer les extensions*, cherchez **SchémANC** et installez-le.
2. Dans un projet vide, cliquez l'icône SchémANC, puis **Créer un fichier**.
3. Cliquez **Importer** et choisissez [`flash_anc_exemple.gml`](exemples/gml/flash_anc_exemple.gml) : les trois filières fictives arrivent sur la carte. Vous pouvez aussi en dessiner une avec **Filière**, **Ouvrage** et **Conduite**.
4. Cliquez **Imprimer le plan** pour le PDF, ou **Exporter** pour le GML ou le GeoPackage.

## Les logiciels compatibles

| Logiciel | Ce qu'il fait avec Flash-ANC | Disponibilité |
|---|---|---|
| [**SchémANC**](https://github.com/Cartoyoyo/SchemANC), plugin gratuit pour QGIS 3.44 et 4 (licence GPL v3) | Dessine une filière avec les icônes du format, lit le GML et le GeoPackage, écrit le GML et le GeoPackage, imprime le plan en PDF | Dans les extensions de QGIS (1.0) et sur GitHub (1.01) |

Les niveaux (lecture, écriture, compatible, interopérabilité vérifiée) et leurs badges sont dans [l'identité visuelle](identite_visuelle/README.md).

SchémANC est l'implémentation libre du modèle. Il a le même auteur, mais le modèle ne dépend pas de lui. Votre logiciel lit ou écrit le format ? Signalez-le dans les [« Issues »](https://github.com/Cartoyoyo/Flash-ANC/issues) pour l'ajouter ici.

## Statut du projet

**Modèle 1.0, outils 1.01.** C'est une proposition, ouverte à la discussion. Les échanges entre logiciels de différents éditeurs restent à éprouver, et l'avis des bureaux d'études et des prestataires reste à recueillir. Voir les [limites](ROADMAP.md#limites-de-la-version-10) et le [journal des changements](CHANGELOG.md).

## Documentation

| Pour | Lire |
|---|---|
| Un SPANC | [Guide du SPANC](documentation/guide_spanc.md) |
| Un bureau d'études | [Guide du bureau d'études](documentation/guide_bureau_etudes.md) |
| Un prestataire | [Guide du prestataire](documentation/guide_prestataire.md) |
| Un éditeur de logiciel | [Guide de l'éditeur](documentation/guide_editeur.md) |

**Spécification :** [modèle conceptuel](specification/modele_conceptuel.md) ([PDF A3](specification/modele_conceptuel.pdf)) · [dictionnaire](specification/dictionnaire.md) · [règles métier](specification/regles_metier.md) · [topologie](specification/topologie.md) · [identifiants](specification/identifiants.md) · [conformité et versions](specification/conformite.md) · [confidentialité](specification/confidentialite.md) · [GeoPackage](specification/format_geopackage.md) · [GML](specification/format_gml.md)

Chaque règle a un niveau : **DOIT** pour une obligation, **DEVRAIT** pour une recommandation.

**Aussi :** [exemples de filières](documentation/exemples_de_filieres.md) · [glossaire et sources](documentation/glossaire.md) · [logos et badges](identite_visuelle/README.md)

## Contribuer

Ce dépôt est ouvert à tous les acteurs de l'ANC : voir [Contribuer](CONTRIBUTING.md) et [Gouvernance](GOVERNANCE.md).

> [!WARNING]
> Ne publiez jamais une vraie installation : ni plan, ni adresse, ni coordonnées, ni parcelle.

## Licence

Flash-ANC est publié sous [**Licence Ouverte Etalab 2.0**](LICENSE.md). Vous pouvez le copier, le modifier et l'utiliser, même dans un produit payant, à condition de citer la source :

> Flash-ANC, version 1.0 du 27/12/2026, https://github.com/Cartoyoyo/Flash-ANC, Licence Ouverte Etalab 2.0

La licence couvre tout le dépôt : le modèle, les codes, les icônes, les exemples, les outils, les documents, le logo et les badges. Ce que veut dire chaque badge est écrit dans la [charte d'utilisation](identite_visuelle/CHARTE_UTILISATION.md).

## Auteur

<div align="center">

**Yoan Laloux**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ylaloux-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ylaloux/)
[![GitHub](https://img.shields.io/badge/GitHub-Cartoyoyo-black?logo=github)](https://github.com/Cartoyoyo)

</div>
