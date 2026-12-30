# Conformité, compatibilité et versions

Dans cette page, **DOIT** et **NE DOIT PAS** marquent une obligation ; **DEVRAIT**, une recommandation ; **PEUT**, une liberté.

## Fichier conforme

- Un **GML** conforme est validé par le XSD de sa version **et** accepté par `outils/conversion/gml_vers_gpkg.py`. L'outil contrôle en plus ce qu'un XSD ne sait pas dire : les liens et leur cible, les contours, la projection, les positions.
- Un **GeoPackage** conforme est accepté par `outils/conversion/gpkg_vers_gml.py`.
- [`outils/validation/valider.py`](../outils/validation/valider.py) fait ces contrôles. Les cas attendus sont dans [`tests/`](../tests/README.md).

## Compatibilité entre versions

Ces quatre règles valent pour toute évolution du format.

1. **Une version `1.x` ajoute seulement** des classes, des champs facultatifs ou des codes. Elle NE DOIT PAS retirer, renommer, rendre obligatoire, ni changer le sens de ce qui existe. La liste `nature_plan`, obligatoire sur la filière, est **figée jusqu'à la version 2.0**.
2. **Un lecteur NE DOIT PAS refuser un fichier `1.x`** parce qu'il est plus récent que lui, même si le XSD qu'il connaît ne le valide pas. Il DOIT lire ce qu'il connaît, signaler le reste et ne rien supprimer à cause de ce qu'il ne connaît pas.
3. **Avant de publier une version du format**, un essai automatique la fait lire par toutes les versions publiées à partir de SchémANC 1.01. Un seul refus bloque la publication.
4. **Seule une version `2.0` peut casser la compatibilité.** Le SchémANC qui la lit est publié avant elle.

| Dans un fichier plus récent | Le lecteur |
|---|---|
| Classe, champ ou lien inconnu | L'ignore |
| Code inconnu dans un champ facultatif | Ignore la valeur |
| Code inconnu obligatoire sur un objet, comme son type | Ignore l'objet et son contour |

Ce qu'un lecteur ignore manque dans le fichier qu'il renvoie. Le destinataire le garde, car ce fichier annonce une version plus ancienne.

Un fichier ancien reste lisible : les GML 0.1, 0.2 et 0.3 se lisent toujours.

> [!IMPORTANT]
> **Une exception connue.** Le SchémANC 1.0 publié sur plugins.qgis.org et les premiers outils du 27/12/2026 refusent tout fichier `1.x` plus récent que la 1.0. La livraison 1.01 corrige ce défaut. Aucune version 1.1 du format ne sera publiée avant que SchémANC 1.01 le soit.

**Pour ajouter quelque chose en `1.x`** : inscrire l'ajout dans `APPORTS` (`outils/conversion/gpkg_vers_gml.py`), ajouter un cas dans `tests/compatibilite/`, puis lancer `outils/validation/lancer_tests.py`.

## Suppressions, import et fusion

Ces règles disent ce que les données signifient. Chaque logiciel les applique à sa façon.

| Règle | Détail |
|---|---|
| **Même identifiant, même filière** | Celui qui reçoit une filière garde son identifiant, et le renvoie tel quel |
| **Identifiants différents** | À défaut, même `numero` et même `insee_commune`, tous deux remplis : c'est la même filière |
| **La filière reçue remplace l'ancienne** | Un objet absent du fichier est supprimé. La parcelle, qui ne voyage pas, reste |
| **Un fichier ne parle que de ce qu'il contient** | Les filières absentes du fichier ne changent pas. À l'expéditeur de n'y mettre que les filières à transmettre |
| **Un fichier ne supprime que ce que sa version sait décrire** | Un objet, un champ, un code ou un lien apparu après la version annoncée dans `VersionModele` n'est pas « absent » : il reste. Un fichier 0.1 ne supprime donc pas les objets d'`anc_environnement`, et un fichier 0.1 ou 0.2 ne vide pas `organisme` ni `date_dessin` |
| **Un objet projeté ne remplace ni ne supprime un objet existant** | Un objet est projeté quand `etat_service` = `projete`. La mention est facultative : sans elle, rien ne distingue un projet |

**Quand une filière reçue contient un objet projeté :**

| Cas | Ce que les données signifient |
|---|---|
| Objet **existant** | Tout objet dont `etat_service` n'est pas `projete`, même vide |
| Existant absent du fichier | Il reste |
| Objet reçu `projete` avec l'identifiant d'un existant | L'existant reste tel quel, avec son contour. L'expéditeur donne donc un **nouvel identifiant** à un objet projeté |
| Existant reçu avec un autre état que `projete` | Il est mis à jour normalement |
| La filière elle-même | Ce qui est déjà rempli reste ; le fichier ne fait que compléter les champs vides |
| Contour d'un ouvrage | Il suit son ouvrage. Un contour redessiné remplace l'ancien, sauf si l'ouvrage est visé par un objet projeté |
| Ancien objet projeté absent du nouveau fichier | Il disparaît : le projet a changé |
| Vraie suppression d'un existant | Elle s'envoie dans un fichier sans aucun objet projeté |

## Versions : le format et la livraison

| Numéro | Ce qu'il désigne | Où il est écrit |
|---|---|---|
| **Version du format**, aujourd'hui `1.0` | Les classes, les champs et les codes | `VersionModele` dans le GML, table `anc_metadonnees` dans le GeoPackage |
| **Version de la livraison**, aujourd'hui `1.01` | Les outils, le schéma et les documents du dépôt, et le plugin SchémANC | Tags du dépôt, [journal des changements](../CHANGELOG.md) |

- Une livraison sans champ ni classe nouveaux ne change **pas** la version du format.
- L'adresse du GML (`…/gml/1.0`) reste la même pour toutes les `1.x`.
- Le schéma XSD PEUT être révisé sans changer de numéro ; la date de la révision est dans sa documentation.
- QGIS lit `1.01` et `1.1` comme **le même numéro** d'extension : après 1.01, la version suivante de SchémANC est 1.2.
- Un GeoPackage fait avant la livraison 1.01 n'a pas la table `anc_metadonnees`. Il reste lisible.
