# Essais de conformité

| Dossier | Contenu |
|---|---|
| [`valides/`](valides) | Des fichiers conformes |
| [`invalides/`](invalides) | Une seule faute par fichier : le nom la dit |
| [`compatibilite/`](compatibilite) | De vrais fichiers 0.1, 0.2 et 0.3, et des fichiers inventés 1.9 et 2.0 |

[`attendus.csv`](attendus.csv) donne le résultat attendu de chaque fichier : par les outils de conversion (colonne `outil`), par le schéma XSD (colonne `xsd`, « - » si le schéma ne s'applique pas), et un extrait du message.

Lancer, avec le Python de QGIS :

```
python-qgis-ltr.bat outils\validation\lancer_tests.py
```

Tous les fichiers sont fictifs.
