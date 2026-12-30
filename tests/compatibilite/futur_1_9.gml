<?xml version="1.0" encoding="UTF-8"?>
<gml:FeatureCollection xmlns:gml="http://www.opengis.net/gml/3.2" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:anc="https://github.com/Cartoyoyo/Flash-ANC/gml/1.0" xsi:schemaLocation="https://github.com/Cartoyoyo/Flash-ANC/gml/1.0 flash_anc.xsd" gml:id="Flash-ANC">
<gml:featureMember>
 <anc:Metadonnees gml:id="Metadonnees">
  <anc:DateCreation>2026-12-27</anc:DateCreation>
  <anc:Producteur>Exemple fictif</anc:Producteur>
  <anc:VersionModele>1.9</anc:VersionModele>
  <anc:SRS>EPSG:2154</anc:SRS>
 </anc:Metadonnees>
</gml:featureMember>
<gml:featureMember>
 <anc:Filiere gml:id="id16a730de-de1c-51da-ac16-0e3f00f49d18">
  <anc:Numero>EX-1</anc:Numero>
  <anc:NaturePlan>schema_indicatif</anc:NaturePlan>
  <anc:DessinePar>spanc</anc:DessinePar>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:CodeInsee>00000</anc:CodeInsee>
  <anc:CapaciteEH>5</anc:CapaciteEH>
  <anc:Commentaire>Exemple fictif : fosse toutes eaux et filtre à sable vertical drainé</anc:Commentaire>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id16a730de-de1c-51da-ac16-0e3f00f49d18.geom"><gml:pos>699996.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Filiere>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="id726fd709-d13d-5d41-81d9-86cbc4a607ac">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>visite</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:ChampNouveau>valeur</anc:ChampNouveau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id726fd709-d13d-5d41-81d9-86cbc4a607ac.geom"><gml:pos>700000.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="id110928ed-57ac-5352-9ca5-cf3da64ea7ec">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>repartition</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id110928ed-57ac-5352-9ca5-cf3da64ea7ec.geom"><gml:pos>700012.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="idb79fa66c-e3ba-5b6f-bbfd-dbcda9929f4a">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-06-02</anc:DateDessin>
  <anc:Type>collecte</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="idb79fa66c-e3ba-5b6f-bbfd-dbcda9929f4a.geom"><gml:pos>700024.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Pretraitement gml:id="id7078ea2a-dcd0-5904-98cc-e78ac572bd26">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>bac_a_graisse</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Volume uom="m3">0.2</anc:Volume>
  <anc:Rotation uom="deg">90.0</anc:Rotation>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id7078ea2a-dcd0-5904-98cc-e78ac572bd26.geom"><gml:pos>700000.0 6600005.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Pretraitement>
</gml:featureMember>
<gml:featureMember>
 <anc:Pretraitement gml:id="id2326b5ff-2306-5f32-8593-30859cac7d54">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>fosse_toutes_eaux</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Materiau>materiau_nouveau</anc:Materiau>
  <anc:Volume uom="m3">3.0</anc:Volume>
  <anc:AnneePose>2012</anc:AnneePose>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id2326b5ff-2306-5f32-8593-30859cac7d54.geom"><gml:pos>700006.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Pretraitement>
</gml:featureMember>
<gml:featureMember>
 <anc:Traitement gml:id="idd97722d2-13d8-506f-9c3c-1a28c905535e">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:geometriesupplementaire xlink:href="#idacbc987c-5600-5df4-b62c-b7927e994c06"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>filtre_sable_vertical_draine</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:AnneePose>2012</anc:AnneePose>
  <anc:Superficie uom="m2">25.0</anc:Superficie>
  <anc:Longueur uom="m">5.0</anc:Longueur>
  <anc:Largeur uom="m">5.0</anc:Largeur>
  <anc:Taille uom="m">6.41</anc:Taille>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="idd97722d2-13d8-506f-9c3c-1a28c905535e.geom"><gml:pos>700018.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Traitement>
</gml:featureMember>
<gml:featureMember>
 <anc:Evacuation gml:id="id745cae40-e6a0-572e-b095-1498f6d687fa">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>rejet</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Milieu>fosse</anc:Milieu>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id745cae40-e6a0-572e-b095-1498f6d687fa.geom"><gml:pos>700030.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Evacuation>
</gml:featureMember>
<gml:featureMember>
 <anc:Ventilation gml:id="id1144eff1-d7b7-53a2-ac6c-2cfcb3b53d5c">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>secondaire</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id1144eff1-d7b7-53a2-ac6c-2cfcb3b53d5c.geom"><gml:pos>700006.0 6600005.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Ventilation>
</gml:featureMember>
<gml:featureMember>
 <anc:Environnement gml:id="id88d10c95-6a29-58d9-b189-1919dd6c1d7e">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>puits</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:EauConsommation>non</anc:EauConsommation>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id88d10c95-6a29-58d9-b189-1919dd6c1d7e.geom"><gml:pos>700031.0 6600006.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Environnement>
</gml:featureMember>
<gml:featureMember>
 <anc:Environnement gml:id="id60f25cf7-79aa-5d43-bdca-589fb0b15f32">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>arbre</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id60f25cf7-79aa-5d43-bdca-589fb0b15f32.geom"><gml:pos>700013.0 6600006.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Environnement>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id7e5d6bf0-5a28-5801-aa57-5aa2f4f09b6b">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#id7078ea2a-dcd0-5904-98cc-e78ac572bd26"/>
  <anc:ouvragefin xlink:href="#id726fd709-d13d-5d41-81d9-86cbc4a607ac"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id7e5d6bf0-5a28-5801-aa57-5aa2f4f09b6b.geom"><gml:posList>700000.0 6600003.56 700000.0 6600000.66</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id59ca2519-935e-57f2-a252-47c9946b15ef">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#id726fd709-d13d-5d41-81d9-86cbc4a607ac"/>
  <anc:ouvragefin xlink:href="#id2326b5ff-2306-5f32-8593-30859cac7d54"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id59ca2519-935e-57f2-a252-47c9946b15ef.geom"><gml:posList>700000.66 6600000.0 700004.236 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="idd1b3099b-2aa5-5ad7-ac48-8ea6cbc2121d">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#id2326b5ff-2306-5f32-8593-30859cac7d54"/>
  <anc:ouvragefin xlink:href="#id110928ed-57ac-5352-9ca5-cf3da64ea7ec"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idd1b3099b-2aa5-5ad7-ac48-8ea6cbc2121d.geom"><gml:posList>700007.764 6600000.0 700011.34 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="iddd0318af-d411-5a29-a02f-4b4a428324ba">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#id110928ed-57ac-5352-9ca5-cf3da64ea7ec"/>
  <anc:ouvragefin xlink:href="#idd97722d2-13d8-506f-9c3c-1a28c905535e"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="iddd0318af-d411-5a29-a02f-4b4a428324ba.geom"><gml:posList>700012.66 6600000.0 700015.115 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id4352afd1-1af5-5294-bd6b-df8b973e3c36">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#idd97722d2-13d8-506f-9c3c-1a28c905535e"/>
  <anc:ouvragefin xlink:href="#idb79fa66c-e3ba-5b6f-bbfd-dbcda9929f4a"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id4352afd1-1af5-5294-bd6b-df8b973e3c36.geom"><gml:posList>700020.885 6600000.0 700023.34 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="idcbbb2fbc-0f54-5437-98a4-038c625f010d">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#idb79fa66c-e3ba-5b6f-bbfd-dbcda9929f4a"/>
  <anc:ouvragefin xlink:href="#id745cae40-e6a0-572e-b095-1498f6d687fa"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idcbbb2fbc-0f54-5437-98a4-038c625f010d.geom"><gml:posList>700024.66 6600000.0 700029.1 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="idf80830b4-3d56-5fd0-93cb-a8e5957480c3">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:ouvragedebut xlink:href="#id2326b5ff-2306-5f32-8593-30859cac7d54"/>
  <anc:ouvragefin xlink:href="#id1144eff1-d7b7-53a2-ac6c-2cfcb3b53d5c"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>ventilation</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idf80830b4-3d56-5fd0-93cb-a8e5957480c3.geom"><gml:posList>700006.0 6600000.86 700006.0 6600005.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:GeometrieSupplementaire gml:id="idacbc987c-5600-5df4-b62c-b7927e994c06">
  <anc:Surface2D><gml:Polygon srsName="EPSG:2154" srsDimension="2" gml:id="idacbc987c-5600-5df4-b62c-b7927e994c06.geom"><gml:exterior><gml:LinearRing><gml:posList>700014.8 6599996.8 700021.2 6599996.8 700021.2 6600003.2 700014.8 6600003.2 700014.8 6599996.8</gml:posList></gml:LinearRing></gml:exterior></gml:Polygon></anc:Surface2D>
 </anc:GeometrieSupplementaire>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="idnouveau-regard">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
  <anc:Organisme>SPANC fictif</anc:Organisme>
  <anc:DateDessin>2026-03-10</anc:DateDessin>
  <anc:Type>type_nouveau</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="idnouveau-regard.geom"><gml:pos>700000.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:ClasseNouvelle gml:id="idnouvelle-classe">
  <anc:filiere xlink:href="#id16a730de-de1c-51da-ac16-0e3f00f49d18"/>
 </anc:ClasseNouvelle>
</gml:featureMember>
</gml:FeatureCollection>
