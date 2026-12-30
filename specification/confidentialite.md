# Confidentialité

## Ce qui est transmis

| Transmis | Jamais transmis |
|---|---|
| Les filières et leur commune | La parcelle |
| Les ouvrages, leur type et leurs caractéristiques. La maison, les puits et les arbres dessinés autour | Les noms de personnes, adresses et téléphones |
| Les conduites et leurs liens | Les rapports de contrôle, avis, conformités et dates de visite |
| Qui a dessiné et quand : métier, organisme, date du dessin, y compris sur les ouvrages et les conduites changés | Les photos et les documents |
| Les contours, la rotation et la taille des icônes, s'ils sont renseignés | Les factures et les redevances |

**Le GML décrit l'installation, pas son contrôle.** Le modèle n'a aucun champ pour un rapport, un avis ou une personne.

> [!WARNING]
> Un GML n'est pas anonyme : ses coordonnées situent l'installation. Le champ `commentaire` est transmis tel quel. Relisez-le avant l'envoi.

## Ce que les outils garantissent

- La parcelle (`idu`) n'est écrite ni dans le GML, ni dans le GeoJSON, ni dans le CSV.
- Une colonne ou une table ajoutée à un GeoPackage n'est pas transmise. Les outils le signalent.
- Le reste dépend de la saisie : les outils ne savent pas reconnaître un nom dans un texte libre.

## Attention au GeoPackage

Le GeoPackage de travail contient la parcelle et vos colonnes en plus. **Pour transmettre, exportez en GML** ; ne donnez pas votre fichier de travail.
