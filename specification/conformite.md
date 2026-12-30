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
3. **Avant de publier**, des essais automatiques font lire les exemples et un fichier plus récent par toutes les versions publiées à partir de la livraison 1.01 : [`lancer_tests.py`](../outils/validation/lancer_tests.py) pour les outils, `essais/essai_versions.py` du dépôt SchémANC pour le plugin. Un seul refus bloque la publication.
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

## Import et fusion

Ces règles disent ce que les données signifient pour celui qui reçoit une filière et la garde.

| Niveau | Règle |
|---|---|
| **DOIT** | Garder l'identifiant de chaque objet reçu, et le renvoyer tel quel. Seule exception : une filière reconnue par son numéro et sa commune prend l'identifiant déjà en place |
| **DOIT** | Reconnaître la même filière à son identifiant |
| **DEVRAIT** | Quand les identifiants diffèrent, mais que `numero` et `insee_commune` sont les mêmes et remplis, la traiter comme la même filière |
| **NE DOIT PAS** | Toucher aux filières absentes du fichier. À l'expéditeur de n'y mettre que les filières à transmettre |
| **NE DOIT PAS** | Écraser un objet d'une autre filière qui porte le même identifiant |

**Ordre d'application**, quand la filière est déjà connue :

1. La filière reçue remplace l'ancienne.
2. Garder ce que le fichier ne peut pas dire (voir [Suppressions](#suppressions)).
3. Si le fichier contient un objet projeté, protéger l'existant.
4. Supprimer les autres objets absents du fichier.

## Suppressions

Un fichier donne un état complet : il n'y a pas d'ordre de suppression. Un objet absent est supprimé, sauf dans les cas suivants.

| Niveau | Règle |
|---|---|
| **NE DOIT PAS** | Supprimer un objet, ni vider un champ ou un lien, apparu après la version annoncée dans le fichier. Un fichier 0.1 ne supprime donc pas les objets d'`anc_environnement`, et un fichier 0.1 ou 0.2 ne vide pas `organisme` ni `date_dessin` |
| **NE DOIT PAS** | Supprimer un objet, ni vider un champ ou un lien, parce qu'il ne l'a pas compris dans un fichier plus récent |
| **DOIT** | Garder la parcelle (`idu`), qui ne voyage pas |
| **DEVRAIT** | Garder un `commentaire` déjà saisi quand le fichier reçu le laisse vide |
| **DOIT** | Vider `id_debut` et `id_fin` quand ils désignent un objet supprimé |

### Un projet ne remplace pas l'existant

Un objet est **projeté** quand `etat_service` = `projete`. La mention est facultative : sans elle, rien ne distingue un projet. Tout autre objet est **existant**, même si le champ est vide.

Quand le fichier reçu contient au moins un objet projeté :

| Cas | Niveau | Règle |
|---|---|---|
| Existant absent du fichier | **NE DOIT PAS** | Le supprimer |
| Objet reçu `projete` avec l'identifiant d'un existant | **NE DOIT PAS** | Remplacer l'existant ni son contour. L'expéditeur donne donc un **nouvel identifiant** à un objet projeté |
| Existant reçu avec un autre état que `projete` | **DOIT** | Le mettre à jour normalement |
| La filière elle-même | **DOIT** | Garder ce qui est déjà rempli ; le fichier ne fait que compléter les champs vides |
| Contour d'un ouvrage | **DOIT** | Suivre son ouvrage. Un contour redessiné remplace l'ancien, sauf si l'ouvrage est visé par un objet projeté |
| Ancien objet projeté absent du nouveau fichier | **DOIT** | Le supprimer : le projet a changé |

Pour supprimer vraiment un existant, l'expéditeur l'envoie dans un fichier sans aucun objet projeté.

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
