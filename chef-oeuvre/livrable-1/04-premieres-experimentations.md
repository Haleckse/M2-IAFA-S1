# 4. Premières expérimentations et résultats préliminaires

Cette section présente ce qui a déjà été réalisé au premier semestre, les premiers tests menés et les limites techniques rencontrées sur les trois missions. L'avancement est différent selon les sujets : un prototype complet fonctionne déjà sur la Mission 1, les premiers tests d'API sont en cours sur la Mission 2, et une première version de dashboard ainsi qu'un pipeline IA prêt à tourner ont été produits sur la Mission 3.

## 4.1. Prototype fonctionnel BMS Support (Mission 1)

### 4.1.1. Architecture et modèle de données implémentés

Le prototype **BMS Support** tourne entièrement sur Google Workspace, sans serveur externe. Le code est développé en local puis synchronisé avec Google Apps Script (moteur V8) grâce à l'outil `clasp`.

```mermaid
flowchart LR
    subgraph Client["Navigateur (SPA)"]
        UI["Index.html et Styles.html"]
        Alpine["AppScript.html<br/>(Alpine.js, SortableJS, Chart.js)"]
        UI <--> Alpine
    end

    subgraph GAS["Google Apps Script (Backend V8)"]
        API["Code.js<br/>(doGet et 11 fonctions serveur)"]
        SVC["TicketService.js<br/>(CRUD, Lock, Cache, Stats)"]
        NOTIF["NotificationService.js<br/>(Emails HTML et texte)"]
        API --> SVC
        SVC --> NOTIF
    end

    subgraph GWS["Google Workspace"]
        SHEETS[("Google Sheets<br/>(5 onglets)")]
        DRIVE[("Google Drive<br/>(Pièces jointes par ticket)")]
        MAIL["MailApp"]
        CACHE["CacheService, LockService<br/>et PropertiesService"]
    end

    Alpine -- "google.script.run" --> API
    SVC <--> SHEETS
    SVC <--> DRIVE
    SVC <--> CACHE
    NOTIF --> MAIL
```

Les données sont stockées dans un Google Sheet composé de cinq onglets créés automatiquement au premier lancement (`ensureDatabaseInitialized`), et les pièces jointes sont rangées dans Google Drive dans un sous-dossier par ticket (`BMS_Support_Attachments/<Ticket_ID>/`).

| Onglet Google Sheets | Contenu | Rôle |
|---|---|---|
| `Tickets` | 15 colonnes (`TCK-1001`, ...) | Enregistre chaque ticket : titre, description, type, statut, priorité, criticité, demandeur, administrateur, `Action_Level` (`L1`/`L2`), `Cluster`, `Sub_Cluster` et dates |
| `Config` | 8 colonnes lues par en-tête | Permet de modifier les colonnes du Kanban, les listes déroulantes et le dossier Drive sans toucher au code |
| `BMS_Administrators` | 3 colonnes (`Email`, `Name`, `Active`) | Liste les administrateurs ; passer `Active` à `FALSE` retire les droits tout en gardant le nom affiché sur les anciens tickets |
| `Ticket_History` | 8 colonnes (`HIS-XXXXXXXX`) | Garde la trace de chaque création, modification de champ et ajout ou suppression de pièce jointe |
| `Ticket_Attachments` | 9 colonnes (`ATT-XXXXXXXX`) | Stocke les informations des fichiers déposés sur Drive (nom, type MIME, taille, lien, auteur et date) |

### 4.1.2. Fonctionnalités réalisées

L'application reconnaît automatiquement l'utilisateur grâce à son adresse Google Workspace (`Session.getActiveUser().getEmail()`) et affiche la vue adaptée à son profil :

1. **Portail Demandeur (*Requester Portal*) :** un demandeur ne voit que ses propres tickets (le filtrage est fait côté serveur). Il peut ouvrir un ticket, glisser-déposer jusqu'à cinq fichiers de 5 Mo maximum (envoyés un par un en Base64 avec une barre de progression), consulter l'historique en lecture seule et recevoir des emails automatiques à la création et à chaque changement de statut.
2. **Espace Administrateur (*BMS Administrator*) :** il donne accès à quatre vues. Le **Kanban** permet de déplacer les cartes à la souris avec une mise à jour instantanée à l'écran (et annulation automatique si la sauvegarde échoue) et propose huit filtres (recherche texte, type, administrateur, criticité, priorité, `Action_Level`, `Cluster` et `Sub-Cluster`). Le **Dashboard** affiche six indicateurs temps réel (dont le nombre de tickets `L1` et `L2` ouverts et le temps moyen de résolution) ainsi que trois graphiques Chart.js. L'onglet **Directory** liste les administrateurs avec une recherche insensible aux accents et un lien direct vers leurs tickets ouverts. Enfin, le bouton **Requester View** permet à un administrateur de voir l'écran tel qu'un demandeur le voit.
3. **Fiabilité de l'application :** côté navigateur, des compteurs de requêtes (`historyRequestSeq` et `attachmentsRequestSeq`) empêchent qu'une réponse réseau lente d'un premier ticket vienne écraser la fenêtre d'un autre ticket ouvert juste après. Côté serveur, le nombre de pièces jointes par ticket est calculé en une seule lecture globale pour éviter de multiplier les appels à Sheets, et l'envoi d'email vérifie d'abord le quota disponible dans un bloc sécurisé afin qu'une erreur d'envoi ne bloque jamais la sauvegarde d'un ticket.

### 4.1.3. Campagne d'UAT en cours, limites constatées et suite vers la production

À ce jour, le prototype BMS Support est entré en phase d'**UAT (*User Acceptance Tests*)**. Un groupe échantillonné d'utilisateurs a été constitué des deux côtés, regroupant à la fois des demandeurs (*Requesters*) et des administrateurs (*BMS Administrators*), afin de tester l'application dans des conditions proches de l'usage réel. Les participants peuvent remonter des anomalies (*findings*) ainsi que des axes d'amélioration. L'objectif principal de cette étape est de dé-risquer le projet au maximum et de vérifier qu'il n'existe aucun frein majeur avant d'aller plus loin.

En parallèle de ces tests utilisateurs, l'étude des limites de Google Workspace a mis en évidence trois points techniques à anticiper :

1. **Quotas Google Workspace :** `MailApp` est limité à 1 500 emails par jour en compte entreprise et Apps Script accepte au maximum 30 exécutions simultanées. C'est suffisant pour le volume du BMS Support, mais le cache de 5 minutes reste indispensable pour limiter la charge.
2. **Taille du Google Sheet :** même si Sheets supporte jusqu'à 10 millions de cellules, le Kanban reste fluide jusqu'à environ 2 000 tickets actifs. Il faudra donc prévoir un archivage annuel des tickets résolus.
3. **Suite après les UAT :** si les résultats des UAT sont concluants, la prochaine étape consistera à implémenter les retours jugés pertinents et à répondre à chaque auteur de *finding*, puis à mener des **tests fonctionnels** complets avant le passage en production (`access: DOMAIN` et dossier Drive partagé renseigné dans l'onglet `Config`).

## 4.2. Premiers tests avec l'API de DAISEI sous Apps Script (Mission 2)

Sur la Mission 2, nous avons commencé à tester concrètement l'alternative aux *presets* manuels de la plateforme DAISEI. Au lieu de déposer les documents des six processus à la main dans l'interface web, un premier prototype d'interface a été réalisé avec **Google Apps Script** pour appeler directement **l'API de DAISEI**.

Ces premiers essais montrent que la connexion entre Apps Script et l'API de DAISEI fonctionne bien et que l'approche est **prometteuse**. Elle confirme qu'il est possible de s'affranchir du fonctionnement de la plateforme et de préparer le calcul direct de nos propres **embeddings**, ce qui simplifiera nettement la mise à jour des documents du BMS.

En revanche, les performances de cette solution n'ont pas encore été évaluées précisément (taux de bonnes réponses, hallucinations, qualité de recherche ou temps de réponse). Cette évaluation chiffrée et la mise en place complète des embeddings feront partie des priorités du second semestre.

## 4.3. Dashboard V1 et pipeline EN9100 pour l'Audit Interne (Mission 3)

Sur la Mission 3, les deux volets ont avancé en parallèle :

1. **Volet BI :** une **première version (V1) de dashboard** a été conçue et proposée à l'équipe d'Audit Interne. Cette version sert de base de discussion et doit maintenant être affinée selon les retours (*feedbacks*) de l'équipe afin d'adapter plus précisément les graphiques à chaque rôle.
2. **Volet IA :** le **pipeline automatisé d'analyse des constats (*findings*)** pour les associer aux chapitres de la norme EN9100 est **prêt**. Le seul blocage actuel vient de la **limite du nombre de requêtes** autorisées par notre clé API actuelle, ce qui empêche de faire tourner le pipeline sur tout l'historique d'audits. Pour débloquer la situation, une demande de clé API avec un quota plus élevé a été faite auprès de l'équipe Digitale.

## 4.4. Résumé de l'avancement à fin décembre 2026

| Mission | Ce qui est déjà fait | Prochaine étape / Blocage actuel |
|---|---|---|
| Mission 1 (BMS Support) | Prototype complet sur Google Workspace actuellement en phase d'UAT auprès d'un échantillon de *Requesters* et de *BMS Administrators* | Intégration des retours UAT pertinents, réponse aux auteurs, tests fonctionnels puis mise en production (`DOMAIN`, Shared Drive) |
| Mission 2 (Chatbot BMS) | Premiers tests prometteurs d'une interface Apps Script connectée à l'API de DAISEI | Mise en place de nos propres *embeddings* et évaluation chiffrée des performances |
| Mission 3 (Audit Interne) | V1 de dashboard proposée à l'équipe et pipeline d'analyse EN9100 prêt | Prise en compte des feedbacks sur le dashboard et attente d'une clé API avec plus de requêtes |
