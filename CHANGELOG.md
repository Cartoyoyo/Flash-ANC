# Journal des changements

## Symbologie (01/01/2027), format 1.0

- Symbole « Drains » : largeur divisée par trois. La longueur, le cadre et les points d’entrée et de sortie ne changent pas.

## Documentation (31/12/2026), format 1.0

- Flash-ANC est présenté comme une initiative indépendante et une **proposition** de modèle géographique standard métier ; ce n'est pas un standard du CNIG.
- Le modèle est **indépendant de tout logiciel** ; SchémANC en est l'implémentation libre.
- Les badges de compatibilité portent la version du modèle, 1.0.
- Citation raccourcie : « Flash-ANC, version 1.0, Licence Ouverte Etalab 2.0 ».
- **Modèle conceptuel** complet en UML : classes, attributs, listes de valeurs et règles, avec une version A3 en PDF.
- **Règles** : chacune a un niveau, DOIT ou DEVRAIT. Les règles topologiques sont numérotées T1 à T8.
- **Dictionnaire** : sept anciens dispositifs définis ; un type reste à préciser.

## Livraison 1.01 (30/12/2026), format 1.0

- **Dépôt réorganisé** : spécification, schémas, modèles, symbologie, exemples, outils, essais et documentation ont chacun leur dossier. Les anciens liens directs vers `telechargement/` ne marchent plus.
- **Compatibilité inscrite** : un fichier `1.x` plus récent n'est plus refusé, en GML comme en GeoPackage.
- **Version dans le GeoPackage** : table `anc_metadonnees`.
- **Outils et schéma alignés et plus stricts** ; un export qui serait refusé à la relecture est refusé tout de suite.
- **Anciens fichiers** : un fichier ne supprime que ce que sa version sait décrire.
- **Essais de conformité** publiés.
- **Une définition par type** dans le dictionnaire ; huit restent à préciser.
- **Identité visuelle** : logo, badges de compatibilité et d'appartenance, charte graphique et charte d'utilisation. Le logo et les badges sont sous Licence Ouverte, comme le reste.
- Icônes revues.

## Versions du format

| Version | Date | Contenu |
|---|---|---|
| **1.0** | 27/12/2026 | Première version stable. Mêmes tables et champs que la 0.3. La liste des métiers (`dessine_par`) passe de 4 à 13, sans changer les 4 codes d'avant. Les contrôles sont plus stricts : nombres impossibles et positions hors de France métropolitaine sont refusés à la conversion. Les GML 0.1, 0.2 et 0.3 se lisent toujours. Révision du 30/12/2026 : le schéma et les outils sont alignés et plus stricts, les outils lisent les fichiers 1.x plus récents, et un export qui serait refusé à la relecture est refusé tout de suite. |
| **0.3** | 27/12/2026 | La filière, chaque ouvrage et chaque conduite disent quel organisme les a dessinés et à quelle date : champs `organisme` et `date_dessin`, obligatoires sur la filière. Un GML 0.1 ou 0.2 se lit toujours ; il faut alors remplir ces deux champs avant de renvoyer la filière. Dans un GeoPackage 0.1 ou 0.2, ajoutez-les à `anc_filiere` et remplissez-les avant d'exporter. Les conduites ont leur propre liste de matériaux. |
| **0.2** | 27/12/2026 | Ajout de ce qui entoure l'installation : table `anc_environnement`, 23 types (maison, puits, source, arbre…), champ `eau_consommation`. Le format compte 101 types et 90 icônes. Les fichiers 0.1 restent lisibles. |
| **0.1** | 27/12/2026 | Première proposition : 78 types, 67 icônes, GeoPackage modèle, schéma GML, convertisseurs dans les deux sens, sorties GeoJSON et CSV |
