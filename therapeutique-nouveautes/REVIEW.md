# Du nouveau chez Thérapeutique : note de livraison

**Format :** 1080×1920 (vertical), 30 i/s, durée 94,4 s.
**Voix :** ElevenLabs, voix `ozVFcYMzEYF561D1IKA0`, modèle eleven_v4, prise 1 sur 2. Elle est découpée en 12 phrases, une par plan (`assets/audio/vo_01…12.mp3`).

## Choix créatifs
- Le site s'affiche dans un téléphone, en version mobile. Les écrans sont reconstruits en HTML à partir des **vraies captures mobiles** du site (viewport iPhone 13, 390 px) : couleurs, libellés, en-tête « Espace Membre », carte webmail, onglets, formulaire de projet et critères du mot de passe.
- La page d'accueil du plan 2 est la **vraie capture** du site public, avec un défilement jusqu'au lien 🔒 Espace membre du footer.
- Toutes les données sont **fictives** : Sarah Lambert, Paul Lemoine, Inès Diallo, Claire Mbuyi et Jean Dupont, avec leurs projets et leurs messages. Aucun vrai membre n'apparaît, et rien n'a été créé ni modifié sur le site.
- Aucune page projet n'existait sur le compte : `projet.php` a été dessinée dans le style des autres pages (projets.php et projet-edit.php).
- La page webmail réelle n'a pas pu être capturée (redirection vers un autre hôte). La boîte de réception est un écran générique, sans marque.
- La durée est de **1 min 34** au lieu d'environ 1 min 45 : la voix off dure 58 s, et étirer les plans aurait laissé des temps morts.

## Ce qui a été mesuré
- `hyperframes check` : il ne reste aucune erreur bloquante.
- Les avertissements gardés volontairement :
  - `outside_safe_zone` : le téléphone remplit l'écran, et les interfaces TikTok et Reels peuvent masquer le haut des titres ;
  - `contrast_aa` et `text_below_floor` : ils portent sur les petits textes gris du vrai site, que j'ai repris tels quels ;
  - `line_unread` : il porte sur des textes de l'interface qui passent pendant les transitions.
- Les planches de relecture ont été vérifiées image par image : 22 plans et 10 raccords.
- Le son a été **mesuré, pas écouté**. Il n'y a pas de musique de fond, faute de source musicale disponible.

## Point faible / à faire avec plus de temps
- Il manque une musique de fond. Le connecteur ElevenLabs actuel ne fait que la voix, il faudrait le connecteur complet ou une piste fournie.
- Le plan 4 (tableau de bord) est le plus dense. Les petits textes de l'interface restent à la limite de la lisibilité sur un petit écran.
