# Feuille de route

Sans date : l'ordre et le contenu dépendent des retours.

## À faire

- Examiner la protection du nom et du logo (dépôt de marque) avant une large diffusion.
- Préciser les définitions des huit types marqués « à préciser » dans le [dictionnaire](specification/dictionnaire.md#les-codes-et-les-icônes), et confirmer les autres.
- Publier SchémANC 1.01 sur plugins.qgis.org, avant toute version 1.1 du format.
- Recueillir l'avis des bureaux d'études, des prestataires et des SPANC sur les [questions ouvertes](CONTRIBUTING.md#les-questions-ouvertes).

## Limites de la version 1.0

- **Compatible ne veut pas dire conforme.** Flash-ANC s'inspire de StaR-Eau et de StaR-Elec. Un fichier Flash-ANC n'est conforme ni à l'un ni à l'autre, même en GML.
- **Pas de suivi des changements.** Un fichier donne un état complet. Un ouvrage ou une conduite peut dire qui l'a changé en dernier et quand, mais pas ce qui a changé. Il n'y a ni historique ni trace des suppressions.
- **Pas de données d'étude.** La perméabilité du sol, le dimensionnement et la nappe n'ont pas de champ.
- **Pas encore d'échange direct avec un logiciel métier publié.** Les outils livrés et le plugin SchémANC convertissent le GeoPackage en GML, et inversement.
- **Huit types n'ont pas encore de définition**, surtout d'anciens ouvrages : `filtre_pra`, `filtre_epurateur`, `filtre_bacterien`, `plateau_absorbant`…
- **La métropole seulement.** Le Lambert 93 ne couvre pas l'outre-mer.
- **La norme NF DTU 64.1 n'a pas été consultée** pour ce travail.
- **Un seul point de vue.** Cette version part de la pratique d'un service. Les bureaux d'études et les prestataires n'ont pas encore été consultés.
