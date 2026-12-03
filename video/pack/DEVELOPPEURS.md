# Kit développeurs — lancement de l'Académie echecs.com

Ce document dit ce que l'équipe technique doit brancher pour le lancement. Il va avec le **kit développeurs** (`kit-developpeurs-academie.zip`) :

```
kit-developpeurs-academie/
  DEVELOPPEURS.md        ce document
  EMAILS.md              catalogue complet des 54 e-mails : quand les envoyer, objet, pré-en-tête, variables, règles
  emails/                54 e-mails en HTML, prêts à intégrer (une variable = [NOM_EN_MAJUSCULES])
  emails/img/            images des e-mails, à héberger (≈ 2,5 Mo)
  emails/apercus/        aperçus remplis avec des exemples (téléphone, ordinateur, mode sombre) : le rendu attendu
  miniature-mail.py      prépare la miniature YouTube d'un cours pour les e-mails (bouton lecture incrusté, 1072 × 603)
  site/                  vidéo d'en-tête muette (boucle), image de partage du lien (Open Graph)
```

Les e-mails de la plateforme CCAS (Activités Sociales de l'Énergie) ont leur propre kit : `kit-developpeurs-ccas.zip`.

Priorités : **(1) obligatoire avant le lancement**, (2) au lancement, (3) dans le mois qui suit.

---

## 1. E-mails : intégration

1. **Héberger `emails/img/`** sur un domaine echecs.com (ex. `https://echecs.com/mail/img/`) et remplacer `[URL_IMAGES]` par cette adresse dans les 43 fichiers.
2. **Moteur de gabarits** : chaque `[VARIABLE]` est à remplacer par la donnée correspondante (liste au § 3). Aucune variable ne doit partir telle quelle :
   valeur par défaut ou pas d'envoi. Les textes et le HTML ne sont pas à retoucher (sinon nous redemander).
3. **Polices** : Fraunces et Manrope sont chargées depuis Google Fonts dans l'en-tête de chaque e-mail ; Outlook sur PC bascule sur Arial et Georgia (déjà prévu).
4. **Objet et pré-en-tête** : le pré-en-tête est déjà dans le HTML (texte masqué en tête du corps) ; l'objet est dans `EMAILS.md` (colonne « Objet »).
5. **Expéditeur** : « Académie echecs.com », adresse de réponse lue par une personne.
6. **Délivrabilité (1)** : domaine d'envoi authentifié **SPF, DKIM et DMARC** ; en-têtes **`List-Unsubscribe`** et **`List-Unsubscribe-Post: List-Unsubscribe=One-Click`**
   sur tous les e-mails d'information (exigé par Gmail et Yahoo pour les envois en nombre).
7. **Tests (1)** : envoyer chaque e-mail sur Gmail (web + appli), Apple Mail / iPhone et Outlook sur PC avant la première campagne.

## 2. Déclencheurs à brancher

Le détail de chaque e-mail (délai, condition) est dans `EMAILS.md`, section « Catalogue ». Les événements à émettre côté site :

| Événement du site | E-mails | Priorité |
|---|---|---|
| Création de compte | 01 confirmation d'adresse, puis 02 bienvenue ; 54 à J+2 si l'adresse n'est pas confirmée (proposition) | 1 |
| Demande de nouveau mot de passe | 03 | 1 |
| Compte gratuit sans abonnement à J+3, J+7, J+21 | 04, 05, 06 | 2 |
| Compte gratuit : tous les 3 mois après le 06 (pas dans les 30 jours après 05, 06, 31, 33) | 46 nouveautés du trimestre | 2 |
| Compte gratuit : 6ᵉ leçon offerte validée (une fois) | 47 | 1 |
| Compte gratuit : 7 jours de suite au puzzle du jour (une fois) | 48 | 2 |
| Compte gratuit : extrait de masterclass publié en libre accès sur YouTube (au plus 1 par trimestre ; miniature préparée avec `miniature-mail.py`) | 49 | 3 |
| Compte gratuit : tournoi ouvert à tous (5 jours avant) | 50 | 2 |
| Compte gratuit : date anniversaire du compte | 51 | 3 |
| Fin novembre et mi-décembre, à tous les comptes (si la carte cadeau existe) | 52 | 3 |
| Page de paiement ouverte sans paiement (2 h après) | 33 | 2 |
| Premier paiement d'abonnement | 07, puis la série de démarrage 10 (J+1), 11 (J+3), 12 (J+6), 13 (J+10) | 1 |
| Échec de prélèvement, puis relance à J+3 si non réglé | 08, puis 53 (proposition) | 1 |
| Renouvellement réussi | 09 | 1 |
| Changement de formule | 34 | 1 |
| Carte bancaire qui expire dans 30 jours | 35 | 2 |
| Abonnement annuel : 30 jours avant le renouvellement | 27 | 1 (obligatoire) |
| Abonné mensuel depuis 3 mois | 28 | 3 |
| Résiliation demandée | 30, puis 29 sept jours avant la fin d'accès | 1 |
| Fin d'abonnement + 30 jours | 31 | 3 |
| Changement de prix ou de conditions (30 jours avant) | 39 | 1 (obligatoire) |
| Suppression du compte | 40 (dernier e-mail envoyé) | 1 |
| 1er du mois : bilan du mois selon les jours d'entraînement (≥ 8 / 1 à 7) | 14 / 44 | 2 |
| Module validé | 15 | 2 |
| Série de jours (≥ 5) sur le point de s'arrêter, le soir (au plus 1 fois toutes les 4 semaines) | 16 | 3 |
| Abonné sans activité depuis 1 / 3 / 6 semaines (chacun une seule fois) | 45 / 17 / 18 | 2 |
| Date anniversaire d'abonnement | 32 | 3 |
| Masterclass programmée (≥ 7 jours avant), rappel la veille à 18 h avec le lien, replay en ligne, report | 19, 20, 21, 37 | 2 |
| Nouveau cours en ligne | 22 | 2 |
| Cours de la semaine en vidéo (le lendemain du dernier cours de la semaine ; miniature préparée avec `miniature-mail.py`) | 43 | 2 |
| Tournoi programmé (5 jours avant, jour J), inscription, résultats le lendemain | 23, 36, 24 | 2 |
| Sortie d'un numéro de la revue | 25 | 2 |
| Lettre d'information (toutes les 1 à 2 semaines, envoyée à la main) | 26 | 2 |
| Réponse à un sujet du forum (au plus 1 par jour, regroupé) | 38 | 3 |
| Parrainage : J+30 d'abonnement / ami parrainé abonné | 41 / 42 | 3 (offre à définir) |

**Règles d'envoi à coder** : e-mails d'information seulement aux personnes qui ont accepté (case non pré-cochée) ; au plus **3 e-mails d'information par semaine** et par personne ;
pas d'e-mail de conversion (04, 05, 06, 33) aux abonnés ; pas de relance d'inactivité les 5 premiers jours ; heure de Paris ; envois entre 8 h et 21 h sauf rappels de masterclass.

**Ordre de priorité (proposition, à valider)** : quand plusieurs e-mails d'information tombent la même semaine et dépassent la limite de 3, garder dans cet ordre
et reporter le reste à la semaine suivante (ou l'abandonner s'il est daté) :
1. service et compte (transactionnels : jamais comptés ni bloqués) ;
2. paiement (08, 53, 35) ;
3. rendez-vous datés (rappel et annonce de masterclass, tournoi, cours de la semaine) ;
4. premiers pas (série de démarrage, compte gratuit 04 à 06) ;
5. bilans (14, 44, 32) ;
6. lettre d'information (26) ;
7. promotion (28, 46, 49 à 52).

**Suivi des liens (proposition, à valider)** : ajouter à chaque lien des e-mails `utm_source=email&utm_medium=email&utm_campaign=academie-<numéro>`
(ex. `academie-05`, `academie-26`), et `utm_content=<bouton|lien>` si l'outil d'envoi le permet. On lit ainsi, dans les statistiques du site,
quel e-mail amène des abonnements.


## 3. Données nécessaires (variables)

| Source | Variables |
|---|---|
| Compte | `[PRENOM]`, `[EMAIL_CONTACT]` (europe@echecs.com), `[ADRESSE_POSTALE]` (fixe) |
| Abonnement et paiement | `[FORMULE]`, `[PRIX]`, `[DATE]`, `[DATE_PROCHAIN_PAIEMENT]`, `[MOYEN_PAIEMENT]`, `[CARTE_4_CHIFFRES]`, `[MOIS_EXPIRATION]`, `[DATE_SUSPENSION]`, `[DATE_RENOUVELLEMENT]`, `[DATE_FIN]`, `[DATE_EFFET]`, `[CHANGEMENT]`, `[DUREE_ABONNEMENT]`, `[MOIS]` |
| Progression (statistiques de l'abonné) | `[SEMAINE]` (« du 9 au 15 nov. »), `[NB_JOURS_ACTIFS]`, `[NB_COURS_SUIVIS]`, `[NB_PARTIES]`, `[PARCOURS]`, `[PROGRESSION_PARCOURS]` (0 à 100), `[NB_NOUVELLES_LECONS]`, `[NB_VIDEOS_SEMAINE]`, `[NB_TOURNOIS_SEMAINE]` (relance 45), `[NB_NOUVELLES_LECONS_MOIS]`, `[NB_VIDEOS_MOIS]`, `[NB_TOURNOIS_MOIS]` (bilan du mois), `[TITRE_AUTEUR]`, `[URL_PHOTO_AUTEUR]` (e-mail 22), `[NB_LECONS]`, `[NB_EXERCICES]`, `[TAUX_REUSSITE]`, `[SERIE]`, `[SERIE_MAX]`, `[THEME_FORT]`, `[THEME_FAIBLE]`, `[MODULE]`, `[MODULE_SUIVANT]`, `[NB_LECONS_MODULE]`, `[NB_EXERCICES_MODULE]`, `[DERNIERE_LECON]`, `[LECON_SUIVANTE]`, `[DUREE_LECON]`, `[NB_LECONS_GRATUITES_RESTANTES]`, `[NB_LECONS_ANNEE]`, `[NB_EXERCICES_ANNEE]`, `[NB_LECONS_TOTAL]`, `[NB_EXERCICES_TOTAL]`, `[NB_MODULES]` |
| Masterclass | `[THEME]`, `[COACH]`, `[TITRE_COACH]`, `[URL_PHOTO_COACH]` (carrée, ≥ 128 px), `[DATE]`, `[JOUR]`, `[MOIS_COURT]`, `[HEURE]`, `[DUREE]`, `[NIVEAU]`, `[DESCRIPTION_MASTERCLASS]`, `[RESUME_MASTERCLASS]`, `[QUAND]`, `[NOUVELLE_DATE]`, `[NOUVEAU_JOUR]`, `[NOUVEAU_MOIS_COURT]` |
| Tournoi | `[NOM_TOURNOI]`, `[DATE]`, `[JOUR]`, `[MOIS_COURT]`, `[HEURE]`, `[CADENCE]`, `[NB_RONDES]`, `[PLACE]`, `[POINTS]`, `[NB_JOUEURS]`, `[VAINQUEUR]`, `[DEUXIEME]`, `[TROISIEME]` |
| Cours, revue, forum | `[TITRE_COURS]`, `[AUTEUR]`, `[NB_LECONS_COURS]`, `[DESCRIPTION_COURS]`, `[NUMERO]`, `[SOMMAIRE_1..3]`, `[AUTEUR_REPONSE]`, `[TITRE_SUJET]`, `[EXTRAIT_REPONSE]` |
| Saisie éditoriale (lettre, réactivation) | `[DESCRIPTION_LECON_SUIVANTE]`, `[NB_PUZZLES_REUSSIS]`, `[DUREE_EXTRAIT]` (« 12 min »), `[URL_MINIATURE_EXTRAIT]`, `[NB_PUZZLES_ANNEE]`, `[NB_LECONS_GRATUITES_FAITES]`, `[NB_MESSAGES_FORUM]`, `[DUREES_CADEAU]`, `[PRIX_CADEAU]`, `[PERIODE]` (« cet automne »), `[NB_NOUVELLES_LECONS_TRIMESTRE]`, `[NB_MASTERCLASSES_TRIMESTRE]`, `[NB_VIDEOS_TRIMESTRE]`, `[NB_TOURNOIS_TRIMESTRE]`, `[DESCRIPTION_UNE]`, `[DATE_ENVOI]` (date de la lettre et du récapitulatif des cours), `[DATE_TOURNOI]`, `[HEURE_TOURNOI]` (tournoi de la lettre 26), `[TITRE_UNE]`, `[NOUVEAUTE_1..3]`, `[CONSIGNE_PUZZLE]`, `[URL_IMAGE_PUZZLE]`, `[DATE_FIN_OFFRE]` |
| Parrainage | `[CODE_PARRAINAGE]`, `[PRENOM_FILLEUL]`, `[OFFRE_FILLEUL]`, `[RECOMPENSE_PARRAIN]` |

**Liste complète des statistiques à calculer** (définitions, périodes, e-mails concernés, priorités) : voir `STATISTIQUES.md`, dans ce kit.

**Durée des leçons (`[DUREE_LECON]`)** : elle n'existe pas pour toutes les leçons et ne sera pas saisie à la main. Au lancement, si la durée manque, retirer « environ [DUREE_LECON] » de la phrase (ex. « La suivante, **[LECON_SUIVANTE]**. »), sans valeur par défaut. Ensuite, elle est calculée à partir des données des élèves : médiane du temps réellement passé sur la leçon (début → fin), arrondie à 5 minutes, recalculée chaque mois. Seuil : affichée seulement après au moins 30 leçons terminées ; on écarte les sessions de moins d'1 minute et celles de plus de 2 heures (onglet resté ouvert). **À faire dès le lancement** : enregistrer l'heure de début et de fin de chaque leçon, sinon il n'y aura pas d'historique pour le calcul.

**Liens** (`[LIEN_…]`, une adresse de page du site par variable) : la liste complète est dans `EMAILS.md`. Ajouter à chaque lien
`utm_source=email&utm_medium=email&utm_campaign=<nom du fichier>` (ex. `05-gratuit-j7-offre`).

## 4. Pages et fonctions à créer sur le site

| Page / fonction | Pourquoi | Priorité |
|---|---|---|
| **Préférences e-mails + désinscription en un clic** (sans connexion) | RGPD, et exigé par Gmail / Yahoo | 1 |
| **Gestion de l'abonnement** : changer de carte, de formule, **résilier en ligne** | Obligation légale (résiliation en quelques clics) | 1 |
| **Factures** téléchargeables (ou PDF joint aux e-mails 07 et 09) | Obligation de facturation | 1 |
| **Conditions générales de vente** à jour (prix, durée, résiliation, rétractation) | Obligatoire, lien dans l'e-mail 39 | 1 |
| **Compte gratuit** : 6 leçons, forum, puzzle du jour ; offre de lancement 14,90 €/mois, 150 €/an | Message de toutes les pubs | 1 |
| **Test de placement** relié à l'e-mail 10 (`[LIEN_TEST_PLACEMENT]`) | Démarrage des abonnés | 2 |
| **Image du puzzle du jour** : PNG carré 600 px de l'échiquier (`[URL_IMAGE_PUZZLE]`) | Lettre d'information | 2 |
| **Photos des coachs** à une adresse stable (`[URL_PHOTO_COACH]`) | E-mail 19 | 2 |
| **Questionnaire de départ** (une question à choix) | E-mail 30 | 3 |
| **Parrainage** : un code et un lien par abonné, suivi des filleuls, récompense | E-mails 41, 42 (offre à définir) | 3 |
| **Ajout à l'agenda** (.ics) pour les masterclasses | Confort | 3 |
| **Carte cadeau** (3, 6 ou 12 mois, à imprimer ou envoyer par e-mail, activation sans paiement) | E-mail 52 (Noël) | 3 |

## 5. Page d'arrivée `echecs.com/academie` et suivi (1)

- **Reprendre le message des pubs** : les 5 questions (« Tu enchaînes les parties… ? »), les 4 coachs, l'offre de lancement (14,90 €/mois au lieu de 19,90 €, 150 €/an au lieu de 179,90 €), le compte gratuit.
- **Conserver les paramètres UTM** jusqu'à l'inscription et au paiement (les enregistrer avec le compte) : c'est ce qui permet de savoir quelle pub et quel réseau amènent des abonnés.
- **Pixels** : Meta (Facebook / Instagram) et TikTok, avec les événements standard `CompleteRegistration` (compte créé), `InitiateCheckout` (page de paiement) et `Purchase` / `Subscribe` (avec la valeur et la devise).
  Idéalement aussi l'API de conversions côté serveur (Meta CAPI, TikTok Events API) pour ne pas perdre les mesures bloquées par les navigateurs.
- **Statistiques du site** (GA4 ou autre) : les mêmes événements, et un tableau par `utm_source`, `utm_campaign`, `utm_content`.
- **Bandeau de consentement** aux cookies avant de charger les pixels.
- **Partage du lien** (balises Open Graph) : image `site/partage-lien-1200x630.jpg`, titre « L'Académie echecs.com », description « Progresse à ton rythme : +200 leçons, +2 000 exercices, masterclasses, tournois. »
- **En-tête de page** : la boucle vidéo muette `site/boucle-entete-site-muette-1920x1080.mp4` (et sa version 1280×720 pour les petits écrans), en lecture automatique, muette, en boucle.

## 6. Liste de contrôle avant le lancement

- [ ] SPF, DKIM, DMARC et désinscription en un clic en place
- [ ] Les 54 e-mails intégrés, variables reliées, testés sur Gmail, iPhone et Outlook
- [ ] Déclencheurs priorité 1 branchés (compte, paiement, résiliation, renouvellement annuel, suppression)
- [ ] Pages préférences, gestion d'abonnement, factures, CGV en ligne
- [ ] Page d'arrivée avec l'offre, UTM conservés jusqu'au paiement, pixels Meta et TikTok, événements de conversion vérifiés
- [ ] Compte gratuit (6 leçons, forum, puzzle du jour) et prix de lancement actifs dans le paiement
