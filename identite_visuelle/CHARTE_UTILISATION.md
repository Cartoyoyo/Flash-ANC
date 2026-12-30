# Charte d'utilisation

## Le format et la marque

| Le format Flash-ANC | La marque Flash-ANC (logos et badges) |
|---|---|
| Modèle ouvert | Identité commune |
| Nomenclature ouverte | Logo identifiable |
| Réutilisation commerciale permise par la licence | Conditions d'affichage ci-dessous |
| Adaptation possible | Appartenance encadrée |
| Implémentation libre | Compatibilité à justifier |
| Contributions ouvertes | Aucun usage qui induise en erreur |

**Tout le monde peut implémenter le format, sans demander d'autorisation et sans afficher de badge.**

Les fichiers de ce dossier ne sont pas couverts par la Licence Ouverte Etalab 2.0 du reste du dépôt. Tous les droits non accordés ci-dessous sont réservés.

## Ce qui est permis

- Afficher le logo pour parler de Flash-ANC : article, documentation, présentation, cahier des charges, site.
- Afficher un badge dont vous remplissez la condition.
- Changer la taille d'un logo ou d'un badge, sans le déformer.

## Ce qui est interdit

- Modifier les formes, les couleurs ou les textes.
- Utiliser le logo comme celui de votre produit, de votre société ou de votre service.
- Laisser croire que le projet ou une autorité publique recommande votre produit.
- Afficher un niveau que vous n'atteignez pas, ou un badge de compatibilité sans sa version.
- Employer « certifié », « homologué », « agréé » ou « conforme CNIG » : aucune procédure de ce type n'existe.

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

Chaque niveau vaut pour **une version du format**.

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
