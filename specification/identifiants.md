# Identifiants

## Règles obligatoires

Les outils de conversion refusent un fichier qui ne les suit pas.

- Chaque objet a un `id` **unique** dans le fichier.
- Un `id` s'écrit avec des lettres sans accent, des chiffres, « - », « _ » et « . ». QGIS et SchémANC créent un GUID.
- Si un objet s'appelle `X`, aucun objet ne s'appelle `X.geom` : ce nom est réservé à sa géométrie dans le GML.
- Dans le GML, `gml:id` vaut `id` suivi de l'`id` du GeoPackage, car un identifiant XML ne commence pas par un chiffre. Un lien s'écrit `xlink:href="#id…"`.

## Recommandations

- **Garder l'identifiant reçu** et le renvoyer tel quel : le destinataire retrouve ses objets, même déplacés ou corrigés.
- **Donner un nouvel identifiant à chaque nouvel objet**, y compris à un objet projeté qui remplacerait un existant.
- `numero` est le numéro interne d'un service : ce n'est pas un identifiant. Quand les identifiants diffèrent, le même `numero` et le même `insee_commune`, tous deux remplis, désignent la même filière ([règles d'import](conformite.md#suppressions-import-et-fusion)).
