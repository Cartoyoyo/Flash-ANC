# Topologie

Comment les objets se relient dans l'espace.

**Niveau** : **DOIT** est une obligation, **DEVRAIT** une recommandation, comme dans la page [Conformité](conformite.md). **Contrôlé** : un outil refuse le fichier. Les deux sont distincts : une obligation peut ne pas être contrôlable par un outil.

## Les règles

| N° | Règle | Niveau | Contrôlé |
|---|---|:---:|:---:|
| T1 | `id_filiere` désigne une filière du fichier | DOIT | **oui** |
| T2 | `id_debut` et `id_fin` désignent un ouvrage ou un objet d'`anc_environnement`, jamais une conduite, une filière ni un contour | DOIT | **oui** |
| T3 | `id_ouvrage` d'un contour désigne un objet entouré, présent dans le fichier | DOIT | **oui** |
| T4 | Un ouvrage est un point, une conduite une ligne d'au moins deux sommets, un contour un polygone fermé | DOIT | **oui** |
| T5 | Les positions sont en Lambert 93, en France métropolitaine | DOIT | **oui** |
| T6 | La conduite est dessinée de l'amont vers l'aval quand `sens` = `trace` | DOIT | non |
| T7 | Une conduite qui se branche sur une autre finit sur un sommet de celle-ci (piquage). Aucun champ ne les relie | DEVRAIT | non |
| T8 | Les bouts d'une conduite reliée finissent sur les points d'accroche | DEVRAIT | non |

Les outils **avertissent** sans refuser quand une conduite relie deux filières, part de l'objet qu'elle rejoint ou a une longueur nulle, et quand un contour se croise.

## Les points d'accroche

`id_debut` et `id_fin` disent **ce que** relie une conduite. Les points d'accroche disent **où la dessiner**. C'est une règle de dessin, de niveau **DEVRAIT** : un bout placé ailleurs n'est pas refusé, et le lien fait foi.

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
