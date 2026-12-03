# E-mails de suivi des abonnés — Académie echecs.com

54 e-mails prêts à intégrer dans l'outil d'envoi du site : **un fichier HTML par e-mail** dans `emails/`, les images à héberger
dans `emails/img/`, et un aperçu de chaque e-mail (largeur téléphone) dans `emails/apercus/`.
Tous en « tu », dans le style du pack (fond crème, en-tête nuit, bouton jaune), lisibles sur téléphone et dans les messageries
qui bloquent les images (les textes ne sont jamais dans les images).

## Le parcours d'un abonné

```
Création du compte ──► 01 Confirme ton adresse ──► 02 Bienvenue (compte gratuit : 6 leçons, forum, puzzle du jour)
        │   adresse non confirmée à J+2 ──► 54 Relance de confirmation (proposition, à valider)
        │                                              │
        │                     pas abonné après…  J+3 ──► 04 Tes leçons offertes
        │                                        J+7 ──► 05 L'Académie complète à 14,90 €
        │                                       J+21 ──► 06 Tu hésites encore ?
        │                            puis tous les 3 mois ──► 46 Les nouveautés du trimestre (+ offre)
        │               6ᵉ leçon offerte validée ──► 47 Et maintenant, la suite ?
        │         7 jours de suite au puzzle du jour ──► 48 Une semaine sans manquer un jour
        │   ponctuel : 49 Extrait de masterclass sur YouTube · 50 Tournoi ouvert à tous · 51 1 an avec echecs.com
        │   saisonnier (tous les comptes) : 52 Offre l'Académie (carte cadeau, Noël)
        │                  paiement commencé, pas fini ──► 33 Ton abonnement n'est pas finalisé
        ▼
Abonnement payé ──► 07 Confirmation + reçu ──► J+1 10 Ton parcours ──► J+3 11 Exercices ──► J+6 12 Masterclasses ──► J+10 13 Communauté
        │
        ├── chaque mois : 14 / 44 Bilan du mois (actif / peu actif, le 1er du mois)
        ├── chaque mois : 09 Reçu (renouvellement) · 32 Anniversaire (chaque année)
        ├── parrainage  : 41 Invite un ami (J+30, après un module) · 42 Ton ami a rejoint l'Académie
        ├── en continu  : 15 Module validé · 16 Série en danger (1 fois par mois au plus)
        ├── inactivité  : 45 après 1 semaine · 17 après 3 semaines · 18 après 6 semaines (chacun une seule fois)
        ├── à 3 mois    : 28 Passage à l'annuel (mensuels)
        ├── paiement    : 08 Paiement refusé · 53 Relance J+3 (proposition) · 35 Carte bientôt expirée · 34 Changement de formule
        ├── obligatoire : 39 Changement de tarif ou de conditions (30 jours avant)
        └── fin         : 27 Renouvellement annuel J-30 · 30 Résiliation confirmée · 29 Fin d'accès J-7 · 31 Reconquête J+30
                          40 Suppression du compte (RGPD)

Événements (à tous, selon l'actualité) : 19 Annonce de masterclass · 20 Rappel (la veille, avec le lien) · 21 Replay · 37 Report
                                        22 Nouveau cours / replay de cours · 23 Tournoi · 36 Inscription confirmée · 24 Résultats · 25 Revue
                                        38 Réponse sur le forum · 43 Les cours de la semaine (vidéos YouTube, chaque semaine)
                                        26 Lettre d'information à plusieurs nouvelles (toutes les 1 à 2 semaines)
```

## Design

- **Police : Signika**, celle des plateformes echecs.com (titres en 600, texte en 400, suite des titres en graisse normale bleue), chargée depuis Google Fonts ;
  Gmail et Outlook sur PC affichent Arial à la place, sans casser la mise en page. Les bandeaux (images) sont aussi en Signika.
- **En-têtes dédiés** (600×240) : un grand titre et la mascotte, dans les couleurs du pack, propres à chaque e-mail (dossier `images/00-emails/`).
- **Photo du coach** dans l'annonce de masterclass (`[URL_PHOTO_COACH]`), **puzzle de la semaine** en image dans la lettre (`[URL_IMAGE_PUZZLE]`, l'échiquier du jour généré par le site).
- **Mode sombre** : sur Apple Mail, l'iPhone et Outlook.com en thème sombre, l'e-mail passe en fond nuit (aperçus sur la page de validation). Gmail applique sa propre inversion.
- **Échelle typographique** : titres 26 px, 24 px sur téléphone (Signika 600, suite en 400 bleue sur la même ligne, retour à la ligne seulement s'il manque de place), chiffres 26 px, prix 32 px, titres de carte 20 px,
  boutons 16 px (Signika gras), texte 16 px, texte secondaire 14 px, étiquettes et mentions 12 px (majuscules espacées).
- **Typographie française** : espaces insécables avant « : ; ? ! % » et dans les nombres (« 1 240 », « 20 h 30 », « 14,90 € »), apostrophe typographique (’),
  exposants (1ᵉʳ, 4ᵉ). Appliquée automatiquement par le générateur.
- **La mascotte** apparaît en tête des e-mails sans image (confirmation, mot de passe, paiement, résiliation…), sur le fond nuit de l'en-tête.
  Les autres e-mails ont une image tirée des visuels du pack (sans leur logo ni leur bouton, pour ne pas faire doublon).
- **Lisible sans images** : tous les textes sont du vrai texte ; les images ont une description (alt).
- **Tous les écrans** : colonne de 600 px centrée sur ordinateur (Gmail, Outlook.com, Apple Mail), pleine largeur sur téléphone ; boutons jaunes de 50 px de haut, faciles à toucher.
- **Outlook sur PC** (moteur Word) : il affiche Arial et Georgia à la place des polices de l'Académie, des coins carrés au lieu d'arrondis ; les boutons gardent leur taille. Mise en page en tableaux, compatible.
- **Bloc vidéo** (e-mail 43) : la miniature YouTube du cours en entier (16:9), cliquable vers YouTube ; en dessous, le titre, le jour, l'animateur, la durée,
  et deux liens : « Revoir le cours » (la leçon dans l'Académie) et « Sur YouTube ». La miniature habituelle (1280 × 720) passe dans `scripts/miniature-mail.py`
  (1072 × 603 px, bouton lecture incrusté, ≈ 100 à 150 Ko). Les jours des cours sont en variables (`[JOUR_COURS_1]`, `[JOUR_COURS_2]`) tant qu'ils ne sont pas fixés.
- **Composants** : chiffres clés en tuiles (bilans), bloc calendrier pour les événements (masterclass, tournoi), reçu avec total (paiements),
  podium (résultats de tournoi), cartes de prix avec l'ancien prix barré (offres), comparatif Gratuit / Abonné.
- **Aperçus** : remplis avec des exemples réalistes (Léa, 18 nov., Gata Kamsky…) ; les fichiers HTML livrés gardent les variables.
- **Pied de page** : liens vers l'Académie, les masterclasses, les tournois, le forum et les réseaux, puis la mention légale et l'adresse.

## Règles d'envoi

- **Bilan du mois** (le 1er du mois) : actif (≥ 8 jours d'entraînement dans le mois, 14) ou peu actif (1 à 7 jours, 44). Chiffres présentés comme des compteurs (« Leçons : 3 ») : l'accord est juste quelle que soit la valeur. `[PROGRESSION_PARCOURS]` est un nombre de 0 à 100 (largeur de la barre).
- **Inactivité** : 45 après 1 semaine sans activité (ce qui s'est passé, une leçon pour repartir), 17 après 3 semaines (plus insistant), 18 après 6 semaines (dernière relance). Chacun une seule fois par période d'inactivité ; rien de plus ensuite.
- **E-mails « Compte »** (confirmation, mot de passe, paiement, résiliation, renouvellement annuel) : envoyés à tous, même désinscrits
  des e-mails d'information. Pas de promotion dedans, hormis un rappel discret.
- **E-mails d'information** (tout le reste) : seulement aux personnes qui ont accepté de les recevoir, avec les liens
  `[LIEN_PREFERENCES]` et `[LIEN_DESINSCRIPTION]` (déjà dans le pied de page).
- **Pression** : au maximum 3 e-mails d'information par semaine et par personne. Si plusieurs tombent le même jour, garder le plus
  important (ordre : rappel de masterclass, tournoi, démarrage, lettre d'information) et regrouper le reste dans la lettre `26`.
- **Exclusions** : pas d'e-mail de conversion (04, 05, 06, 33) aux abonnés ; pas de relance d'inactivité pendant les 5 premiers jours.
- **Heures conseillées** : 18 h-20 h en semaine, 9 h-11 h le week-end. Rappel de masterclass : la veille à 18 h, un seul, avec le lien du direct (annoncé dans le 19).
- **Expéditeur** : « Académie echecs.com », adresse de réponse lue par quelqu'un (les réponses aux e-mails sont un bon signal).

## Variantes pour la lettre (26)

La lettre part souvent : pour éviter la lassitude, changer d'objet et de titre à chaque envoi (garder `[TITRE_UNE]` quand il y a une grande nouvelle).

| Objet | Titre (avec la suite en couleur après « | ») |
|---|---|
| Cette semaine : [TITRE_UNE] | À la une : \| [TITRE_UNE]. |
| [PRENOM], voici ton programme de la semaine | Ton programme \| de la semaine. |
| Ne manque pas [TITRE_UNE] | Le rendez-vous \| à ne pas manquer. |
| Du neuf à l'Académie cette semaine ♟️ | Quoi de neuf \| cette semaine ? |
| Masterclass, tournoi, puzzle : ta semaine d'échecs | Ta semaine \| d'échecs. |
| [PRENOM], on a préparé ta semaine | On a préparé \| ta semaine. |
| Le puzzle de la semaine t'attend (et pas que) | Un puzzle, \| et bien plus. |
| Ce qui t'attend dans l'Académie | Ce qui t'attend \| cette semaine. |

## Parrainage : à définir

Les e-mails 41 et 42 sont prêts, mais l'offre reste à fixer : `[OFFRE_FILLEUL]` (ex. « son premier mois à 9,90 € ») et `[RECOMPENSE_PARRAIN]` (ex. « un mois offert »).
Il faut aussi que le site gère un code ou un lien de parrainage par abonné (`[CODE_PARRAINAGE]`, `[LIEN_PARRAINAGE]`).

## Pages à créer sur le site (les e-mails y renvoient)

| Page | Obligatoire ? | Pourquoi |
|---|---|---|
| **Préférences e-mails et désinscription** (`[LIEN_PREFERENCES]`, `[LIEN_DESINSCRIPTION]`) | **Oui** | Tout e-mail d'information doit permettre de se désinscrire simplement, sans se connecter (RGPD). Idéalement : choisir par type (événements, lettre, conseils) plutôt que tout ou rien. |
| **Gestion de l'abonnement** (`[LIEN_ABONNEMENT_GERER]`, `[LIEN_PAIEMENT]`, `[LIEN_PASSAGE_ANNUEL]`) | **Oui** | En France, un abonnement souscrit en ligne doit pouvoir être résilié en ligne, en quelques clics (fonction « résilier mon abonnement »). On y change aussi sa carte et sa formule. |
| **Factures** (`[LIEN_FACTURES]`) | Oui, sous une forme ou une autre | Une facture doit être fournie à chaque paiement. À défaut de page, joindre la facture en PDF aux e-mails 07 et 09. |
| **Conditions générales de vente** (`[LIEN_CGV]`) | **Oui** | Prix, durée, résiliation, droit de rétractation : à jour avant le lancement, et toute hausse de prix annoncée 30 jours avant (e-mail 39). |
| **Ajout à l'agenda** (fichier .ics) | Non | Confort pour les masterclasses. En attendant, les e-mails 19 et 26 renvoient vers la page de la masterclass. |
| **Questionnaire de départ** (`[LIEN_QUESTIONNAIRE_DEPART]`) | Non | Une seule question à choix (trop cher, pas le temps, niveau pas adapté…) : très utile pour les décisions suivantes. Un simple formulaire suffit. |

## Intégration

1. Héberger le dossier `emails/img/` et remplacer `[URL_IMAGES]` par son adresse.
2. Remplacer chaque variable `[NOM]` par la donnée correspondante (liste ci-dessous). Une variable sans valeur ne doit jamais partir telle quelle :
   prévoir une valeur par défaut ou ne pas envoyer.
3. Tester chaque e-mail sur Gmail (web et téléphone), Outlook et Apple Mail avant la première vraie campagne.
4. Ajouter aux liens les repères de suivi : `utm_source=email`, `utm_medium=email`, `utm_campaign=` le nom du fichier (ex. `05-gratuit-j7-offre`).

## Catalogue

### Compte

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `01-confirmation-adresse.html` | À la création du compte (transactionnel) | Confirme ton adresse e-mail | Un clic, et ton compte echecs.com est prêt. | Compte (toujours envoyé) |
| `02-bienvenue-compte-gratuit.html` | Juste après la confirmation de l'adresse | Bienvenue sur echecs.com, [PRENOM] ♟️ | 6 leçons offertes, le forum et le puzzle du jour t’attendent. | Information (désinscription possible) |
| `03-mot-de-passe.html` | Sur demande de réinitialisation (transactionnel) | Réinitialise ton mot de passe | Ce lien est valable 1 heure. | Compte (toujours envoyé) |
| `40-suppression-compte.html` | À la suppression du compte (transactionnel, dernier e-mail envoyé) | Ton compte est supprimé | Tes données personnelles ont été effacées. | Compte (toujours envoyé) |
| `54-confirmation-relance.html` | J+2 après l'e-mail 01, si l'adresse n'est pas confirmée (une seule fois, avec un nouveau lien) — proposition, à valider | Ton compte n’est pas encore activé | Un clic pour confirmer ton adresse et accéder à tes leçons offertes. | Compte (toujours envoyé) |

### Compte gratuit → abonnement

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `04-gratuit-j3-lecons.html` | J+3 après la création du compte, si pas abonné | Tes 6 leçons offertes t’attendent | Vidéo, cours, exercice, quiz : tu as essayé ? | Information (désinscription possible) |
| `05-gratuit-j7-offre.html` | J+7 après la création du compte, si pas abonné | On continue ? Des centaines de leçons t’attendent ! | Prix de lancement, sans engagement en mensuel. | Information (désinscription possible) |
| `06-gratuit-j21-relance.html` | J+21 après la création du compte, si pas abonné et actif dans les 14 derniers jours | Tu n’as encore rien vu, [PRENOM] : il reste beaucoup à découvrir ! | Ce que les abonnés ont en plus, en 30 secondes. | Information (désinscription possible) |
| `33-paiement-abandonne.html` | 2 heures après une page de paiement ouverte sans paiement | Ton abonnement n’est pas finalisé | Il ne manque qu’une étape. | Information (désinscription possible) |
| `46-gratuit-nouveautes-trimestre.html` | Tous les 3 mois, aux comptes gratuits qui acceptent les e-mails d'information (après le 06 ; pas dans les 30 jours qui suivent 05, 06, 31 ou 33) | Il y a du nouveau dans l’Académie, [PRENOM] ! | [NB_NOUVELLES_LECONS_TRIMESTRE] nouvelles leçons, des masterclasses et ton prix de lancement. | Information (désinscription possible) |
| `47-gratuit-lecons-terminees.html` | Dès que la 6ᵉ leçon offerte est validée (une seule fois) | Bravo, tu as réussi les 6 leçons offertes de l’Académie 🎉 | La suite t’attend : [LECON_SUIVANTE] et +200 autres leçons. | Information (désinscription possible) |
| `48-gratuit-serie-puzzles.html` | Le lendemain du 7ᵉ jour de suite sur le puzzle du jour (une seule fois) | 7 puzzles de suite : belle série, [PRENOM] 🔥 | Ta régularité paie. Et si tu passais à +2 000 exercices ? | Information (désinscription possible) |
| `49-gratuit-extrait-masterclass.html` | Quand un extrait de masterclass est publié en libre accès sur YouTube (au plus 1 par trimestre, pas le même mois que le 46) | Cadeau : [DUREE_EXTRAIT] de masterclass avec [COACH] 🎁 | [THEME], en libre accès sur YouTube. | Information (désinscription possible) |
| `50-gratuit-tournoi-ouvert.html` | 5 jours avant un tournoi ouvert à tous, aux comptes gratuits (les abonnés reçoivent le 23) | Tournoi gratuit : [NOM_TOURNOI] le [DATE] | Ouvert à tous les comptes, cadence [CADENCE]. | Information (désinscription possible) |
| `51-gratuit-anniversaire-compte.html` | À la date anniversaire du compte gratuit (chaque année) | 1 an avec echecs.com, [PRENOM] 🎉 | Ton année en chiffres : merci d’être là ! | Information (désinscription possible) |

### Saisonnier

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `52-offrir-academie.html` | Fin novembre et mi-décembre, à tous les comptes qui acceptent les e-mails d'information (si la carte cadeau existe sur le site) | Et si tu offrais l’Académie à Noël ? 🎁 | Un abonnement en cadeau, à imprimer ou à envoyer par e-mail. | Information (désinscription possible) |

### Abonnement

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `07-confirmation-abonnement.html` | Au paiement du premier abonnement (transactionnel) | Bienvenue dans l’Académie, [PRENOM] ! | Ton abonnement est actif : voici ton récapitulatif. | Compte (toujours envoyé) |
| `08-paiement-refuse.html` | Échec d'un prélèvement (transactionnel) ; relance à J+3 si non réglé : e-mail 53 | Ton paiement n’est pas passé | Mets à jour ta carte pour garder l’accès à l’Académie. | Compte (toujours envoyé) |
| `09-paiement-recu.html` | À chaque renouvellement réussi (transactionnel) | Ton reçu de [MOIS] | Merci ! Ton abonnement continue. | Compte (toujours envoyé) |
| `34-changement-formule.html` | Au passage du mensuel à l'annuel (ou l'inverse), transactionnel | Ta nouvelle formule est enregistrée | Voici ce qui change pour toi. | Compte (toujours envoyé) |
| `35-carte-expire.html` | 30 jours avant l'expiration de la carte enregistrée (transactionnel) | Ta carte bancaire expire bientôt | Mets-la à jour pour éviter une interruption. | Compte (toujours envoyé) |
| `39-changement-tarif.html` | Au moins 30 jours avant toute hausse de prix ou changement des conditions (obligatoire) | Information importante sur ton abonnement | Ce qui change le [DATE_EFFET], et tes options. | Compte (toujours envoyé) |
| `53-paiement-refuse-relance.html` | J+3 après l'e-mail 08, si le paiement n'est toujours pas réglé (une seule fois) — proposition, à valider | Ton accès sera suspendu le [DATE_SUSPENSION] | Ton paiement n’est toujours pas passé : une minute suffit pour régulariser. | Compte (toujours envoyé) |

### Démarrage de l'abonné

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `10-demarrage-j1-parcours.html` | J+1 après l'abonnement | Par où commencer ? Ton parcours en 3 étapes | Initiation, 1400, 1600, 1800 : trouve ton niveau. | Information (désinscription possible) |
| `11-demarrage-j3-exercices.html` | J+3 après l'abonnement | 10 minutes par jour suffisent | +2 000 exercices, rangés par thème et par niveau. | Information (désinscription possible) |
| `12-demarrage-j6-masterclasses.html` | J+6 après l'abonnement | Les Maîtres et Grands Maîtres t’attendent | Masterclasses en direct et replays, inclus dans ton abonnement. | Information (désinscription possible) |
| `13-demarrage-j10-communaute.html` | J+10 après l'abonnement | Joue, partage, mesure-toi | Tournois en ligne, forum, tes parties analysées. | Information (désinscription possible) |

### Bilan du mois

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `14-bilan-mois-actif.html` | Le 1er du mois, si au moins 8 jours d'entraînement dans le mois écoulé | [PRENOM], ton mois d’échecs en chiffres 🔥 | [NB_JOURS_ACTIFS] jours, [NB_LECONS] leçons, [NB_EXERCICES] exercices : bravo ! | Information (désinscription possible) |
| `44-bilan-mois-peu-actif.html` | Le 1er du mois, si 1 à 7 jours d'entraînement dans le mois écoulé | [PRENOM], ton mois d’échecs : on continue ? | [NB_LECONS] leçons ce mois-ci. 10 minutes de plus par semaine, et ça change tout. | Information (désinscription possible) |

### Réactivation

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `17-inactif-3-semaines.html` | Après 3 semaines sans activité (une seule fois par période d'inactivité ; le 45 est parti à 1 semaine) | Ta progression t’attend, [PRENOM] | 3 semaines sans échecs : on reprend avant de perdre le fil ? | Information (désinscription possible) |
| `18-inactif-6-semaines.html` | Après 6 semaines sans activité (une seule fois par période d'inactivité ; dernière relance) | Tu nous manques, [PRENOM] | Voici ce qui est nouveau depuis ta dernière visite. | Information (désinscription possible) |
| `45-inactif-1-semaine.html` | Après 7 jours sans activité (une seule fois par période d'inactivité ; puis 17 à 3 semaines et 18 à 6 semaines) | Ce que tu as manqué cette semaine 👀 | Nouvelles leçons, cours en vidéo, tournoi… et ta prochaine leçon t’attend. | Information (désinscription possible) |

### Engagement

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `15-objectif-atteint.html` | Quand l'abonné valide un module ou un parcours | Module validé : [MODULE] 🎉 | Une étape de plus vers ton objectif. | Information (désinscription possible) |
| `16-serie-en-danger.html` | Le soir, si la série de jours (≥ 5 jours) va s'interrompre (au plus une fois toutes les 4 semaines par joueur) | Ta série de [SERIE] jours va s’arrêter ⏳ | Un exercice suffit pour la garder. | Information (désinscription possible) |
| `32-anniversaire.html` | À la date anniversaire de l'abonnement | Déjà [DUREE_ABONNEMENT] dans l’Académie 🎉 | Merci, [PRENOM] ! Voici ton parcours. | Information (désinscription possible) |
| `38-reponse-forum.html` | Quand quelqu'un répond à un sujet de l'abonné (au plus 1 par jour, regroupé) | [AUTEUR_REPONSE] t’a répondu sur le forum | « [EXTRAIT_REPONSE] » | Information (désinscription possible) |
| `41-parrainage.html` | À J+30 d'abonnement, puis après un module validé (au plus une fois par trimestre) | Invite un ami, et profitez-en tous les deux | Ton ami reçoit [OFFRE_FILLEUL], toi [RECOMPENSE_PARRAIN]. | Information (désinscription possible) |
| `42-filleul-abonne.html` | Quand un ami parrainé s'abonne | [PRENOM_FILLEUL] a rejoint l’Académie grâce à toi 🎉 | Ta récompense : [RECOMPENSE_PARRAIN]. | Information (désinscription possible) |

### Événements

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `19-annonce-masterclass.html` | Dès qu'une masterclass est programmée (au moins 7 jours avant) | Masterclass en direct avec [COACH] | [THEME], le [DATE] à [HEURE]. Pose tes questions ! | Information (désinscription possible) |
| `20-rappel-masterclass.html` | La veille à 18 h (un seul rappel), avec le lien du direct | Demain : masterclass avec [COACH] | [THEME], en direct à [HEURE]. Ton lien est dans cet e-mail. | Information (désinscription possible) |
| `21-replay-masterclass.html` | Dès que le replay est en ligne | Replay : [THEME] | La masterclass de [COACH] en entier, et les positions en PGN. | Information (désinscription possible) |
| `22-nouveau-cours.html` | À la mise en ligne d'un nouveau cours ou d'un replay de cours | Ton nouveau cours : [TITRE_COURS] | [NB_LECONS_COURS] leçons, niveau [NIVEAU]. | Information (désinscription possible) |
| `23-annonce-tournoi.html` | 5 jours avant un tournoi, rappel le jour J (même modèle) | Tournoi : [NOM_TOURNOI] le [DATE] | Cadence [CADENCE], ouvert à tous les niveaux. | Information (désinscription possible) |
| `24-resultats-tournoi.html` | Le lendemain du tournoi, aux participants | Résultats : [NOM_TOURNOI] | Tu termines [PLACE]ᵉ sur [NB_JOUEURS] : bravo ! | Information (désinscription possible) |
| `25-sortie-revue.html` | À la sortie de chaque numéro | Le n° [NUMERO] d’Europe Échecs est sorti | Toutes les parties en PGN interactif dans l’Académie. | Information (désinscription possible) |
| `36-inscription-tournoi.html` | À l'inscription à un tournoi (transactionnel) | Inscription confirmée : [NOM_TOURNOI] | Rendez-vous le [DATE] à [HEURE]. | Compte (toujours envoyé) |
| `37-masterclass-reportee.html` | Si une masterclass annoncée est déplacée ou annulée (aux inscrits) | Masterclass déplacée au [NOUVELLE_DATE] | [THEME], avec [COACH] : la nouvelle date. | Compte (toujours envoyé) |
| `43-cours-de-la-semaine.html` | Chaque semaine, le lendemain du dernier cours (jours des cours à fixer) | Les cours de la semaine sont en vidéo 🎥 | [JOUR_COURS_1] : [THEME_COURS_1]. [JOUR_COURS_2] : [THEME_COURS_2]. | Information (désinscription possible) |

### Lettre d'information

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `26-lettre-plusieurs-nouvelles.html` | Toutes les 1 à 2 semaines, à tous les comptes (gratuits et abonnés) | Cette semaine : [TITRE_UNE] | Masterclass, tournoi, nouveau cours et le puzzle de la semaine. | Information (désinscription possible) |

### Fin d'abonnement

| Fichier | Quand l'envoyer | Objet | Pré-en-tête | Type |
|---|---|---|---|---|
| `27-renouvellement-annuel-j30.html` | 30 jours avant le renouvellement d'un abonnement annuel (obligatoire) | Ton abonnement annuel se renouvelle le [DATE_RENOUVELLEMENT] | Rien à faire si tu continues : voici le récapitulatif. | Compte (toujours envoyé) |
| `28-passage-annuel.html` | Abonnés mensuels depuis 3 mois | Près de 2 mois offerts en passant à l’annuel | 150 €/an au lieu de 12 × 14,90 € : tu économises. | Information (désinscription possible) |
| `29-fin-abonnement-j7.html` | 7 jours avant la fin d'un abonnement résilié (fin de période payée) | Ton accès à l’Académie se termine le [DATE_FIN] | Ta progression reste enregistrée. | Compte (toujours envoyé) |
| `30-resiliation-confirmee.html` | À la résiliation (transactionnel) | Ta résiliation est confirmée | Tu gardes l’accès jusqu’au [DATE_FIN]. | Compte (toujours envoyé) |
| `31-reconquete-j30.html` | 30 jours après la fin de l'abonnement | Ton premier mois à 9,90 € pour revenir | Et tout ce qui a changé depuis ton départ. | Information (désinscription possible) |

## Variables

**Liens** (adresse de la page correspondante sur le site, et des comptes de réseaux pour le pied de page) : `[LIEN_ABONNEMENT]`, `[LIEN_ABONNEMENT_GERER]`, `[LIEN_ACADEMIE]`, `[LIEN_CGV]`, `[LIEN_CONFIRMATION]`, `[LIEN_COURS]`, `[LIEN_DESINSCRIPTION]`, `[LIEN_DESINSCRIPTION_TOURNOI]`, `[LIEN_DIRECT]`, `[LIEN_EXERCICES]`, `[LIEN_EXERCICE_DU_JOUR]`, `[LIEN_FACEBOOK]`, `[LIEN_FACTURES]`, `[LIEN_FORUM]`, `[LIEN_INSCRIPTION_TOURNOI]`, `[LIEN_INSTAGRAM]`, `[LIEN_LECONS]`, `[LIEN_LECON_SUIVANTE]`, `[LIEN_LINKEDIN]`, `[LIEN_MASTERCLASSES]`, `[LIEN_MASTERCLASS]`, `[LIEN_MES_PARTIES]`, `[LIEN_MODULE_SUIVANT]`, `[LIEN_MOT_DE_PASSE]`, `[LIEN_PAIEMENT]`, `[LIEN_PARCOURS]`, `[LIEN_PARRAINAGE]`, `[LIEN_PASSAGE_ANNUEL]`, `[LIEN_PREFERENCES]`, `[LIEN_PREMIERE_LECON]`, `[LIEN_PROGRESSION]`, `[LIEN_PUZZLE]`, `[LIEN_QUESTIONNAIRE_DEPART]`, `[LIEN_REACTIVATION]`, `[LIEN_REPLAY]`, `[LIEN_REVUE]`, `[LIEN_SUJET_FORUM]`, `[LIEN_TEST_PLACEMENT]`, `[LIEN_THEME_FAIBLE]`, `[LIEN_TOURNOIS]`, `[LIEN_TOURNOI]`, `[LIEN_X]`, `[LIEN_YOUTUBE]`.

**E-mail 43 (cours de la semaine)** : `[LIEN_COURS_1]`, `[LIEN_COURS_2]` (la leçon dans l'Académie), `[LIEN_YOUTUBE_COURS_1]`, `[LIEN_YOUTUBE_COURS_2]` (la vidéo), `[LIEN_COURS_VIDEOS]` (tous les cours) ; `[URL_MINIATURE_COURS_1]` et `_2` (miniature YouTube, ex. `https://i.ytimg.com/vi/<id>/maxresdefault.jpg`), `[THEME_COURS_1]`, `[JOUR_COURS_1]`, `[ANIMATEUR_COURS_1]`, `[DUREE_COURS_1]` (et `_2`), `[PROGRAMME_SEMAINE_PROCHAINE]`.

| Variable | Contenu |
|---|---|
| `[ADRESSE_POSTALE]` | adresse de l'éditeur (obligatoire dans les e-mails d'information) |
| `[DUREE_ABONNEMENT]` | « 1 an », « 2 ans »… |
| `[AUTEUR]` |  |
| `[CADENCE]` |  |
| `[COACH]` |  |
| `[DATE]` |  |
| `[DATE_FIN]` |  |
| `[DATE_FIN_OFFRE]` |  |
| `[DATE_PROCHAIN_PAIEMENT]` |  |
| `[DATE_RENOUVELLEMENT]` |  |
| `[DATE_SUSPENSION]` |  |
| `[DERNIERE_LECON]` |  |
| `[DESCRIPTION_COURS]` |  |
| `[DESCRIPTION_MASTERCLASS]` |  |
| `[DEUXIEME]` |  |
| `[DUREE]` |  |
| `[FORMULE]` | « Mensuelle » ou « Annuelle » |
| `[HEURE]` |  |
| `[LECON_SUIVANTE]` |  |
| `[MODULE]` |  |
| `[MODULE_SUIVANT]` |  |
| `[MOIS]` |  |
| `[MOYEN_PAIEMENT]` |  |
| `[NB_EXERCICES]` |  |
| `[NB_EXERCICES_ANNEE]` |  |
| `[NB_EXERCICES_MODULE]` |  |
| `[NB_EXERCICES_TOTAL]` |  |
| `[NB_JOUEURS]` |  |
| `[NB_LECONS]` |  |
| `[NB_LECONS_ANNEE]` |  |
| `[NB_LECONS_COURS]` |  |
| `[NB_LECONS_GRATUITES_RESTANTES]` |  |
| `[NB_LECONS_MODULE]` |  |
| `[NB_LECONS_TOTAL]` |  |
| `[NB_MODULES]` |  |
| `[NB_RONDES]` |  |
| `[NIVEAU]` |  |
| `[NOM_TOURNOI]` |  |
| `[NOUVEAUTE_1]` | une nouveauté depuis la dernière visite (idem 2 et 3) |
| `[NOUVEAUTE_2]` |  |
| `[NOUVEAUTE_3]` |  |
| `[NUMERO]` |  |
| `[PLACE]` |  |
| `[POINTS]` |  |
| `[PRENOM]` | prénom de l'abonné (à défaut : « » vide et la phrase reste correcte) |
| `[PRIX]` | montant payé, ex. « 14,90 € » |
| `[QUAND]` | « Demain » ou « Dans 1 heure » (rappel de masterclass) |
| `[RESUME_MASTERCLASS]` |  |
| `[SERIE]` | nombre de jours d'affilée |
| `[SERIE_MAX]` |  |
| `[SOMMAIRE_1]` |  |
| `[SOMMAIRE_2]` |  |
| `[SOMMAIRE_3]` |  |
| `[TAUX_REUSSITE]` | pourcentage d'exercices réussis |
| `[THEME]` |  |
| `[THEME_FAIBLE]` | thème le moins réussi du mois |
| `[THEME_FORT]` | thème le plus réussi du mois (calculé par le site) |
| `[TITRE_COACH]` |  |
| `[TITRE_COURS]` |  |
| `[TITRE_UNE]` |  |
| `[TROISIEME]` |  |
| `[VAINQUEUR]` |  |
| `[URL_IMAGES]` | adresse où sont hébergées les images du dossier img/ (ex. https://echecs.com/mail/img) |
| `[AUTEUR_REPONSE]` | |
| `[CARTE_4_CHIFFRES]` | |
| `[CHANGEMENT]` | |
| `[DATE_EFFET]` | |
| `[EMAIL_CONTACT]` | |
| `[EXTRAIT_REPONSE]` | |
| `[MOIS_EXPIRATION]` | |
| `[NOUVELLE_DATE]` | |
| `[TITRE_SUJET]` | |
| `[JOUR]` | jour de l'événement en chiffres, ex. « 18 » (bloc calendrier) |
| `[MOIS_COURT]` | mois abrégé, ex. « nov. » (bloc calendrier) |
| `[NOUVEAU_JOUR]` | nouveau jour (masterclass déplacée) |
| `[NOUVEAU_MOIS_COURT]` | nouveau mois abrégé (masterclass déplacée) |
| `[CODE_PARRAINAGE]` | code de parrainage de l'abonné |
| `[CONSIGNE_PUZZLE]` | ex. « Les Blancs jouent et font mat en 1. » |
| `[OFFRE_FILLEUL]` | offre du filleul, à définir |
| `[PRENOM_FILLEUL]` | prénom de l'ami parrainé |
| `[RECOMPENSE_PARRAIN]` | récompense du parrain, à définir |
| `[URL_IMAGE_PUZZLE]` | adresse de l'image de l'échiquier du puzzle (carrée, 600 px) |
| `[URL_PHOTO_COACH]` | adresse de la photo du coach (carrée, au moins 128 px) |
| `[DUREE_LECON]` | durée de la leçon suivante, ex. « 15 min » : médiane du temps passé par les élèves, affichée à partir de 30 leçons terminées ; sinon retirer « environ [DUREE_LECON] » (voir `DEVELOPPEURS.md`) |

Les variables non décrites portent un nom explicite (dates, nombres, noms de coach, de tournoi, de cours…).
