# Règles métier

Deux sortes de règles. Les **obligatoires** sont tenues par les outils. Les **recommandations** décrivent les bonnes pratiques : aucun outil ne refuse un fichier qui ne les suit pas.

## Règles obligatoires

Un fichier qui ne les suit pas est refusé à la conversion.

- Champs remplis : `id`, `type` et `id_filiere` sur les ouvrages et les conduites, `id_ouvrage` pour un contour, et sur la filière `id`, `nature_plan`, `insee_commune`, `organisme` et `date_dessin`.
- Un champ à liste contient un code de sa [liste](dictionnaire.md#toutes-les-listes-de-valeurs).
- `date_dessin` s'écrit AAAA-MM-JJ.
- `insee_commune` compte 5 caractères, comme 03066 ou 2A004.
- Les nombres sont positifs, sauf la rotation et les fils d'eau (de -1000 à 5000 m). L'année de pose va de 1800 à 2100. Un champ entier ne prend pas de décimales.
- Les [identifiants](identifiants.md) et la [topologie](topologie.md) obligatoire.

## Le détail des règles de saisie

Le tableau qui suit réunit les obligations ci-dessus et l'usage attendu des champs. La colonne « Contrôlé » les distingue : **oui**, un outil refuse le fichier ; « non », c'est une recommandation ; « en partie », seul ce qui figure dans les [règles obligatoires](#règles-obligatoires) est refusé.

| Règle | Contrôlé | Détail |
|---|:---:|---|
| **Projection** | **oui** | Lambert 93 (EPSG:2154), en deux dimensions, en France métropolitaine : X de 0 à 1 300 000, Y de 6 000 000 à 7 200 000 |
| **Identifiants** | en partie | Chaque objet a un `id` unique, de type GUID. QGIS le remplit tout seul. Il ne change jamais, même si l'objet est déplacé. |
| **Rattachement** | **oui** | Chaque ouvrage et chaque conduite porte l'`id` de sa filière dans `id_filiere`. |
| **Champs obligatoires** | **oui** | `id`, `id_filiere`, `type`, `nature_plan`, `insee_commune`, `id_ouvrage` pour un contour, et sur la filière `organisme` et `date_dessin`. Si l'un d'eux est vide, QGIS affiche une phrase et refuse l'objet. Il refuse aussi un code INSEE mal écrit. Tous les autres champs peuvent rester vides. |
| **Qui a dessiné** | en partie | Sur la filière : le métier dans `dessine_par` ([13 choix](dictionnaire.md#les-métiers)), le nom du service ou de l'entreprise dans `organisme` (**obligatoire**). Ne pas écrire le nom du technicien. Si le propriétaire a dessiné lui-même, écrire « Particulier ». |
| **Date du dessin** | en partie | **Obligatoire.** Dans `date_dessin`, écrite AAAA-MM-JJ : `2026-12-27`. C'est le jour où le schéma a été dessiné, pas celui de l'envoi. |
| **Schéma repris par un autre** | non | La filière garde l'organisme et la date du premier dessin. L'ouvrage ou la conduite ajouté ou modifié prend l'organisme et la date de celui qui l'a changé. Une conduite seulement coupée par un nouvel ouvrage n'est pas modifiée : ses deux morceaux gardent les siens. Le reste aussi. Sur un ouvrage ou une conduite, ces deux champs peuvent rester vides : ce sont alors ceux de la filière. |
| **Filière à l'étude** | non | Mettre `etat_service` = `projete` sur chaque ouvrage et chaque conduite, et laisser `constat` vide : il n'y a encore rien à voir. |
| **Nombres** | **oui** | Positifs, sauf la rotation et les fils d'eau (de -1000 à 5000 m). L'année de pose va de 1800 à 2100. |
| **Valeur inconnue** | non | Laisser le champ vide. Ne pas écrire 0 ni « inconnu », sauf si la liste le prévoit. |
| **Précision** | non | Pour un `schema_indicatif`, laisser `precision_xy` et `precision_z` vides. Elles servent aux plans de récolement. |
| **Sens de l'eau** | non | Dessiner la conduite de l'amont vers l'aval, puis choisir `sens` = `trace`. `id_debut` est l'ouvrage amont, `id_fin` l'ouvrage aval. |
| **Liens d'une conduite** | **oui** | `id_debut` et `id_fin` sont facultatifs. Ils désignent un ouvrage ou un objet d'`anc_environnement`, comme la maison. Ils ne désignent jamais une conduite, une filière ni un contour. |
| **Piquage** | non | Une conduite qui se branche sur une autre finit sur un sommet de celle-ci, au même point. Aucun champ ne relie les deux conduites. |
| **Contour** | **oui** | Un polygone fermé : le dernier point répète le premier. Il peut avoir des trous. `id_ouvrage` désigne l'objet entouré. |
| **Matériaux** | **oui** | Deux listes : une pour les conduites (PVC, PVC annelé, fonte, terre cuite…), une pour les fosses et les bacs (béton, polyester…). Elles sont dans le [dictionnaire](dictionnaire.md#toutes-les-listes-de-valeurs). |
| **Textes libres** | non | Aucun nom, aucune adresse, aucun téléphone dans `commentaire`. |

> [!NOTE]
> Le GeoPackage ne vérifie pas tout : un autre logiciel peut y écrire un code inconnu ou un lien vers un objet absent. Les outils de conversion refusent alors le fichier.

## Recommandations pour bien échanger

| Règle | Pourquoi |
|---|---|
| **Garder les identifiants reçus** | Le destinataire retrouve ses objets, même déplacés ou corrigés. |
| **Donner un nouvel identifiant à chaque nouvel ouvrage** | Deux ouvrages ne se confondent jamais. |
| **Indiquer qui a dessiné le schéma** | Le métier et l'organisme : le destinataire sait à qui poser une question. |
| **Indiquer la date du dessin** | Le destinataire sait de quand date le schéma. La date du fichier, elle, change à chaque envoi. |
| **Signer seulement ce que l'on change** | L'ouvrage ou la conduite changé porte le nouvel organisme et la nouvelle date. Le reste garde ceux du premier dessin. |
| **Noter `projete` pour une filière à l'étude** | Personne ne la prend pour une installation construite. |
| **Noter `vu` ou `suppose`** | Le destinataire sait ce qui a été constaté sur place. |
| **Indiquer le producteur du fichier** | On sait quel service ou quel logiciel l'a fabriqué. |
| **Relire les commentaires avant l'envoi** | Ils partent tels quels et ne doivent contenir aucune donnée personnelle. |

**Le GML décrit l'installation, rien d'autre.** Le rapport de contrôle, l'avis du SPANC, l'étude de sol et le devis suivent leur propre chemin.
