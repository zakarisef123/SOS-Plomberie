# SOS France Dépannage, plombier dans le Morbihan

Site statique (HTML, CSS, JS, sans dépendance) : 7 services, 249 communes, 6 secteurs, carte interactive, guides, FAQ.

## Modifier le site

- Textes, prix, téléphone, numéro WhatsApp : `tools/contenu.py`
- Gabarits des pages : `tools/build.py`, puis `python3 tools/build.py` pour tout régénérer
- Style et interactions : `assets/site.css`, `assets/site.js`
- Carte : `tools/carte.py` (contours officiels geo.api.gouv.fr), à relancer seulement si les secteurs changent
- Logo : `assets/logo.svg` (fond clair), `assets/logo-clair.svg` (fond sombre)

Ne pas modifier les fichiers `index.html` à la main : ils sont réécrits par `build.py`.

## Mise en ligne (Netlify)

`netlify.toml` lance `build.py`. Netlify fournit l'adresse du site (`URL`) : les balises canoniques, `sitemap.xml`,
`robots.txt` et les liens de `llms.txt` prennent alors le vrai domaine. En local : `SITE_URL=https://exemple.fr python3 tools/build.py`.
Le formulaire `demande` utilise Netlify Forms. Après la première mise en ligne : Netlify > Forms > activer la détection,
puis Notifications > Email, et saisir l'adresse qui reçoit les demandes (jusqu'à 3 photos, réduites avant l'envoi).

## Référencement

- `llms.txt`, `llms-full.txt` et `robots.txt` sont générés à partir des mêmes textes que les pages.
- Les 249 communes sont proposées à Google. Pour masquer les plus petites, changer `SEUIL_INDEX` dans `build.py`.

## À compléter par l'entreprise

- Prix de départ (`PRIX`) : indicatifs, repris de Plombi Express, à valider pour le Morbihan.
- Identité de l'entreprise (`SOCIETE`, `ADRESSE`, `SIREN`, `SIRET` dans `tools/contenu.py`), puis mentions légales : assureur, médiateur de la consommation, numéro de TVA (`[À COMPLÉTER]`).
- Téléphone et adresse propres au Morbihan, s'il y en a.
