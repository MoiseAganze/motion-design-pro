# Revue — Démo CMKS

Film : 20 chapitres, 487 s (8 min 07), 1920×1080, 30 i/s.
Voix : ElevenLabs, voix GoEy5CmodqJy0T9AxjLk (eleven_v4), un fichier par chapitre.
Musique : ElevenLabs Music, instrumentale, bouclée avec fondus croisés, à 13 %.
Effets sonores : bibliothèque media-use (voir `assets/sfx/CREDITS.md`).

## Vérifications
- `check --json` : ok. 0 erreur de lint, d'exécution, de mise en page, de mouvement ou d'audio.
- Avertissements restants, acceptés :
  - `text_below_floor` (20) : étiquettes de schéma et tags entre 22 et 26 px. Lisibles sur un écran 1080p ; ce sont des légendes, pas du texte à lire.
  - `contrast_aa_failure` (1) : numéro du panneau de transition pendant son glissement (transitoire).
  - `clip_media_fit` (2) : écart de 0,05 s entre la voix et sa case (sans effet).
- Contrôle image par image (feuilles de contact) de toutes les scènes à 30, 60 et 95 % de chaque narration.

## Corrections faites pendant la revue
- c17 : classe `.v` en conflit avec la pastille violette → `.nv`, chiffre à 64 px ; icônes des lignes « Résultats à lire » dimensionnées (elles remplissaient l'écran).
- c15 : flèches du pipeline recentrées sous les cartes ; boucle « Corriger, puis renvoyer » reliée à « Transmise » ; facture entrée après la sortie des colonnes.
- `draw()` : le tracé reste invisible jusqu'à son départ (plus de point parasite).
- c02, c07, c10 : temps de lecture allongés (statuts d'exécution, ligne « Annulé », compte rendu, alertes de stock).
- Effet sonore final coupé à la fin du film.

## Points à valider par le client
Les exemples chiffrés (montants, 80/20, compteurs de séances, recettes) sont illustratifs.
Les choix par défaut retenus sont listés dans `SCRIPT.md` et dans le message de livraison.
