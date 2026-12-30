# Guide de l'éditeur de logiciel

Pour lire ou écrire Flash-ANC dans votre logiciel.

## Par où commencer

1. Le [modèle conceptuel](../specification/modele_conceptuel.md) et le [dictionnaire](../specification/dictionnaire.md).
2. Le [format GML](../specification/format_gml.md) et son [schéma](../schemas/1.0/flash_anc.xsd) ; le [format GeoPackage](../specification/format_geopackage.md).
3. Les [exemples](../exemples) et les [fichiers d'essai](../tests/README.md).

## Écrire un fichier

- Respectez les [règles obligatoires](../specification/regles_metier.md#règles-obligatoires).
- Écrivez la version du format dans `VersionModele` : `1.0`.
- Gardez les identifiants reçus.
- Contrôlez avec `outils/validation/valider.py`.

## Lire un fichier

Appliquez les règles de [compatibilité entre versions](../specification/conformite.md#compatibilité-entre-versions) :

- ne refusez pas un fichier `1.x` plus récent ; lisez ce que vous connaissez et signalez le reste ;
- ne validez pas un fichier plus récent avec un ancien XSD pour le refuser ;
- appliquez les règles d'[import](../specification/conformite.md#import-et-fusion) et de [suppression](../specification/conformite.md#suppressions) ; un objet absent n'est supprimé que si la version du fichier sait le décrire.

## Se faire connaître

Votre logiciel lit ou écrit le format ? Signalez-le dans les [« Issues »](https://github.com/Cartoyoyo/Flash-ANC/issues).
