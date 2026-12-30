# Identité visuelle Flash-ANC

<div align="center">

<img src="logos/flash_anc_vertical.svg" alt="Logo Flash-ANC" width="260">

</div>

L'identité visuelle appartient au projet Flash-ANC. Elle est **indépendante des logiciels** qui utilisent le format : un éditeur peut l'afficher sans faire la promotion d'un autre logiciel.

> [!IMPORTANT]
> Le format Flash-ANC est sous Licence Ouverte Etalab 2.0. **Le nom affiché sous forme de logo, les logos et les badges ne le sont pas** : leur usage suit la [charte d'utilisation](CHARTE_UTILISATION.md).

## Contenu

| Dossier ou fichier | Contenu |
|---|---|
| [`logos/`](logos) | Horizontal, vertical, symbole seul, fond sombre, blanc, une seule couleur |
| [`badges/`](badges) | Les quatre niveaux de compatibilité, et contributeur, partenaire, site pilote, utilisateur |
| [`webp/`](webp) | Les mêmes en images WebP, de 32 à 1024 pixels de large |
| [`communication/`](communication) | Bannières GitHub et LinkedIn, signature de courriel, [présentation en PDF](communication/presentation.pdf) |
| [Charte graphique](CHARTE_GRAPHIQUE.md) | Couleurs, polices, règles de dessin |
| [Charte d'utilisation](CHARTE_UTILISATION.md) | Qui peut afficher quoi |

## Les badges

| Badge | Pour |
|---|---|
| <img src="badges/import_1_0.svg" alt="Lecture" height="56"> | Un logiciel qui importe |
| <img src="badges/export_1_0.svg" alt="Écriture" height="56"> | Un logiciel qui exporte |
| <img src="badges/compatible_1_0.svg" alt="Compatible" height="56"> | Un logiciel qui importe et exporte |
| <img src="badges/interoperabilite_verifiee_1_0.svg" alt="Interopérabilité vérifiée" height="56"> | Un logiciel qui a réussi les essais publics |
| <img src="badges/contributeur.svg" alt="Contributeur" height="56"> | Une personne ou un organisme dont une contribution a été retenue |
| <img src="badges/partenaire.svg" alt="Partenaire" height="56"> | Une structure engagée dans le projet |
| <img src="badges/site_pilote.svg" alt="Site pilote" height="56"> | Un SPANC qui expérimente le format |
| <img src="badges/utilisateur.svg" alt="Nous utilisons Flash-ANC" height="56"> | Tout utilisateur du format |

## Afficher un badge

Sur une page GitHub ou un site qui lit le Markdown :

```markdown
[![Compatible Flash-ANC 1.0](https://raw.githubusercontent.com/Cartoyoyo/Flash-ANC/main/identite_visuelle/badges/compatible_1_0.svg)](https://github.com/Cartoyoyo/Flash-ANC)
```

Ailleurs, téléchargez le fichier SVG ou son image WebP, et faites-le pointer vers `https://github.com/Cartoyoyo/Flash-ANC`.

## Refaire les fichiers

Les logos, les badges, les images et la présentation sortent d'un seul script : [`outils/fabrication/fabrique_identite.py`](../outils/fabrication/fabrique_identite.py). Les textes y sont convertis en tracés, avec la police Montserrat (licence OFL).
