# E-mails Europe Échecs : bilan, audit et plan d'amélioration

Relu le 28 novembre 2026 : les 117 e-mails de `emails-ee/` (01 à 63 et 65 à 122), texte, objets, pré-en-têtes, rendu téléphone (clair et sombre)
et ordinateur. Ce document donne un avis, la liste de ce qu'il faut corriger, un plan sur 90 jours et des pistes graphiques.
**Rien n'est changé en profondeur pour l'instant** : seules les erreurs franches ont été corrigées (liste en fin de document).

## 0. Bilan de la reprise des modèles du site (25 novembre 2026)

Les 94 modèles de l'extraction qui n'avaient pas encore leur version ont été refaits : **58 nouveaux e-mails (65 à 122)**.
En regroupant les doublons du site, 94 modèles tiennent en 58. La série Europe Échecs compte maintenant **117 e-mails**.

- Page de validation (117 fiches) : https://claude.ai/artifact/RviFWXwnAD52PcX8Z1nhKv
- Correspondance modèle du site → nouvel e-mail : `EMAILS-EE.md` (tableau « Correspondance avec les modèles du site »).
- Ce qu'il faut brancher : `DEVELOPPEURS-EE.md` (section 4 quinquies pour 65 à 122).
- Contrôle : aucun débordement à 375 px, en clair comme en sombre. L'image des sweats a été retirée de l'e-mail du gagnant PrediChess (115) :
  elle affichait le « −10 % » de la promo du 4 novembre.

### Comparaison avec les 59 e-mails déjà faits

Ce qui se recoupe (à trancher) :
- **Accueil, trop d'e-mails d'un coup** : 01 (activation), 65 (bienvenue, compte créé par le joueur) et 05 (découverte de la zone de jeu) partent à quelques minutes d'écart,
  et le 63 (choisir ses e-mails) suit à J+2. Proposition : fusionner le 65 et le 05.
- **Préférences d'e-mails, trois e-mails proches** : 63 (choisir ses e-mails), 71 (préférences de données à confirmer) et 78 (newsletter à reconfirmer).
  Ils peuvent tous renvoyer vers la même page de préférences.
- **Inactivité** : les relances 25 à 27 (comptes gratuits) disent « dernière relance » à 45 jours, puis le 68 (compte supprimé après 6 mois) arrive plus tard.
  Ça se tient, puisque le 68 est un e-mail de compte, pas d'information. Mais le 68 dit « renouvelez votre abonnement », ce qui ne colle pas pour un compte gratuit.
- **Newsletter** : le modèle du site annonçait un envoi « du 1er au 5 du mois », alors que le 33 part chaque lundi. Le 77 dit « chaque semaine », comme le 33.
- **Parrainage (117)** : la « période d'essai doublée » vient du modèle actuel du site. Aucune période d'essai n'apparaît dans les formules ni dans les 59 autres e-mails :
  il faut confirmer qu'elle existe encore.
- **Pas repris** : `questionnaire_satisfaction_fr` (déjà couvert par le 47), `cmdsent` (couvert par le 52), `ccas_tournament_soon` (remplacé par l'e-mail 10 « annonce du tournoi » de la série CCAS).

Ce qui ne se recoupe pas : jeu en différé, tournois, événements, fair-play, support, PrediChess et parrainage sont tous des sujets nouveaux.

### Doublons du site regroupés

- relance1/relance2 web et revue : textes identiques, déjà remplacés par 10, 29, 16 et 30
- `relancepackprogresser` et `relanceoldpackjeu` : un seul texte
- fair-play : 8 modèles → 3 e-mails (104, 105, 106)
- horaires de tournoi : 3 réponses → 1 (92) ; ronde décalée : 2 → 1 (94)
- `problem_solved` et `_user`, invitation et rappel de parrainage, `mail_direct` et `support_mail_direct` : identiques deux à deux, un e-mail à chaque fois

### Erreurs corrigées dans les modèles actuels

- `tourn_end` avait pour objet « Invitation à rejoindre le tournoi »
- Horaires des tournois : en GMT sur le site, maintenant en heure de Paris
- « 1 email par jour pendant x jours », et des fautes : parmis, Dancs, il vous ait, a commencée, gène, compte à rebour, Faîtes,
  « aucune action est nécessaire », guillemet en trop dans `refuscommentaire`
- Signatures « L'équipe Simple Chess » et « Europe Echecs » sans accent, et « Cher membre » : le tout est remplacé
- `welcome_subscription` envoyait le mot de passe en clair (déjà supprimé dans le 07)

### À voir avec les développeurs

- **108 (message d'un joueur)** : on y répond en répondant à l'e-mail, ce qui dévoile l'adresse de l'expéditeur au destinataire. Il faudrait passer par une messagerie du site.
- **52 (commande expédiée)** : le modèle actuel du site passe par le site tiers parcelsapp.com pour le suivi. Mieux vaut le lien du transporteur.
- **103 (invitation masterclass)** : il faut entrer un code promo dans le panier, ce qui est lourd. Un lien d'inscription direct serait plus simple.
- **97 (instructions de tournoi)** : raccourci en 5 étapes. Le texte complet est mieux sur une page d'aide.

### Questions encore ouvertes

Date limite de commande pour Noël (40), mot de passe en multicompte (02), activation et connexion Google/Apple (01),
modules de la boutique (54, 56, 57) et page de préférences à créer (63).

## 1. En une minute

- **La base est solide.** Un seul moteur, une seule mise en page, des textes relus, aucune variable inventée, aucun débordement à 375 px, mode sombre testé.
  Les 94 modèles du site sont tous couverts, et 16 doublons du site disparaissent.
- **Le vrai risque n'est plus le texte, c'est la pression.** Un nouveau membre peut recevoir 5 à 7 e-mails en une semaine (01, 65, 05, 06, 24, 63, puis 58 s'il s'abonne),
  et un membre actif jusqu'à 4 e-mails d'information par semaine (33, 43, 28, plus une promo 34). Sans règle de pression commune, les désinscriptions monteront.
- **Trois chantiers d'abord** : (1) une règle de pression et de priorité entre e-mails, (2) une seule page de préférences pour 63, 71 et 78,
  (3) des objets et pré-en-têtes plus courts et moins répétitifs (40 objets sur 117 commencent par « Votre », 22 répètent « Europe Échecs », que l'expéditeur affiche déjà).

## 2. Ce qui marche bien (à garder)

- **Le titre en deux temps** (« À vous | de jouer ! ») et le bandeau marine : on reconnaît Europe Échecs d'un coup d'œil, chaque rubrique a sa couleur de logo et sa pièce.
- **Les e-mails de service sont nets** : une phrase qui dit ce qui se passe, un encadré de faits (date, montant, partie), un seul bouton. C'est ce qu'on attend d'un mail de compte ou de tournoi.
- **Les relances d'abonnement** (10, 29, 32, 21) ont une vraie logique de séquence : rappel, dernier jour, expiration, reconquête à J+30, avec un angle différent à chaque fois.
- **Les tarifs sont écrits en clair**, et le tarif revue + Pack est limité aux formules 1 et 2 ans, comme confirmé.
- **Aucune promesse inventée** : quand une donnée manque, elle reste en variable.

## 3. À corriger avant la mise en service

| Priorité | Problème | E-mails | Correction proposée |
|---|---|---|---|
| 1 | Trop d'e-mails à l'inscription | 01, 65, 05, 06, 24, 63 | Fusionner 65 et 05 (un seul « bienvenue + zone de jeu ») ; décaler 63 à J+5 ; pas plus d'un e-mail d'information par jour |
| 1 | Pas de règle de pression | tous les e-mails d'information | Au plus 3 e-mails d'information par semaine et par personne ; ordre de priorité : service > paiement > relance d'abonnement > premiers pas > bilans > newsletter > promo |
| 1 | Trois e-mails de préférences | 63, 71, 78 | Une seule page « Mes e-mails » (fréquence, sujets, pause de 30 jours) ; 71 et 78 y renvoient |
| 1 | 295 variables | tous | Une valeur par défaut pour chacune, ou pas d'envoi : aucune variable ne doit partir telle quelle (`_emails-ee_variables.txt` en donne la liste) |
| 2 | Heure en GMT sur le site | 04 et les tournois | Tout en heure de Paris (04 corrigé ici ; le site doit convertir l'heure) |
| 2 | Compte gratuit relancé pour « renouveler son abonnement » | 68 | Deux variantes : compte gratuit (« reconnectez-vous ») et ancien abonné (« renouvelez ») |
| 2 | Réponse qui dévoile l'adresse e-mail | 108 | Répondre par une messagerie sur le site, pas par e-mail |
| 2 | « Période d'essai doublée », « Jeu en Direct » | 117, 119, 120 | Vérifier que ce bonus de parrainage existe encore avec les formules actuelles, sinon réécrire |
| 2 | Suivi de colis par un site tiers | 52 | Lien direct du transporteur |
| 3 | « Ne répondez pas à cet e-mail » | 114, 115, 116 | Une adresse de réponse lue par quelqu'un : meilleure délivrabilité, moins de frustration |
| 3 | Masterclass offerte via un code promo dans le panier | 103 | Lien d'inscription direct, déjà validé |
| 3 | Accords au masculin (« inscrit », « invité », « le bienvenu ») | 77, 87, 102, 117 | Tournures neutres : « Inscription confirmée », « Bienvenue ! » |

## 4. Textes (copywriting)

**Diagnostic :** les textes ont déjà une voix (vouvoiement chaleureux, phrases courtes, vocabulaire des joueurs). On ne réécrit pas : on resserre.

- **Objets.** Retirer « Europe Échecs » quand l'expéditeur le dit déjà (01, 02, 03, 04, 10, 16, 17, 20, 28, 44, 49, 77, 78…). Varier les débuts :
  mettre en tête ce qui concerne le lecteur (le pseudo de l'adversaire, la date, le montant, le résultat), comme le font déjà le 79 (« TourDeFrance a joué : à vous ! ») et le 81.
- **Pré-en-têtes.** 15 dépassent 100 caractères et seront coupés sur téléphone (07, 22, 28, 30, 39, 40, 41, 50, 59, 68, 71, 74, 95, 115, 117). Viser 40 à 90 caractères, le fait le plus utile en premier.
- **Points d'exclamation.** Bien dans les titres de fête (bienvenue, victoire PrediChess, parrainage validé) ; à retirer des e-mails de service et de paiement.
- **Boutons.** Ils disent déjà ce qu'on obtient (« Jouer mon coup », « Activer mon Pack Intégral »). À garder : ne jamais revenir à « En savoir plus ».
- **Exemples d'objets à tester** (même promesse, sans rien inventer) :
  - 06 offre de bienvenue : « −25 % sur les Packs 1 et 2 ans, pendant 48 h » / « [PSEUDO], votre code de bienvenue : −25 % »
  - 10 échéance : « Votre [SERVICE] s'arrête le [DATE_FIN] » / « [PSEUDO], votre abonnement arrive à échéance »
  - 21 reconquête : « Ce qui a changé depuis votre départ » / « [PSEUDO], la zone de jeu vous attend »
  - 46 panier abandonné : « Votre [SERVICE] est resté dans le panier » / « Il ne manque qu'un clic pour votre [SERVICE] »
  - 57 panier boutique : « [NOM_ARTICLE_1] vous attend dans votre panier »

## 5. Graphisme : trois pistes (à choisir, rien n'est changé)

1. **Deux gabarits au lieu d'un.** Garder le bandeau marine pour les e-mails d'information et les grands moments ; créer un gabarit **compact** pour les
   notifications fréquentes (jeu en différé, tournois, fair-play, support : 79 à 114) : en-tête blanc de 60 px, logo bleu, pas de pièce ni de damier,
   le fait principal en première ligne. On lit tout sans faire défiler, et les e-mails marketing restent plus visibles par contraste.
2. **Gabarit « Revue » pour l'éditorial.** Newsletter, revue, problème de la semaine, vidéos de la semaine (33, 42, 43, 28) : titres en serif, filet fin,
   grande image d'article, comme une page de magazine. Ça rapproche les e-mails de la revue papier, l'actif le plus ancien de la marque (depuis 1959).
3. **Diagrammes générés.** Pour 79 (coup joué), 81 (partie terminée), 43 (problème) et 45 (cap franchi), une image de l'échiquier générée par le site
   avec la vraie position, plutôt qu'une image générique. C'est le visuel le plus « échecs » possible, et il est différent à chaque envoi.

**Maquettes** (actuel à gauche, puis la piste, sur 4 ou 5 e-mails chacune) : (page supprimée le 29 novembre 2026, tout est appliqué) — générées par `scripts/maquettes-ee.py`.
Recommandation : compact + diagramme pour le jeu en différé et les tournois, Revue pour l'éditorial, gabarit actuel pour tout le reste.

**Validé et appliqué le 28 novembre 2026** : gabarit compact pour 79 à 114, gabarit Revue pour 28, 33, 42 et 43, diagramme de la vraie position dans 79 et 81, coups en notation figurine (♘f3, ♗b5, ♕xf7#). Détails techniques : `DEVELOPPEURS-EE.md`, section 4 sexies.

**Nouvelles pistes (29 novembre 2026, à choisir, rien n'est changé)** : (page supprimée le 29 novembre 2026) — générées par `scripts/maquettes-ee-2.py`.
1. **Feuille de partie** (jeu, tournois, bilans) : titre dans un cadre comme l'en-tête d'une feuille de notation, tableaux encadrés de marine, fond papier crème.
2. **Affiche jaune** (offres : 06, 24, 34, 39 à 41, 23) : bandeau jaune pleine largeur, titre très gros, pièce marine.
3. **Carte de membre** (abonnement : 07, 08, 10, 20, 29, 32, 48) : une carte au pseudo du joueur, avec sa formule et sa date.

**Décidé le 29 novembre 2026** : Affiche jaune retenue (sans pièce, titre centré) pour 06, 23, 24, 34, 39, 40 et 41 ; Carte de membre retenue pour 07, 08, 10, 20, 29, 32 et 48 ; Feuille de partie abandonnée. La pièce en filigrane est retirée de tous les bandeaux.

**Relecture complète des 117 e-mails (29 novembre 2026)** :
- 14 et 15 : « Elle laisse la place » → « Cette formule laisse la place » (erreur de grammaire).
- 97 : apostrophe droite dans « l'œil » corrigée (le moteur traite maintenant toutes les lettres, œ compris).
- 68 : le pré-en-tête parlait de se reconnecter, ce que le modèle du site ne dit pas → « Pour le conserver, renouvelez votre abonnement. »
- Espaces insécables ajoutées : « n° » devant le numéro de commande, « Pack Jeu+ », « Pack Intégral » (jamais coupés en fin de ligne), « 42 parties ».
- Accords neutres : « Inscription confirmée » au lieu de « Vous êtes inscrit » (77, 87, 102), « Une invitation pour vous » (86), « une place vous est offerte » (103), « Membre Europe Échecs » (07), « votre abonnement a un an » (47, 48), « Son auteur vous donne rendez-vous » (62), 56, 83, 85, 88, 97, 117.
- Signature « Cordialement » au lieu de « Bonnes parties ! » dans les e-mails délicats : paiement refusé (18, 31), suppression (66), inscription refusée (100), problème traité (107), commentaire refusé (109), adresse en erreur (122).
- 115 : « Première place » dans le pré-en-tête (l'exposant ne s'affiche pas dans la boîte de réception).

## 6. Plan sur 90 jours (AARRR)

**Objectif principal :** le nombre d'abonnés payants actifs (Pack Jeu+ ou Pack Intégral, au moins une connexion dans le mois).

| Semaines | Étape | Actions | Étape du parcours |
|---|---|---|---|
| 1–2 | Débloquer | Trancher les points ouverts (40 Noël, 02, 01, boutique, 117) ; fixer la règle de pression ; SPF, DKIM, DMARC, désinscription en un clic | toutes |
| 1–2 | Remplacer l'existant | Mettre en ligne les e-mails qui remplacent des modèles du site : 01 à 04, 07 à 11, 16, 17, 29, 30, 51 à 53, 65 à 122 | Activation, Rétention |
| 3–4 | Fondations | Page « Mes e-mails » (63, 71, 78) ; UTM sur tous les liens (`utm_source=email&utm_campaign=ee-<numéro>`) ; envois de test sur Gmail, iPhone et Outlook | toutes |
| 5–8 | Accélérer | Bienvenue et premiers pas (06, 24, 58 à 60, 63) ; paiement mensuel (18 à 20, 31) ; relances et reconquête (10, 29, 32, 21, 23) | Activation, Revenu |
| 9–12 | Faire durer | Bilans (44, 45, 49), anniversaire (48), satisfaction (47), boutique (54, 56, 57), parrainage relancé aux moments de satisfaction (45, 48, 53) | Rétention, Parrainage |
| 9–12 | Tester | Un test A/B d'objet par mois, sur les e-mails à fort volume (06, 10, 33) | Revenu |

**Mesures à suivre chaque semaine :**
- Activation : part des nouveaux abonnés qui font un exercice, regardent une vidéo ou ouvrent la revue dans les 7 jours (cohortes dont les 7 jours sont écoulés seulement).
- Revenu : taux de renouvellement après 10/29/32, taux de récupération des paiements refusés (18/31), ventes avec le code de bienvenue (06/24).
- Santé de la liste : désinscriptions sous 0,3 % par envoi, plaintes pour spam sous 0,1 %. Au-delà, on baisse la pression avant de toucher aux textes.

## 7. Nouvelles idées (à valider, aucune n'est faite)

- **Parrainage au bon moment** : un petit bloc « Invitez un ami » dans 45 (cap franchi), 48 (anniversaire) et 53 (commande livrée), là où le membre est content.
- **Clubs et entraîneurs** (offre multicompte) : une courte séquence pour les gestionnaires (bienvenue, comment inviter, bilan du groupe au mois) ;
  c'est aussi la seule cible où une prospection par e-mail aurait du sens (clubs, écoles), à faire depuis une adresse dédiée et avec une liste vérifiée.
- **Après une masterclass ou un tournoi d'Europe Échecs** : un e-mail de remerciement avec le replay ou les résultats, et la prochaine date.
- **Pause plutôt que désinscription** : sur la page « Mes e-mails », un bouton « Pause 30 jours », qui retient une partie de ceux qui partiraient.

### Autres suggestions (28 novembre 2026, à valider, aucune n'est faite)

**Garder les joueurs (rétention)**
1. **« Plus que 24 h pour jouer »** (jeu en différé) : rappel avant de perdre au temps. C'est l'e-mail le plus utile qui manque : une partie perdue au temps fait souvent partir le joueur.
2. **Récapitulatif quotidien au lieu d'un e-mail par coup** (79) : option « un e-mail par jour » pour les joueurs qui ont plusieurs parties en cours. Moins d'e-mails, moins de désinscriptions.
3. **Raison du départ en un clic** dans le 11 (abonnement annulé) : 4 ou 5 choix (prix, manque de temps, contenus, technique, autre). On apprend pourquoi les gens partent, et le 21 (reconquête) peut s'adapter à la réponse.
4. **Passer au mois plutôt qu'annuler** : dans le 10 et le 29 (échéance d'un abonnement de 1 ou 2 ans), rappeler que le paiement au mois existe dès 4,90 €, pour ceux qui hésitent à reprendre un an.
5. **Arrêt automatique des e-mails d'information** après 6 mois sans ouverture ni connexion, avec un dernier e-mail « On arrête ? ». Ça protège la délivrabilité de tous les autres envois.

**Faire venir et activer**
6. **Avant les grands événements** (championnat du monde, Olympiades, championnat de France) : un e-mail « Suivez le match en direct sur Europe Échecs » avec l'invitation à jouer au PrediChess. Le PrediChess existe déjà et donne des lots (115, 116) : il ne manque que l'e-mail qui y amène.
7. **Abonnés à la newsletter sans compte** (77) : 2 ou 3 e-mails pour créer un compte gratuit et jouer une première partie.
8. **Les applications mobiles** : un e-mail aux joueurs qui ne jouent que sur ordinateur, avec les liens iPhone et Android (ces liens existent déjà dans le 117).

**Vendre plus (revenu)**
9. **Cadeaux toute l'année, pas seulement à Noël** : Fête des pères (juin) et rentrée des clubs (septembre), sur le modèle de 39 à 41.
10. **Carte cadeau non activée** : un rappel au destinataire 30 jours après (« Votre cadeau vous attend »), puis un e-mail à l'acheteur quand le cadeau est activé. Le second fait souvent racheter.
11. **Changement de tarif** : un modèle prêt à l'emploi pour prévenir les abonnés au mois avant une hausse (à envoyer avant d'appliquer un nouveau prix à un abonnement en cours, avec la date d'effet et la façon de résilier ; le délai exact est à vérifier avec le service juridique).

**Communauté et contenus**
12. **Appel aux parties des lecteurs** : inviter les abonnés à envoyer une partie, dont une est commentée dans la revue ou en vidéo. Ça crée du contenu et de l'attachement. À valider avec la rédaction.
13. **Battle de puzzles du mois** : un classement mensuel des battles (110, 111 existent déjà), annoncé par e-mail aux participants.

**Prospection par e-mail (B2B uniquement, depuis une adresse dédiée, listes vérifiées)**
14. **CSE et comités d'entreprise** : cartes cadeaux et abonnements en volume pour Noël et les fêtes. L'accord de l'Académie echecs.com avec la CCAS montre que ce type de partenariat fonctionne.
15. **Clubs, écoles, comités départementaux** : offre multicompte et organisation de tournois sur la zone de jeu (les e-mails de tournoi 86 à 97 sont prêts).
Je peux écrire ces deux séquences de prospection (3 e-mails chacune, courtes, sans pièce jointe ni suivi d'ouverture).

### Nouvelles idées marketing (29 novembre 2026, à valider)

16. **Test « Quel est votre niveau ? »** : 10 positions, un Elo estimé, une formule conseillée ; outil gratuit qui ramène des comptes qualifiés (positions à vérifier par un joueur fort).
17. **Défi « 30 jours de tactique »** : un exercice par jour, seulement pour les inscrits au défi, puis bilan au jour 30 et passage au Pack Jeu+.
18. **Clubs partenaires** : un code par club, une offre pour ses membres, un avantage pour le club ; 5 clubs pilotes, suivi par code.
19. **Trophées des lecteurs** : vote pour la partie de l'année (5 parties choisies par la rédaction), résultat en janvier avec le 49.
20. **Pages « parties célèbres » tirées des archives de la revue**, une page par partie pour la recherche Google (archives et droits à vérifier).

Pas retenu : la partie du jour et le Black Friday (écartés), et la prospection par e-mail auprès des particuliers (non sollicitée, et contraire au RGPD).

## 7 bis. Conseil marketing, dernière passe (simulation) et priorisation finale

Avis simulés d'après les méthodes publiées de chaque auteur (pas leur avis réel) : April Dunford, Ann Handley, Eugene Schwartz, et Claude Hopkins en contradicteur. Le détail est dans le doc « Bilan, audit et plan ».
- **Dunford** : contre le gratuit (grandes plateformes, vidéos gratuites), la zone de jeu seule perd ; se positionner comme la référence francophone pour progresser (revue depuis 1959, vidéos de Maîtres et Grands Maîtres, livres).
- **Handley** : 117 e-mails signés « L'équipe » sonnent comme une institution ; varier les signataires, une lettre mensuelle écrite à un lecteur.
- **Schwartz** : adapter la première ligne au niveau de connaissance du public (ancien abonné, compte gratuit, lecteur papier) ; dire la méthode plutôt que « progressez » ; reprendre les mots des joueurs (questionnaire 47).
- **Hopkins** : rien n'est encore mesuré ; geler les nouvelles idées 3 mois, un test par mois, chiffres précis plutôt que « des milliers ».

**Priorisation finale :**
1. Mettre en service et mesurer (UTM, tableau de bord ventes, réabonnements, désinscriptions).
2. Règle de pression et page « Mes e-mails ».
3. Positionnement « référence francophone pour progresser » dans les e-mails qui vendent.
4. Lettre mensuelle signée, avec « Il y a 50 ans dans Europe Échecs » si les archives le permettent.
5. Deux tests à petite échelle : défi « 30 jours de tactique » et 5 clubs partenaires.
6. Puis un test d'offre sur le 06.
Tout le reste attend les résultats des trois premiers mois.

**Fait le 3 décembre 2026** : objets réécrits (plus aucun ne commence par « Votre », « Europe Échecs » retiré sauf au 65), pré-en-têtes ramenés à 90 caractères au plus, points d'exclamation retirés des e-mails de service, de paiement et de commande.

## 8. Corrections faites pendant l'audit

- 04 : heure de la suppression en heure de Paris (au lieu de GMT).
- 33 (exemple de la newsletter) : « Grand Maître » avec les majuscules.
- 118 : pré-en-tête au neutre (« Après [NB_PARTIES_PARRAINAGE] parties jouées, votre parrainage sera validé »).
- 115 : image des sweats retirée (elle affichait le −10 % d'une promo passée) ; 77 : fréquence de la newsletter alignée sur le 33 (chaque semaine).
- Variable du parrainage renommée `[NB_PARTIES_PARRAINAGE]` (elle avait le même nom que celle du bilan mensuel 44).
- Balayage automatique des 117 e-mails : orthographe de la marque, tutoiement, majuscules des pièces et des titres, ponctuation française, mots répétés : rien d'autre à signaler.
