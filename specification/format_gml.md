# Le GML d'échange

Le GML est le **fichier d'échange**. Il passe d'un logiciel à l'autre. Un schéma, [`flash_anc.xsd`](../schemas/1.0/flash_anc.xsd), permet au logiciel qui le reçoit de le contrôler avant de l'importer.

| | GeoPackage | GML |
|---|---|---|
| **Usage** | Travailler | Échanger |
| **Icônes et formulaires** | Oui | Non |
| **Contrôle par un schéma** | Non | Oui |
| **Parcelle** | Facultative | Jamais |

## Ce qui est transmis, et ce qui ne l'est pas

Voir [Confidentialité](confidentialite.md).

## La structure du fichier

Un fichier GML contient un bloc de métadonnées, puis un bloc par objet. Voici un fichier complet et valide, avec une filière et une fosse :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<gml:FeatureCollection gml:id="Flash-ANC"
    xmlns:gml="http://www.opengis.net/gml/3.2"
    xmlns:xlink="http://www.w3.org/1999/xlink"
    xmlns:anc="https://github.com/Cartoyoyo/Flash-ANC/gml/1.0">

  <gml:featureMember>
    <anc:Metadonnees gml:id="Metadonnees">
      <anc:DateCreation>2026-12-27</anc:DateCreation>
      <anc:Producteur>Exemple fictif</anc:Producteur>
      <anc:VersionModele>1.0</anc:VersionModele>
      <anc:SRS>EPSG:2154</anc:SRS>
    </anc:Metadonnees>
  </gml:featureMember>

  <gml:featureMember>
    <anc:Filiere gml:id="id-filiere">
      <anc:Numero>EX-1</anc:Numero>
      <anc:NaturePlan>schema_indicatif</anc:NaturePlan>
      <anc:DessinePar>spanc</anc:DessinePar>
      <anc:Organisme>SPANC fictif</anc:Organisme>
      <anc:DateDessin>2026-03-10</anc:DateDessin>
      <anc:CodeInsee>00000</anc:CodeInsee>
      <anc:CapaciteEH>5</anc:CapaciteEH>
      <anc:Geometrie>
        <gml:Point gml:id="id-filiere.geom" srsName="EPSG:2154" srsDimension="2">
          <gml:pos>699996.0 6600000.0</gml:pos>
        </gml:Point>
      </anc:Geometrie>
    </anc:Filiere>
  </gml:featureMember>

  <gml:featureMember>
    <anc:Pretraitement gml:id="id-fosse">
      <anc:filiere xlink:href="#id-filiere"/>
      <anc:Type>fosse_toutes_eaux</anc:Type>
      <anc:Constat>vu</anc:Constat>
      <anc:Statut>en_service</anc:Statut>
      <anc:Materiau>pe</anc:Materiau>
      <anc:Volume uom="m3">3.0</anc:Volume>
      <anc:AnneePose>2012</anc:AnneePose>
      <anc:Geometrie>
        <gml:Point gml:id="id-fosse.geom" srsName="EPSG:2154" srsDimension="2">
          <gml:pos>700006.0 6600000.0</gml:pos>
        </gml:Point>
      </anc:Geometrie>
    </anc:Pretraitement>
  </gml:featureMember>
</gml:FeatureCollection>
```

Les identifiants sont raccourcis et la commune est fictive.

## Les métadonnées

Elles décrivent **le fichier**, pas les installations.

| Élément | Obligatoire | Contenu |
|---|:---:|---|
| `DateCreation` | oui | Date de création du fichier |
| `Producteur` |  | Service ou logiciel qui a produit le fichier |
| `VersionModele` | oui | Version de Flash-ANC : `1.0` |
| `SRS` | oui | Système de coordonnées : `EPSG:2154` |

## Les règles d'écriture

| Sujet | Règle |
|---|---|
| **Encodage** | UTF-8 |
| **Ordre des objets** | Libre : un lien peut désigner un objet écrit plus loin |
| **Classes** | Une classe par famille, comme les tables du GeoPackage |
| **Identifiants** | Chaque objet a un `gml:id` = `id` suivi du GUID, car un identifiant XML ne peut pas commencer par un chiffre |
| **Liens** | `xlink:href="#…"` vers le `gml:id` d'un objet du même fichier |
| **Cible d'un lien** | `ouvragedebut` et `ouvragefin` désignent un ouvrage ou un `Environnement`, jamais une `Canalisation`. Le schéma XSD ne le vérifie pas, les outils de conversion oui. |
| **Contour** | L'ouvrage désigne son contour par `geometriesupplementaire`. Le contour est un `gml:Polygon` : un `gml:exterior`, puis un `gml:interior` par trou, chacun fermé. |
| **Ordre** | Les éléments suivent l'ordre du schéma : les liens, les attributs, puis la géométrie |
| **Champ vide** | L'élément n'est pas écrit |
| **Mesures** | L'unité est toujours donnée, dans `uom` : `m`, `mm`, `m2`, `m3` ou `deg` |
| **Nombres** | Point décimal, sans séparateur de milliers : `3.5`. Un diamètre est entier : `110` ou `110.0`, pas `110.5` |
| **Codes** | Les mêmes que dans le GeoPackage |
| **Géométries** | En 2D : point pour un ouvrage, ligne pour une conduite, surface pour un contour. Un point s'écrit avec `gml:pos`, une ligne et un anneau avec `gml:posList`. `srsName`, s'il est écrit, vaut `EPSG:2154` |
| **Coordonnées** | En Lambert 93, X puis Y, au millimètre |

## Produire un GML

Téléchargez tout le dépôt : les outils lisent le modèle et s'appellent entre eux. Ouvrez « OSGeo4W Shell », installé avec QGIS, et placez-vous dans le dossier du dépôt. Selon l'installation, le lanceur s'appelle `python-qgis-ltr.bat` ou `python-qgis.bat`.

```
python-qgis-ltr.bat outils\conversion\gpkg_vers_gml.py mes_filieres.gpkg mes_filieres.gml "Mon service"
```

Le GeoPackage est lu sans être modifié. La conversion retire les parcelles et affiche leur nombre.

Elle refuse tout ce que la relecture refuserait : champ obligatoire vide, code inconnu, date ou code INSEE mal écrit, nombre impossible, lien vers un objet absent, identifiant en double, position manquante ou hors de France métropolitaine. Elle affiche alors la liste complète, avec le numéro de la filière, et n'écrit aucun fichier. Elle ne remplace jamais un fichier existant.

## Relire un GML

L'outil inverse remplit un nouveau GeoPackage, avec les icônes et les listes de choix :

```
python-qgis-ltr.bat outils\conversion\gml_vers_gpkg.py mes_filieres.gml relu.gpkg
```

Il contrôle tout le fichier avant d'écrire : champs obligatoires, codes, nombres, dates, code INSEE, unités, géométries, projection, liens et identifiants. S'il trouve une erreur, il affiche la liste complète et ne crée aucun fichier. Il ne remplace jamais un fichier existant.

Un GeoPackage converti en GML, puis relu, redonne les mêmes objets, sauf la parcelle, qui n'est pas transmise. Les coordonnées sont arrondies au millimètre, et les espaces au début et à la fin des textes sont retirés.

Les outils de conversion **refusent** ce qui rend le fichier illisible, **signalent** par un avertissement ce qui paraît faux, et **ignorent** quelques détails :

| Effet | Cas |
|---|---|
| **Refusé** | Champ obligatoire vide, code inconnu, élément ou attribut inconnu, élément en double ou mal placé, métadonnées incomplètes, lien vers un objet absent ou interdit. Deux objets avec le même identifiant, comme `A12` et `idA12`. Une projection autre que EPSG:2154 |
| **Signalé** | Lien vers un objet d'une autre filière, conduite qui part de l'objet qu'elle rejoint, conduite de longueur nulle, contour croisé, date du dessin dans le futur. À l'export, colonne ou table ajoutée au GeoPackage, car elle n'est pas transmise |
| **Ignoré** | `gml:name`, `gml:description`, `gml:identifier` (avec `codeSpace`) et `gml:boundedBy`, ajoutés par certains logiciels, s'ils sont bien formés. Un texte libre facultatif vide |

## Les versions suivantes

Voir [Compatibilité entre versions](conformite.md#compatibilité-entre-versions).

## Contrôler un GML avec le schéma

Le schéma XSD est la **grille de contrôle** du GML, comme un formulaire qui refuse l'envoi s'il manque une case obligatoire. Il vérifie la forme du fichier. Il ne dit pas si l'installation est conforme.

Tout outil qui valide un XML avec un schéma XSD convient.

**Le schéma et les outils de conversion donnent la même réponse** : un fichier refusé par le schéma est refusé par les outils. Le schéma vérifie :

- les champs obligatoires, un organisme non vide, les métadonnées (date, version `1.0`, projection) ;
- les codes des types et des listes, la forme du code INSEE ;
- les nombres et leurs limites, un diamètre entier, les dates sans fuseau horaire, l'unité de chaque mesure ;
- l'ordre des éléments, l'absence d'élément ou d'attribut inconnu, dont la parcelle ;
- un `gml:id` sur chaque objet, jamais en double, et la forme de chaque géométrie.

Les outils vérifient en plus ce qu'un schéma XSD **ne sait pas vérifier**. Voici la liste complète :

| Les outils refusent aussi | Détail |
|---|---|
| Un lien faux | Cible absente ou interdite, contour sans ouvrage ou pris deux fois |
| Un identifiant ambigu ou impossible | `A12` et `idA12` dans le même fichier, accent dans l'identifiant d'un objet |
| Une enveloppe fausse | Pas de bloc `Metadonnees`, ou deux ; racine autre que `gml:FeatureCollection` |
| Une géométrie fausse | Anneau non fermé, trop peu de points, coordonnées qui ne vont pas par deux, position hors de France métropolitaine, `srsName` autre que EPSG:2154 |
| Une dimension autre que 2 | `srsDimension` |
| Un fichier vide | Aucun objet Flash-ANC |
| Un type imposé dans le fichier | `xsi:type`, même juste |
| Une écriture GML que les outils ne lisent pas | `gml:coordinates`, `gml:pointProperty`, `gml:pointRep`, `gml:Ring`, surface sans `gml:exterior`, `gml:location`, `gml:metaDataProperty` rempli |
| Un fichier mal encodé ou risqué | Autre encodage que UTF-8, `DOCTYPE` |

**Deux exceptions**, que les outils lisent et que le schéma `1.0` refuse : un fichier d'une version plus récente, qui se contrôle avec le schéma de sa version ; un fichier 0.1, 0.2 ou 0.3, qui porte une autre adresse.

Ni le schéma ni les outils ne vérifient que le code INSEE existe, que la filière est logique, ou le contenu des commentaires. Le schéma ne dit pas si l'installation est conforme.

## Ce que le GML doit à StaR-Elec

Sa structure s'en inspire : un objet par élément, un rattachement au réseau, un contour à part, des mesures avec leur unité. **Deux écarts :**

- **Les conduites.** StaR-Elec relie les ouvrages par les câbles. L'ANC n'en a pas : la canalisation désigne donc directement ses deux ouvrages.
- **Les coordonnées.** Elles sont en deux dimensions, car un schéma indicatif n'a pas d'altitude.

## Le GeoJSON et le CSV

Deux formats plus simples accompagnent le GML. Ils servent à **consulter** les données, sans logiciel de cartographie.

| | GeoJSON | CSV |
|---|---|---|
| **Pour qui** | Une carte sur Internet, un développeur | Un tableur, comme Excel ou LibreOffice |
| **Fichiers** | Un seul, avec tous les objets | Un par table |
| **Coordonnées** | WGS 84, longitude puis latitude, au millimètre près environ | Lambert 93, dans la colonne `wkt` |
| **Champs** | Ceux du modèle, sans la parcelle | Ceux du modèle, sans la parcelle |
| **Table d'origine** | Dans la propriété `table` | Dans le nom du fichier |
| **Nombres** | Point décimal | Virgule décimale, colonnes séparées par un point-virgule |

Avec le Python de QGIS :

```
python-qgis-ltr.bat outils\conversion\gpkg_vers_geojson_csv.py mes_filieres.gpkg mes_filieres.geojson
python-qgis-ltr.bat outils\conversion\gpkg_vers_geojson_csv.py mes_filieres.gpkg mes_filieres_csv
```

La première ligne crée un fichier GeoJSON. La seconde crée un dossier de fichiers CSV. L'outil fait les mêmes contrôles que pour le GML. Il ne remplace jamais une sortie existante.

**Dans Excel, attention aux codes INSEE.** Un double-clic sur le CSV transforme `03001` en `3001`. Passez par **Données > À partir d'un fichier texte/CSV** et déclarez la colonne `insee_commune` en texte.

> [!NOTE]
> **Le GML reste le format d'échange.** Lui seul est contrôlé par un schéma et peut être reconverti en GeoPackage. Comme dans le GML, la parcelle n'est jamais transmise, et les coordonnées situent l'installation.
