# 3. Méthodes et approches adoptées

Cette section explique comment chacune des trois missions a été abordée, quels choix techniques ont été faits et pourquoi. L'idée a été de trouver des solutions adaptées aux contraintes réelles de l'entreprise (délais courts, budget limité, confidentialité des données et quotas d'API), tout en appliquant les méthodes vues en Master IAFA sur les sujets d'intelligence artificielle.

## 3.1. Mission 1 : choix de la solution et conception de BMS Support

### 3.1.1. Recueil des besoins et matrice de décision

Pour remplacer l'outil de ticketing du BMS Support, nous avons d'abord listé l'ensemble des besoins métier en séparant deux profils d'utilisateurs. D'un côté, les demandeurs doivent pouvoir créer un ticket sans avoir besoin de licence spécifique, ajouter des pièces jointes, suivre uniquement leurs propres demandes et recevoir des emails à chaque changement de statut. De l'autre, les administrateurs ont besoin d'une vue Kanban, de champs de qualification précis (type de demande, criticité, priorité, niveau d'action `L1` ou `L2`, `Cluster` et `Sub-Cluster`), d'un historique complet des modifications et de quelques statistiques de suivi.

Une fois ces besoins posés, une matrice de décision a été construite afin de comparer environ cinq à six outils candidats (en lignes) face aux différents besoins métier (en colonnes). En parallèle, l'équipe Digitale a été contactée pour voir ce qu'elle pouvait proposer, notamment une solution ITSM commerciale dédiée à la gestion de services. À l'issue de ce premier tri sur l'ensemble des outils étudiés, deux solutions principales se sont démarquées : la solution ITSM commerciale et le prototype sur Google Workspace. Le tableau ci-dessous présente la comparaison finale entre ces deux meilleurs candidats retenus et l'outil de ticketing actuel.

| Critère | Outil de ticketing actuel | Solution ITSM commerciale | Prototype Google Workspace (retenu) |
|---|---|---|---|
| Coût et licences | Une licence par utilisateur (bloquant pour toute la division) | Solution payante avec licences | Aucun coût supplémentaire (déjà disponible chez ADS) |
| Délai de déploiement | Déjà en place mais non généralisable | Trop long à configurer vu l'urgence | Développement et mise en place rapides |
| Complexité | Inadapté à tous les employés | Trop complexe par rapport à notre besoin | Adapté exactement aux besoins du BMS Support |
| Authentification | Gestion des accès dédiée | Intégration lourde | Automatique via le compte Google Workspace |
| Maintenance | Dépend des licences IT | Demande un administrateur dédié | Paramétrable directement dans un Google Sheet |

Après plusieurs tests et discussions avec l'équipe, nous avons écarté la solution ITSM commerciale. Elle était trop lourde pour ce que nous voulions faire, payante, et trop longue à déployer alors que le besoin était assez urgent. Nous avons donc choisi de développer un prototype interne basé sur Google Sheets et Google Apps Script.

### 3.1.2. Architecture choisie pour le prototype

Même si l'outil repose sur Google Sheets, l'objectif était d'avoir une application propre, sécurisée et facile à maintenir. Le code a donc été organisé en plusieurs couches :

<u>Séparation du backend (Google Apps Script, V8) :</u> le code serveur est découpé en trois fichiers. `Code.js` sert de point d'entrée et expose onze fonctions appelables depuis le navigateur en vérifiant l'identité de l'utilisateur. `TicketService.js` contient toute la logique métier (lecture/écriture dans Sheets, pièces jointes sur Drive, calcul des statistiques et historique). `NotificationService.js` s'occupe uniquement de l'envoi des emails via MailApp.

<u>Base de données sur cinq onglets :</u> au lieu de tout mettre dans une seule feuille, les données sont réparties dans cinq onglets (`Tickets`, `Config`, `BMS_Administrators`, `Ticket_History`, `Ticket_Attachments`). L'onglet `Config` est lu à partir du nom des colonnes et non de leur position. Cela permet à l'équipe BMS de modifier les listes déroulantes ou d'ajouter des catégories directement dans le tableur sans toucher au code.

<u>Sécurité, concurrence et réactivité :</u> l'application est déployée en mode `executeAs: USER_DEPLOYING`, ce qui évite de donner aux demandeurs un accès direct en écriture au Google Sheet. La vérification des droits administrateur (`isBmsAdmin`) est faite côté serveur sur chaque action. Pour éviter que deux utilisateurs écrasent les données en même temps, chaque écriture utilise un verrou (`LockService`), et les lectures fréquentes passent par `CacheService` (cache de 5 minutes). Côté interface (Alpine.js, Tailwind CSS, SortableJS et Chart.js), le glisser-déposer sur le Kanban met à jour l'écran immédiatement sans attendre la réponse du serveur, puis annule le mouvement automatiquement si une erreur survient.

## 3.2. Mission 2 : passer par l'API de DAISEI pour gérer nos propres embeddings

### 3.2.1. Limites du pilote actuel et changement d'approche

Aujourd'hui, le chatbot BMS est testé via un *preset* sur la plateforme DAISEI, qui regroupe la documentation de six processus. Le souci principal vient de la maintenance : la documentation du BMS change souvent, mais ni l'outil de stockage interne ni les *presets* de DAISEI ne disposent d'API pour automatiser la mise à jour des fichiers. Il faut donc retirer et réimporter les documents à la main dans l'interface web, ce qui est long, répétitif et augmente le risque de laisser des procédures obsolètes dans le chatbot.

Pour sortir de ce fonctionnement rigide, une autre approche a été retenue : utiliser directement l'API de DAISEI au lieu de passer par les *presets* de la plateforme, et créer une petite interface web avec Google Apps Script. De cette manière, nous nous affranchissons complètement du fonctionnement manuel de la plateforme et nous pouvons gérer directement nos embeddings ainsi que la mise à jour des documents.

### 3.2.2. Principe du pipeline RAG visé et évaluation prévue

Construire notre propre pipeline autour de l'API DAISEI demande de maîtriser quatre étapes simples :

<u>Découpage des documents :</u> les fichiers des six processus sont nettoyés puis découpés en morceaux de taille homogène avec un léger recouvrement. Chaque morceau garde des métadonnées (nom du processus, nom du document) pour éviter les mélanges entre processus et pouvoir citer la source dans la réponse.

<u>Calcul de nos propres embeddings :</u> chaque morceau de texte est transformé en vecteur numérique et stocké séparément de la plateforme DAISEI. Lorsqu'un document change, il suffira de recalculer uniquement ses vecteurs sans tout refaire à la main.

<u>Recherche sémantique et appel API :</u> quand un utilisateur pose une question dans l'interface Apps Script, sa question est vectorisée et comparée aux morceaux stockés par similarité cosinus. Les passages les plus proches sont envoyés à l'API de DAISEI avec une consigne claire : répondre uniquement à partir de ces extraits et indiquer si l'information n'y figure pas.

<u>Protocole d'évaluation pour la suite :</u> une fois le pipeline complet en place, nous construirons un jeu de questions de test couvrant les six processus (questions simples, questions croisant plusieurs processus et questions hors sujet). Cela permettra de comparer objectivement le *preset* actuel et notre nouvelle approche sur l'exactitude des réponses, les hallucinations, la citation des sources et le temps de réponse.

## 3.3. Mission 3 : tableaux de bord BI par rôle et pipeline d'analyse EN9100

### 3.3.1. Approche itérative pour la Business Intelligence

Sur la partie BI de la Mission 3, l'objectif est de fournir à l'équipe d'Audit Interne un tableau de bord par rôle pour suivre les audits en cours et analyser l'historique des années passées. Chaque rôle n'a pas besoin des mêmes indicateurs : un auditeur veut suivre concrètement ses audits et ses actions ouvertes, tandis qu'un responsable préfère voir les tendances globales et repérer les sujets récurrents à auditer en priorité.

Comme les besoins visuels sont plus faciles à affiner sur du concret, nous avons suivi une approche par itérations courtes : analyse des données d'audits disponibles, création rapide d'une première version de dashboard (V1), présentation à l'équipe d'audit interne, puis ajustements progressifs à partir de leurs retours.

### 3.3.2. Méthode choisie pour associer les constats à la norme EN9100

Sur la partie IA, le problème consiste à lire les constats de non-conformité issus des audits passés et à les associer automatiquement aux bons chapitres de la norme EN9100. À terme, ces résultats alimenteront directement les tableaux de bord pour montrer quels chapitres posent le plus souvent problème.

```mermaid
flowchart LR
    F["Historique des<br/>constats d'audit"] --> P["Nettoyage et préparation<br/>des textes"]
    N["Liste structurée des<br/>chapitres EN9100"] --> M["Pipeline d'analyse IA<br/>(appels API par lots)"]
    P --> M
    M --> R["Chapitre EN9100 proposé<br/>et explication"]
    R --> H["Relecture par un auditeur"]
    H --> BI["Tableaux de bord BI<br/>par rôle"]
```

La méthode mise en place suit trois points principaux :

<u>Association structurée et explicable :</u> le pipeline associe chaque constat nettoyé au référentiel EN9100 en interrogeant un modèle via API interne, et retourne le chapitre proposé avec une courte explication pour que l'auditeur puisse vérifier rapidement la cohérence du résultat.

<u>Gestion des limites de requêtes :</u> traiter tout un historique d'audits représente beaucoup d'appels API. Le pipeline a donc été prévu pour sauvegarder les résultats au fur et à mesure afin de ne pas retraiter ce qui l'a déjà été, et une demande de clé API avec un plafond de requêtes plus élevé a été faite auprès de l'équipe Digitale.

<u>Validation métier et métriques prévues :</u> dès que le traitement complet pourra tourner, nous évaluerons la qualité des résultats sur un échantillon vérifié par les auditeurs à l'aide de l'exactitude *Top-1* et *Top-3* ainsi que du score *Macro-F1* (utile car certains chapitres EN9100 apparaissent beaucoup plus souvent que d'autres). L'outil reste une aide à l'analyse : l'auditeur garde toujours la validation finale.
