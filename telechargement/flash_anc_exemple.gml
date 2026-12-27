<?xml version="1.0" encoding="UTF-8"?>
<gml:FeatureCollection xmlns:gml="http://www.opengis.net/gml/3.2" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:anc="https://github.com/Cartoyoyo/Flash-ANC/gml/0.3" xsi:schemaLocation="https://github.com/Cartoyoyo/Flash-ANC/gml/0.3 flash_anc.xsd" gml:id="Flash-ANC">
<gml:featureMember>
 <anc:Metadonnees gml:id="Metadonnees">
  <anc:DateCreation>2026-12-26</anc:DateCreation>
  <anc:Producteur>Exemple fictif</anc:Producteur>
  <anc:VersionModele>0.3</anc:VersionModele>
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
 <anc:Filiere gml:id="id303a5c7b-e9ff-5c97-b1a7-744edfb862eb">
  <anc:Numero>EX-2</anc:Numero>
  <anc:NaturePlan>schema_indicatif</anc:NaturePlan>
  <anc:DessinePar>prestataire</anc:DessinePar>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:CodeInsee>00000</anc:CodeInsee>
  <anc:CapaciteEH>5</anc:CapaciteEH>
  <anc:Commentaire>Exemple fictif : micro-station et zone d'infiltration</anc:Commentaire>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id303a5c7b-e9ff-5c97-b1a7-744edfb862eb.geom"><gml:pos>699996.0 6599986.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Filiere>
</gml:featureMember>
<gml:featureMember>
 <anc:Filiere gml:id="idb412cd50-ffc8-5889-8ea2-cdd7f32e8238">
  <anc:Numero>EX-3</anc:Numero>
  <anc:NaturePlan>schema_indicatif</anc:NaturePlan>
  <anc:DessinePar>bureau_etudes</anc:DessinePar>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:CodeInsee>00000</anc:CodeInsee>
  <anc:CapaciteEH>5</anc:CapaciteEH>
  <anc:Commentaire>Exemple fictif : fosse toutes eaux et tranchées d'épandage</anc:Commentaire>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="idb412cd50-ffc8-5889-8ea2-cdd7f32e8238.geom"><gml:pos>699996.0 6599971.0</gml:pos></gml:Point></anc:Geometrie>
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
 <anc:Regard gml:id="id24d6831c-6a08-5a9b-bcf3-0305e3b4ef58">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>visite</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id24d6831c-6a08-5a9b-bcf3-0305e3b4ef58.geom"><gml:pos>700000.0 6599986.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="id4c2f51a0-149e-5bd3-8e1f-936f31d87a85">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>prelevement</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id4c2f51a0-149e-5bd3-8e1f-936f31d87a85.geom"><gml:pos>700014.0 6599986.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="idea4faf24-400d-5b52-80ac-90a3962ce1d7">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>visite</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="idea4faf24-400d-5b52-80ac-90a3962ce1d7.geom"><gml:pos>700000.0 6599971.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Regard>
</gml:featureMember>
<gml:featureMember>
 <anc:Regard gml:id="id801ea6b5-26f5-50f5-bcac-3adf4f7f3853">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>repartition</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id801ea6b5-26f5-50f5-bcac-3adf4f7f3853.geom"><gml:pos>700012.0 6599971.0</gml:pos></gml:Point></anc:Geometrie>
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
  <anc:Materiau>pe</anc:Materiau>
  <anc:Volume uom="m3">3.0</anc:Volume>
  <anc:AnneePose>2012</anc:AnneePose>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id2326b5ff-2306-5f32-8593-30859cac7d54.geom"><gml:pos>700006.0 6600000.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Pretraitement>
</gml:featureMember>
<gml:featureMember>
 <anc:Pretraitement gml:id="id403548aa-c05b-5df0-9e2d-a2bae327b19e">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>fosse_toutes_eaux_prefiltre</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:Materiau>beton</anc:Materiau>
  <anc:Volume uom="m3">3.0</anc:Volume>
  <anc:AnneePose>2008</anc:AnneePose>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id403548aa-c05b-5df0-9e2d-a2bae327b19e.geom"><gml:pos>700006.0 6599971.0</gml:pos></gml:Point></anc:Geometrie>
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
 <anc:Traitement gml:id="id4390658a-2d6d-517d-9751-ba58c563108e">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:geometriesupplementaire xlink:href="#id43dd26f4-ddfd-59c9-a438-be3146a3963e"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>tranchees_epandage</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:AnneePose>2008</anc:AnneePose>
  <anc:NombreTranchees>3</anc:NombreTranchees>
  <anc:LongueurTranchee uom="m">15.0</anc:LongueurTranchee>
  <anc:LargeurTranchee uom="m">0.5</anc:LargeurTranchee>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id4390658a-2d6d-517d-9751-ba58c563108e.geom"><gml:pos>700022.0 6599971.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:Traitement>
</gml:featureMember>
<gml:featureMember>
 <anc:DispositifAgree gml:id="id64cd491e-901d-54dc-8f7e-f91bc8fc68a0">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:CapaciteEH>5</anc:CapaciteEH>
  <anc:Type>microstation</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:AnneePose>2019</anc:AnneePose>
  <anc:Fabricant>EXEMPLE</anc:Fabricant>
  <anc:Modele>EXEMPLE 5 EH</anc:Modele>
  <anc:NumeroAgrement>EXEMPLE-0001</anc:NumeroAgrement>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id64cd491e-901d-54dc-8f7e-f91bc8fc68a0.geom"><gml:pos>700007.0 6599986.0</gml:pos></gml:Point></anc:Geometrie>
 </anc:DispositifAgree>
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
 <anc:Evacuation gml:id="id76341066-c5f1-5066-b10b-144df6774be5">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>zone_infiltration</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:Superficie uom="m2">20.0</anc:Superficie>
  <anc:Milieu>sol</anc:Milieu>
  <anc:Taille uom="m">5.0</anc:Taille>
  <anc:Geometrie><gml:Point srsName="EPSG:2154" srsDimension="2" gml:id="id76341066-c5f1-5066-b10b-144df6774be5.geom"><gml:pos>700022.0 6599986.0</gml:pos></gml:Point></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id7e5d6bf0-5a28-5801-aa57-5aa2f4f09b6b.geom"><gml:posList>700000.0 6600005.0 700000.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id59ca2519-935e-57f2-a252-47c9946b15ef.geom"><gml:posList>700000.0 6600000.0 700006.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idd1b3099b-2aa5-5ad7-ac48-8ea6cbc2121d.geom"><gml:posList>700006.0 6600000.0 700012.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="iddd0318af-d411-5a29-a02f-4b4a428324ba.geom"><gml:posList>700012.0 6600000.0 700018.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id4352afd1-1af5-5294-bd6b-df8b973e3c36.geom"><gml:posList>700018.0 6600000.0 700024.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idcbbb2fbc-0f54-5437-98a4-038c625f010d.geom"><gml:posList>700024.0 6600000.0 700030.0 6600000.0</gml:posList></gml:LineString></anc:Geometrie>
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
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="idf80830b4-3d56-5fd0-93cb-a8e5957480c3.geom"><gml:posList>700006.0 6600000.0 700006.0 6600005.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id88be46a0-940f-5c14-9f20-6a1a97c1d99f">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:ouvragedebut xlink:href="#id24d6831c-6a08-5a9b-bcf3-0305e3b4ef58"/>
  <anc:ouvragefin xlink:href="#id64cd491e-901d-54dc-8f7e-f91bc8fc68a0"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id88be46a0-940f-5c14-9f20-6a1a97c1d99f.geom"><gml:posList>700000.0 6599986.0 700007.0 6599986.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id3e48ff35-e6ab-55ef-8af5-29bf586a6e94">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:ouvragedebut xlink:href="#id64cd491e-901d-54dc-8f7e-f91bc8fc68a0"/>
  <anc:ouvragefin xlink:href="#id4c2f51a0-149e-5bd3-8e1f-936f31d87a85"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id3e48ff35-e6ab-55ef-8af5-29bf586a6e94.geom"><gml:posList>700007.0 6599986.0 700014.0 6599986.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id5ffc4d71-ec79-5f6b-b132-0c057a37e1a8">
  <anc:filiere xlink:href="#id303a5c7b-e9ff-5c97-b1a7-744edfb862eb"/>
  <anc:ouvragedebut xlink:href="#id4c2f51a0-149e-5bd3-8e1f-936f31d87a85"/>
  <anc:ouvragefin xlink:href="#id76341066-c5f1-5066-b10b-144df6774be5"/>
  <anc:Organisme>Entreprise fictive</anc:Organisme>
  <anc:DateDessin>2026-04-21</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Constat>vu</anc:Constat>
  <anc:Statut>en_service</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id5ffc4d71-ec79-5f6b-b132-0c057a37e1a8.geom"><gml:posList>700014.0 6599986.0 700022.0 6599986.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="ideec70e5c-049a-5643-a436-a91ba8ec935e">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:ouvragedebut xlink:href="#idea4faf24-400d-5b52-80ac-90a3962ce1d7"/>
  <anc:ouvragefin xlink:href="#id403548aa-c05b-5df0-9e2d-a2bae327b19e"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="ideec70e5c-049a-5643-a436-a91ba8ec935e.geom"><gml:posList>700000.0 6599971.0 700006.0 6599971.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id21531fae-91a3-5c83-b47b-6238c40796ef">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:ouvragedebut xlink:href="#id403548aa-c05b-5df0-9e2d-a2bae327b19e"/>
  <anc:ouvragefin xlink:href="#id801ea6b5-26f5-50f5-bcac-3adf4f7f3853"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id21531fae-91a3-5c83-b47b-6238c40796ef.geom"><gml:posList>700006.0 6599971.0 700012.0 6599971.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:Canalisation gml:id="id3e2a5c2e-0e3f-5291-bbc3-6a5784a37485">
  <anc:filiere xlink:href="#idb412cd50-ffc8-5889-8ea2-cdd7f32e8238"/>
  <anc:ouvragedebut xlink:href="#id801ea6b5-26f5-50f5-bcac-3adf4f7f3853"/>
  <anc:ouvragefin xlink:href="#id4390658a-2d6d-517d-9751-ba58c563108e"/>
  <anc:Organisme>Bureau d'études fictif</anc:Organisme>
  <anc:DateDessin>2026-05-05</anc:DateDessin>
  <anc:Type>eaux_usees</anc:Type>
  <anc:Statut>projete</anc:Statut>
  <anc:TypeReseau>assaeu</anc:TypeReseau>
  <anc:Sens>trace</anc:Sens>
  <anc:Geometrie><gml:LineString srsName="EPSG:2154" srsDimension="2" gml:id="id3e2a5c2e-0e3f-5291-bbc3-6a5784a37485.geom"><gml:posList>700012.0 6599971.0 700022.0 6599971.0</gml:posList></gml:LineString></anc:Geometrie>
 </anc:Canalisation>
</gml:featureMember>
<gml:featureMember>
 <anc:GeometrieSupplementaire gml:id="idacbc987c-5600-5df4-b62c-b7927e994c06">
  <anc:Surface2D><gml:Polygon srsName="EPSG:2154" srsDimension="2" gml:id="idacbc987c-5600-5df4-b62c-b7927e994c06.geom"><gml:exterior><gml:LinearRing><gml:posList>700014.8 6599996.8 700021.2 6599996.8 700021.2 6600003.2 700014.8 6600003.2 700014.8 6599996.8</gml:posList></gml:LinearRing></gml:exterior></gml:Polygon></anc:Surface2D>
 </anc:GeometrieSupplementaire>
</gml:featureMember>
<gml:featureMember>
 <anc:GeometrieSupplementaire gml:id="id43dd26f4-ddfd-59c9-a438-be3146a3963e">
  <anc:Surface2D><gml:Polygon srsName="EPSG:2154" srsDimension="2" gml:id="id43dd26f4-ddfd-59c9-a438-be3146a3963e.geom"><gml:exterior><gml:LinearRing><gml:posList>700013.0 6599966.5 700031.0 6599966.5 700031.0 6599975.5 700013.0 6599975.5 700013.0 6599966.5</gml:posList></gml:LinearRing></gml:exterior></gml:Polygon></anc:Surface2D>
 </anc:GeometrieSupplementaire>
</gml:featureMember>
</gml:FeatureCollection>
