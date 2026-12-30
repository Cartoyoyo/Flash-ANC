# Charte d'utilisation

## La licence

Les logos et les badges sont sous [Licence Ouverte Etalab 2.0](../LICENSE.md), comme le reste du dépôt : vous pouvez les copier, les modifier et les réutiliser, même à des fins commerciales, en citant la source et la date de mise à jour.

Cette page ne retire rien à la licence. Elle dit ce que veut dire un badge, pour que chacun puisse s'y fier.

## Le format et l'identité visuelle

| Le format Flash-ANC | L'identité visuelle Flash-ANC |
|---|---|
| Modèle ouvert | Identité commune |
| Nomenclature ouverte | Logo identifiable |
| Implémentation libre | Niveaux de compatibilité à justifier |
| Contributions ouvertes | Appartenance encadrée |

**Tout le monde peut implémenter le format, sans demander d'autorisation et sans afficher de badge.**

## Ce que le projet demande

- Gardez les formes, les couleurs et les textes, pour que le logo reste reconnaissable.
- Ne prenez pas ce logo pour celui de votre produit, de votre société ou de votre service.
- Ne laissez pas croire que le projet ou une autorité publique recommande votre produit (la licence l'interdit aussi).
- N'affichez pas un niveau que vous n'atteignez pas, ni un badge de compatibilité sans sa version.
- N'employez pas « certifié », « homologué », « agréé » ou « conforme CNIG » : aucune procédure de ce type n'existe.

## Qui peut afficher quoi

| Badge | Condition | Accord du référent du projet |
|---|---|:---:|
| Nous utilisons Flash-ANC | Utiliser le format | non |
| Lecture, écriture, compatible | Remplir le niveau, et le déclarer | non |
| Interopérabilité vérifiée | Essais publics rejoués et résultat publié | **oui** |
| Contributeur | Une contribution retenue dans le dépôt | non |
| Partenaire | Engagement dans le projet | **oui**, écrit |
| Site pilote | Expérimentation convenue | **oui**, écrit |

À ce jour, **aucun badge partenaire, site pilote ou interopérabilité vérifiée n'est attribué**.

## Les niveaux de compatibilité

Chaque niveau vaut pour **une version de Flash-ANC**, écrite sur le badge. La 1.01 lit et écrit des fichiers au format 1.0.

| Niveau | Condition, avec les fichiers publics du dépôt |
|---|---|
| **Lecture** | Importer sans les refuser les GML de [`tests/valides`](../tests/valides) et [`futur_1_9.gml`](../tests/compatibilite/futur_1_9.gml), et signaler ce qui est ignoré |
| **Écriture** | Produire un GML accepté par [`valider.py`](../outils/validation/valider.py) |
| **Compatible** | Lecture et écriture, et les identifiants reçus sont renvoyés tels quels |
| **Interopérabilité vérifiée** | Les essais ci-dessus rejoués, et leur résultat publié dans une « Issue » du dépôt |

## Déclarée, vérifiée, démontrée

| Preuve | Ce qu'elle veut dire |
|---|---|
| **Compatibilité déclarée** | L'éditeur l'affirme. Personne d'autre ne l'a contrôlé |
| **Compatibilité vérifiée** | Les essais publics ont été passés, et leur résultat est publié |
| **Interopérabilité démontrée** | Un échange réel a réussi avec un autre logiciel |

## Perdre un badge

Un badge affiché à tort doit être retiré sur simple demande, par une « Issue » du dépôt.
