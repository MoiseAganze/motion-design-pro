# REVIEW — HOSPITALIS, film de présentation

Passe de revue après `check` (ok, 0 erreur) et planches `snapshot` de 2 s à 176,1 s, plus les fondus (26,6 · 56,8 · 78,3 · 152,0 · 163,05 s).

## Mesures

| Contrôle | Résultat |
|---|---|
| `check --json` | ok · lint 0 erreur · runtime, layout, motion, contraste, craft, audio : 0 |
| Avertissements restants (gardés volontairement) | `nested_media_start_basis_ambiguous` ×21 (les `data-media-start` sont en temps de prise, voulu) ; `nested_structure` sur les fondus de sous-titres ; `svg_round_cap` du tracé ECG du logo (le logo officiel a des bouts arrondis) ; compteurs pilotés par `onUpdate` (déterministes au seek, vérifiés) |
| Durée | 176,2 s (2:56,2) |
| Texte le plus petit | 28 px (kickers, étiquettes, crédits) ; titres 72 px ; sous-titres 34 px |
| Temps de lecture | chaque sous-titre ≥ 1,1 s et calé sur la phrase ; chaque étiquette ≥ 1,6 s |
| Clignotements | aucun : toutes les apparitions sont des fondus ≥ 0,3 s, pas d’alternance rapide |
| Fichier final | `renders/hospitalis_presentation_1080p60.mp4` · H.264 1920×1080 · 60 i/s (10 572 images) · AAC 48 kHz stéréo · 176,2 s · 110,8 Mo |
| Son du fichier final | −17,8 LUFS intégré, crête vraie −1,0 dBFS, LRA 10,6 LU |

## Lecture des plans clés (comme un inconnu)

- **0:03** Ligne ECG rouge sur fond bleu nuit → « Chaque minute compte. » : lisible, centré.
- **0:12** Logo officiel (croix rouge, ECG, orbite bleue) + HOSPITALIS + signature : net.
- **0:25** Portable 3D, zoom sur la fenêtre de reconnaissance faciale réelle, étiquette reliée par un trait : lisible.
- **0:40** Tableau de bord du Dr Mbenga, compteurs 320 / 9 / 12 / 18 qui défilent sur la voix.
- **1:00** Identification par HID, carte patient : l’étiquette « Patient retrouvé » ne masque pas la carte.
- **1:20** Alerte d’allergie Pénicilline, étiquette rouge : le moment fort de sécurité se lit seul.
- **1:32** Mosaïque des quatre services autour du logo : se comprend sans la voix.
- **1:52** Reçu « SOLDÉE » avec QR.
- **2:18** Bandeau hors ligne orange visible, étiquette « Mode hors ligne ».
- **2:35** Résumé MY HEALTH avec QR.
- **2:50** Logo final + signature + crédits.

Avec la voix coupée, la suite des images raconte encore : problème → logo → connexion → données → patient → soin → services → paiement → innovations → patient → logo.

## Notes traitées

- P0 · anneaux de clic et deuxième orbite visibles avant leur temps → `tl.set` + `tl.to`. Corrigé.
- P0 · écran noir d’une image pendant les fondus entre prises → le segment précédent joue sous le suivant. Corrigé.
- P0 · sous-titres décalés en S8 et S10 → association phrase/segment stricte. Corrigé.
- P1 · portable visible en bas du cadre pendant l’intro → départ à y 1250. Corrigé.
- P1 · ECG final qui dépassait le logo → battements recalés. Corrigé.
- P1 · textes sous 28 px, particules floutées (coût de rendu) → corrigés.
- P2 · chevauchement de déplacements du curseur → raccourcis.

## Limites connues

- Rendu en **1080p60**, pas en 4K : les captures source sont en 1440 × 900 ; un 4K serait un agrandissement sans gain de netteté.
- Le son a été **mesuré, pas écouté** (pas de sortie audio ici) : à vérifier à l’oreille, en particulier les raccords de la boucle musicale (20,67 → 60,10 s, calés sur les temps) et le niveau des clics.
- Les données affichées sont celles du prototype (démonstration).
