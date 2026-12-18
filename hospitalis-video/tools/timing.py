"""Voice placement (the film's clock) and caption text."""

TOTAL = 176.2

# Scene slots (film seconds)
SCENES = [
    ('s01', 0.0, 19.0), ('s02', 19.0, 16.0), ('s03', 35.0, 14.0), ('s04', 49.0, 19.0),
    ('s05', 68.0, 19.0), ('s06', 87.0, 16.0), ('s07', 103.0, 15.0), ('s08', 118.0, 25.0),
    ('s09', 143.0, 15.0), ('s10', 158.0, 18.2),
]

# Voice segments of take A: (name, speech_start, speech_end, film offset) ; film = take + offset
VO = [
    ('v01', 0.11, 14.39, 2.50),
    ('v02', 15.53, 24.72, 4.57),
    ('v03', 25.67, 32.54, 10.13),
    ('v04', 33.63, 43.75, 18.85),
    ('v05', 45.33, 56.42, 25.67),
    ('v06', 57.52, 64.93, 30.48),
    ('v07', 66.39, 71.89, 42.41),
    ('v08', 72.88, 74.04, 46.12),
    ('v09', 74.29, 76.55, 50.31),
    ('v10', 76.95, 78.55, 53.25),
    ('v11', 79.19, 80.30, 55.11),
    ('v12', 81.39, 84.61, 56.21),
    ('v13', 85.63, 92.43, 60.37),
    ('v14', 92.65, 100.37, 70.35),
]

# Captions: (take start, take end, text) — text is the final script, timing from the voice
CAPS = [
    (0.11, 2.84, "Dans nos hôpitaux, chaque minute compte."),
    (2.95, 7.48, "Dossiers papier, files d’attente, paiements, urgences…"),
    (7.59, 9.56, "Et si tout était enfin connecté ?"),
    (9.67, 13.35, "Voici HOSPITALIS, la plateforme hospitalière intelligente,"),
    (13.35, 14.39, "pensée pour la RDC."),
    (15.53, 19.44, "Mot de passe, reconnaissance faciale ou QR Code :"),
    (19.55, 22.76, "chaque professionnel se connecte en toute sécurité,"),
    (22.87, 24.72, "avec des accès adaptés à son rôle."),
    (25.67, 28.56, "Dès la connexion, une vue d’ensemble claire :"),
    (28.67, 32.54, "patients, rendez-vous, lits disponibles, examens en attente."),
    (33.63, 35.89, "Chaque patient possède un dossier unique"),
    (35.89, 38.29, "et un identifiant HOSPITALIS."),
    (38.63, 40.85, "Fini les doublons : on le retrouve en un instant,"),
    (40.85, 43.75, "par son visage, son QR Code ou son identifiant."),
    (45.35, 49.11, "En consultation, l’assistant IA prépare la synthèse,"),
    (49.23, 52.16, "et le système détecte automatiquement les allergies"),
    (52.16, 54.44, "et les interactions médicamenteuses."),
    (54.55, 56.42, "Le médecin garde toujours la décision."),
    (57.55, 61.36, "Rendez-vous, lits, laboratoire, pharmacie :"),
    (61.47, 64.93, "tous les services travaillent sur la même information, en temps réel."),
    (66.43, 69.67, "Le paiement se fait par Mobile Money ou par carte,"),
    (69.67, 71.89, "avec un reçu électronique instantané."),
    (72.88, 74.04, "File d’attente intelligente,"),
    (74.29, 76.55, "alertes d’urgence avec escalade automatique,"),
    (76.95, 78.55, "suivi des patients à distance,"),
    (79.19, 79.66, "prévisions…"),
    (81.39, 82.56, "Et même sans Internet,"),
    (82.96, 84.61, "HOSPITALIS continue de fonctionner."),
    (85.67, 87.74, "Et le patient aussi a son espace :"),
    (87.78, 91.20, "rendez-vous, paiements, résultats et carnet de santé,"),
    (91.26, 92.43, "toujours à portée de main."),
    (92.65, 93.44, "HOSPITALIS."),
    (94.04, 97.76, "Une gestion hospitalière intelligente, connectée et sécurisée."),
    (98.48, 100.37, "Soigner aujourd’hui, mieux demain."),
]


def film(take_t):
    """Map a voice take time to film time using the segment that contains it (else the nearest one)."""
    for name, a, b, off in VO:
        if a - 0.05 <= take_t <= b + 0.05:
            return take_t + off
    best = min(VO, key=lambda v: min(abs(take_t - v[1]), abs(take_t - v[2])))
    return take_t + best[3]


def caption_windows():
    out = []
    for i, (a, b, text) in enumerate(CAPS):
        s, e = film(a) - 0.08, film(b) + 0.35
        if i + 1 < len(CAPS):
            e = min(e, film(CAPS[i + 1][0]) - 0.12)
        out.append((round(s, 3), round(e, 3), text))
    return out
