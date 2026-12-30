# Contribuer à Flash-ANC

## Les questions ouvertes

Ces questions n'ont pas de bonne réponse écrite d'avance. Elles attendent l'avis de ceux qui échangent.

**Pour les bureaux d'études**

1. L'état « projeté » suffit-il, ou faut-il suivre toutes les étapes : étude, travaux, mise en service ?
2. Quelles données de l'étude doivent voyager avec le schéma, et lesquelles doivent rester dans le rapport ?
3. Le GeoPackage convient-il, ou faut-il aussi un export DXF ou DWG ?

**Pour les prestataires**

4. Quels champs pouvez-vous vraiment remplir sur le terrain ?
5. Un schéma indicatif suffit-il, ou relevez-vous déjà les ouvrages au GPS ?
6. Comment signaler un ouvrage introuvable, supprimé ou remplacé ?

**Pour les SPANC**

7. Quels types d'ouvrages manquent dans votre département ?
8. Quels champs devraient être obligatoires pour accepter un fichier ?
9. Votre logiciel sait-il importer un GML ou un GeoPackage ?

**Pour les éditeurs de logiciels**

10. Le schéma XSD est-il assez clair pour écrire un import et un export ?
11. Le GeoJSON et le CSV sont fournis pour consulter. Faut-il aussi pouvoir les relire, pour importer ?

**Pour tous**

12. Les codes et les icônes se comprennent-ils sans explication ?
13. Le contour des ouvrages doit-il rester facultatif ?
14. Qui devrait porter ce format à l'avenir : un groupe de travail, une association, le CNIG ?

## Comment participer

- Ouvrez une [discussion dans les « Issues »](https://github.com/Cartoyoyo/Flash-ANC/issues), avec le numéro de la question.
- Essayez le modèle sur une filière fictive et dites ce qui bloque.
- Proposez un type manquant : son nom, son rôle et un croquis vu de dessus.

> [!WARNING]
> Ne publiez jamais une vraie installation dans une discussion : ni plan, ni adresse, ni coordonnées, ni parcelle. Utilisez un exemple inventé.

## Proposer une modification

- Une évolution du format suit les [règles de compatibilité](specification/conformite.md#compatibilité-entre-versions).
- Lancez `outils/validation/lancer_tests.py` avec le Python de QGIS : tous les cas doivent passer.
- Les tableaux entre repères sont produits par `outils/fabrication/` : ne les modifiez pas à la main.
