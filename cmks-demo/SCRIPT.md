# Script — Démo du fonctionnement du logiciel CMKS

Voix : ElevenLabs `GoEy5CmodqJy0T9AxjLk`. Un fichier audio par chapitre (`assets/voice/<id>.mp3`).

## c00 — Ouverture
Une patiente arrive au CMKS. En quelques minutes, son dossier va passer par la réception, la caisse, le médecin, l'imagerie, la pharmacie et la kinésithérapie. Voici comment le logiciel du CMKS fait circuler chaque information : sans papier perdu, et sans double saisie.

## c01 — Architecture et trois circuits
Le logiciel fonctionne en ligne, sur le cloud. Sur place, un serveur local prend le relais si internet coupe, puis tout se resynchronise automatiquement. Trois circuits y communiquent : le circuit administratif et financier, le circuit clinique et médical, et le circuit contractuel et comptable. Au centre de tout : un dossier patient unique.

## c02 — Le moteur
Tout repose sur une logique simple. Le patient possède un dossier unique. Chaque prise en charge ouvre un épisode, avec son motif, sa couverture et son autorisation. Et chaque épisode contient des actes : consultation, radio, analyse, séance, médicament. Chaque acte porte deux statuts : un statut financier, et un statut d'exécution. Règle d'or : un prestataire voit la demande dès qu'elle est prescrite, mais il ne réalise l'acte qu'avec le feu vert financier. Sauf en cas d'urgence.

## c03 — Rôles et paramétrage
Chaque utilisateur dispose de son propre espace de travail : réception, caisse, partenaires, médecins, kinésithérapeutes, infirmiers, laboratoire, imagerie, pharmacie, hébergement, sport, comptabilité et direction. L'administrateur crée les comptes et accorde les autorisations à la carte, selon les besoins. Tarifs, conventions, services, agendas, statuts : tout est paramétrable.

## c04 — Rendez-vous et accueil
Suivons madame K., assurée chez un partenaire, qui souffre du genou. Elle prend rendez-vous avec l'orthopédiste, sur un créneau libre de son agenda. La veille, un SMS lui rappelle sa visite. À son arrivée, la réception la retrouve par son nom, son téléphone ou son numéro de carte, et le système signale les doublons. Pour un nouveau patient, le dossier se crée une seule fois, avec photo et pièces scannées.

## c05 — Catégorie et couverture
Vient ensuite la catégorie : patient cash, partenaire avec portail, convention écrite, entreprise, abonné sport, ou urgence. Pour madame K., le chargé des partenaires vérifie ses droits sur le portail de l'assureur, puis enregistre le numéro de vérification. Pour une convention sans portail, le logiciel applique lui-même les règles déjà enregistrées. Un épisode de prise en charge s'ouvre.

## c06 — Tarification et caisse
La tarification est automatique. Selon la prestation, la catégorie et la convention, le système calcule la part du partenaire et la part du patient. Personne ne saisit de prix à la main. Ici, quatre-vingts pour cent sont couverts. Madame K. règle ses vingt pour cent à la caisse : espèces, mobile money, carte ou virement. Le reçu est numéroté, l'acte passe au vert, et elle apparaît automatiquement dans la file d'attente de l'orthopédiste.

## c07 — Tri et consultation
L'infirmier prend ses constantes. Puis l'orthopédiste ouvre son espace : les rendez-vous du jour, les patients payés, en attente, reportés ou annulés. Il consulte les antécédents, saisit l'anamnèse et l'examen clinique, puis pose son diagnostic : une entorse du genou est suspectée.

## c08 — Prescriptions et routage
Il prescrit en un seul geste : une radio, des antalgiques et douze séances de kinésithérapie. Chaque prescription part automatiquement vers le bon service : l'imagerie, la pharmacie, la kinésithérapie. Selon les cas, aussi le laboratoire, les soins infirmiers, l'hébergement ou le sport. Chaque service est notifié, mais la demande reste orange tant que le financement n'est pas validé.

## c09 — Validation financière des prescriptions
Madame K. repasse à la caisse pour sa part de la radio et des médicaments : ces actes passent au vert. Pour les douze séances, le chargé des partenaires envoie une demande d'accord à l'assureur. Prescription, autorisation et paiement restent toujours trois choses distinctes.

## c10 — Exécution par les services
Chaque service travaille dans son espace. L'imagerie réalise la radio et joint son compte rendu. La pharmacie délivre les médicaments, et le stock se met à jour tout seul, avec des alertes de rupture et de péremption. Au laboratoire, le prélèvement est étiqueté, les résultats sont saisis, et les valeurs anormales signalées. Chaque acte est alors marqué : réalisé, partiellement réalisé, en attente, ou non réalisé, avec un motif.

## c11 — Retour des résultats
Dès qu'un résultat est validé, le médecin prescripteur reçoit une notification. Il l'interprète : pas de fracture, l'entorse est confirmée. Le système trace la lecture, et donne l'alerte si un résultat reste non lu après quarante-huit heures.

## c12 — Kinésithérapie, plafond et renouvellement
L'assureur accorde les douze séances, et le compteur s'affiche. Le kinésithérapeute fait son bilan, programme les séances, et note chacune d'elles. Sept sur douze : il en reste cinq. À la dixième séance, une alerte prévient : quatre-vingts pour cent du plafond. Le kiné rédige un bilan d'évolution, le médecin le justifie, et une demande de renouvellement part chez l'assureur. Acceptée : les nouvelles séances s'ajoutent. Rejetée : la patiente peut continuer en cash.

## c13 — Clôture de l'épisode
En fin de traitement, l'épisode est clôturé : compte rendu final, lettre au médecin traitant si besoin, et vérification qu'aucun acte n'est resté impayé.

## c14 — Circuits spéciaux
Certains cas suivent un circuit spécial. En urgence, un seul bouton : les soins commencent tout de suite, la régularisation vient après. Une ordonnance externe est scannée et envoyée directement au service. Pour une hospitalisation, un lit est attribué, et chaque nuitée est facturée automatiquement. Les abonnés sport ont leur abonnement, leur accès et leur coach, qui ne voit que l'aptitude. Les entreprises fournissent un bon de prise en charge. Et toute annulation ou tout remboursement exige un motif et la validation d'un superviseur.

## c15 — Facturation des partenaires
Chaque mois, le logiciel regroupe les actes par partenaire. Avant l'envoi, il isole tout acte sans autorisation. La facture part avant le cinq du mois suivant, avec une annexe par patient. Elle est ensuite suivie : transmise, acceptée, rejetée ou payée. En cas de rejet, on corrige, et on renvoie.

## c16 — Comptabilité et trésorerie
Chaque soir, chaque caissier clôture sa caisse. Les recettes sont séparées : cash, partenaires, entreprises, sport, et part des patients. Les créances sont suivies par ancienneté, et tout s'exporte vers la comptabilité, au format SYSCOHADA.

## c17 — Tableaux de bord
Chaque profil a son tableau de bord. La direction suit la fréquentation, les recettes et les créances. Le médecin voit ses résultats à lire, le kiné ses compteurs de séances. Et chaque rapport se consulte par période, par service et par partenaire.

## c18 — Sécurité et traçabilité
Enfin, tout est sécurisé : une connexion individuelle, des droits par fonction, et un journal de chaque consultation et de chaque modification. Rien ne se supprime : on annule, avec un motif. Les données sont sauvegardées chaque jour, et un accès d'urgence reste possible, mais tracé.

## c19 — Conclusion
Un patient, un dossier unique. Chaque service connecté, chaque acte tracé, chaque recette suivie. C'est ainsi que fonctionnera le logiciel du CMKS.
