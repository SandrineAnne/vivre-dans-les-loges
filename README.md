# Vivre dans les Loges — prototype

Prototype de démonstration d'un portail d'accueil des nouveaux arrivants et nouveaux salariés de la Communauté de communes des Loges (20 communes du Loiret, entre Loire et forêt d'Orléans), réalisé par les services du Département du Loiret pour être présenté à la Communauté de communes. **Ce n'est pas un service officiel.** L'univers visuel s'inspire de la charte de la Communauté de communes (couleurs, police) sans en reprendre le logo.

Le visiteur tape sa future adresse : écoles et collège de secteur, lycées de la métropole voisine, santé, commerces, transports, temps de trajet vers Orléans en voiture et en car Rémi, trains pour Paris, balades, sorties, entreprises qui recrutent et prix du logement s'affichent, chacun avec sa source.

## Comment ça marche

- `site/` : le site, uniquement des fichiers fixes (aucun serveur, aucune base de données, aucun service tiers).
- `robot/` : scripts Python (bibliothèque standard seulement) qui relisent chaque nuit les sources ouvertes.
- `.github/workflows/mise-a-jour.yml` : chaque nuit, GitHub lance les scripts, enregistre les données du jour et publie le site sur GitHub Pages. Si une source ne répond pas, la version de la veille est gardée et le propriétaire du dépôt reçoit un courriel.
- `outils/` : versions de travail des scripts qui ont construit le site (données de référence, textes, visite). Ils ne tournent pas sur GitHub.

## Réglages (une seule fois)

1. **Settings → Pages** : « Source » = **GitHub Actions**.
2. **Settings → Secrets and variables → Actions** :

| Nom | Type | Contenu |
|---|---|---|
| `DATATOURISME_KEY` | Secret | Clé API DATAtourisme |
| `FT_CLIENT_ID` | Secret | Identifiant client de l'application France Travail |
| `FT_CLIENT_SECRET` | Secret | Clé secrète de l'application France Travail |
| `FT_OFFRES` | Variable | `oui` seulement quand France Travail aura accordé l'accès à l'API Offres d'emploi |

Les clés ne doivent jamais être écrites dans un fichier du dépôt.

## Mettre à jour à la main

Onglet **Actions** → « Mise à jour des données et publication » → **Run workflow**.

## Ce que la Communauté de communes tiendrait à jour

Textes d'accueil, anecdotes, référents, dates des rencontres, témoignages. Le détail est dans l'onglet « Coulisses » du site.

## Sources et licences

Données publiques sous Licence Ouverte Etalab 2.0 (Base adresse nationale, IGN, Éducation nationale, Assurance maladie, FINESS, Hub'eau, Rémi, SNCF, service-public.fr, Arcep, Géorisques, DVF, carte des loyers, ADEME, France Travail, DATAtourisme, RNA) ; OpenStreetMap © contributeurs OpenStreetMap, ODbL ; fond Plan IGN © IGN ; vues 360° Panoramax ; photos Wikimedia Commons (auteurs et licences indiqués sur le site). Bibliothèques Leaflet (BSD-2) et Pannellum (MIT) ; polices Raleway et Open Sans (SIL Open Font License 1.1).
