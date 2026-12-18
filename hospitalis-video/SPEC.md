# HOSPITALIS — film de présentation (SPEC)

GOAL:    le spectateur (direction d'hôpital, partenaires, investisseurs en RDC) sort convaincu que HOSPITALIS
         relie tout l'hôpital — et qu'il a vu le vrai produit fonctionner, pas une maquette.
OUTPUT:  HyperFrames, 1920 x 1080, 60 fps, MP4 H.264 + AAC.
TIME:    176.2 s x 60 = 10 572 frames. Musique 107.7 BPM -> 0.557 s/temps = 33.4 frames/temps, 2.23 s/mesure.
         La voix est l'horloge : chaque scène démarre ~0.5 s avant son mot d'ancrage.

LOOK:
- Sol : dégradé bleu nuit radial — centre #12306f, bords #040a1f ; reflet de sol (laptop inversé, opacité 0.18,
  masque dégradé sur 260 px) ; vignette 18 % ; grain 0 (UI nette).
- Encre : blanc #ffffff pour les titres, #c9d6ff à 80 % pour les sur-titres.
- Accent : rouge #E0242D — uniquement la courbe « swoosh », le tracé ECG, le trait sous un mot-clé de titre.
  Bleu #1F4FE0 — puces des étiquettes flottantes, orbite du logo. Navy #0C2566 — fonds de cartes d'étiquette.
- Typo : Plus Jakarta Sans (fichier dans assets/fonts). Titres 800, 72 px (6.7 % de la hauteur), tracking -2 %.
  Sur-titre 600, 22 px, tracking +14 %, majuscules. Étiquettes 600, 26 px. Sous-titres 600, 34 px.
- Médium : vrai produit (captures écran 2880x1800 de https://hospitalis-eta.vercel.app) dans un ordinateur
  portable construit en CSS 3D : capot aluminium #c7ccd6 -> #8d94a3, bordure noire 18 px, rayon 26 px,
  encoche caméra ; base en perspective (rotateX 82°), ombre de contact 0.55, flou 40 px.
- Lumière : key haut-gauche (reflet diagonal sur l'écran à 7 %), halo bleu derrière le laptop (#1F4FE0 à 22 %, flou 160 px).

OBJECTS:
- Laptop (MacBook-like) : écran 16:10 = 1440x900 CSS px, affiché à 1120 px de large en plan large.
- Logo HOSPITALIS : SVG officiel de l'app (croix rouge dégradé #ff4d55->#c8141e, tracé ECG blanc, orbite bleue).
- Curseur : flèche blanche bord navy 2 px, 30 px (espace écran), ombre ; halo de clic = anneau #1F4FE0 26->70 px, 0.45 s.
- Étiquette flottante : pastille navy #0C2566 à 92 %, texte blanc 26 px, point bleu #1F4FE0 + filet 2 px vers l'ancre.

MOTION:
- Caméra : power2.inOut, 0.9–1.4 s par mouvement ; push vers l'écran = scale 1.6–2.3 ; retour plan large.
  Rotation 3D du laptop : rotateY entre -16° et +12°, rotateX 4–8°.
- Entrées de titres : masque (clip-path inset) 0.6 s expo.out + glissement 24 px ; sorties 0.3 s power3.in.
- Étiquettes : apparition scale 0.85->1 + fondu 0.35 s back.out(1.4) sur la position seulement ; filet qui se trace 0.3 s.
- Compteurs : 0 -> valeur réelle en 1.1 s power3.out.
- Curseur : trajets réels enregistrés (easeInOutCubic = power2.inOut), pas de dérive.

SHOTS (temps du film):
1. 0.0–19.0  Intro : fond + particules ; « Chaque minute compte » ; 4 mots-problèmes dispersés ;
   ils se relient ; l'ECG rouge traverse et dessine la croix -> logo complet sur « Hospitalis » (12.4 s) ;
   wordmark + « Soigner aujourd'hui, mieux demain » ; le laptop monte, l'écran s'allume sur la page de connexion.
2. 19.0–35.0 Connexion sécurisée : onglet biométrique -> reconnaissance faciale (zoom sur le scan) -> QR Code ->
   Hospitalis ID -> saisie j.mbenga -> Se connecter.
3. 35.0–49.0 Tableau de bord : « Bonjour Dr. Jean Mbenga », compteurs 320 / 9 / 12 / 18 sur les mots de la voix,
   graphique d'activité, accès rapides, activités récentes. -> wipe swoosh rouge.
4. 49.0–68.0 Patient & identité unique : liste, Identifier (FACE / QR / ID), carte HOSPITALIS ID de Marie,
   ouvrir le dossier, parcours patient, carte + QR. -> fondu caméra.
5. 68.0–87.0 Consultation & IA : saisie, synthèse IA (machine à écrire), alerte allergie Pénicilline/Amoxicilline,
   demandes d'examens. -> zoom à travers l'écran.
6. 87.0–103.0 Parcours hospitalier : mosaïque de 4 écrans flottants (RDV, lits, labo publication, pharmacie délivrance).
7. 103.0–118.0 HOSPITALIS PAY : M-Pesa / Airtel / Orange, validation téléphone, reçu électronique + QR.
8. 118.0–143.0 Innovations : Smart Queue (ticket + écran), alerte d'urgence (compte à rebours, escalade),
   suivi à distance (valeur hors seuil), analyse prédictive, mode hors ligne puis resynchronisation.
9. 143.0–158.0 Espace patient : déconnexion, connexion HID + PIN, accueil Marie, ticket, RDV, paiement, carnet.
10. 158.0–176.2 Conclusion : recul caméra, écrans clés en 3D autour du laptop, convergence vers le logo,
   battement ECG lumineux, « HOSPITALIS — Soigner aujourd'hui, mieux demain », crescendo, fondu au noir.

SOUND:
- Voix : ElevenLabs, voice_id ozVFcYMzEYF561D1IKA0 (« Ilan »), eleven_multilingual_v2, prise A, découpée en 11 segments.
- Musique : « Heart of the Nile » — Geoff Harvey (Purple Planet Music), CC BY 4.0, 107.7 BPM, rallongée par
  une boucle de 72 temps calée sur les temps (20.67 s -> 60.10 s). Niveaux : intro 0 dB rel., sous la voix -18 dB,
  respirations entre sections -10 dB, crescendo final 0 dB, fondu 2 s.
- Effets : clics doux sur les vrais clics, whoosh sur les wipes (2 prises alternées), impact sur le logo final.

BANNED: écran inventé ; texte qui bouge pendant sa lecture ; titres qui dérivent après leur arrivée ;
  logo docké dans un coin ; tout centré ; tout en fondu ; cartes en verre ; numéros « 01 / 02 » ;
  coupes sèches entre sections ; clignotements.

QA: 2.0 (ECG), 12.8 (logo complet), 18.5 (laptop allumé), 26 (scan facial), 38 (compteurs), 55 (carte HID),
  74 (synthèse IA), 80 (alerte allergie), 95 (mosaïque), 110 (reçu QR), 124 (alerte urgence), 138 (hors ligne),
  150 (espace patient), 168 (logo final), 175.5 (noir).
