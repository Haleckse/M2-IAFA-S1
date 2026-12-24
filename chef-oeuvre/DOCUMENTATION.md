# Documentation Technique : BMS Support (Ticketing & Kanban)

## 1. Présentation générale

**BMS Support** est une application web interne de gestion de tickets et de suivi Kanban construite entièrement sur l'écosystème **Google Workspace** (Google Apps Script, Google Sheets, Google Drive et MailApp), sans serveur externe ni base de données tierce.

Elle distingue deux profils utilisateurs identifiés automatiquement par leur email Google Workspace (`Session.getActiveUser().getEmail()`) :

- **Requester (Demandeur)** :
  - Crée des tickets avec pièces jointes (glisser-déposer, jusqu'à 5 fichiers de 5 Mo max).
  - Suit uniquement ses propres tickets dans le **Requester Portal**.
  - Consulte le détail en lecture seule, les pièces jointes (avec ajout possible) et l'historique d'activité.
  - Reçoit des emails automatiques à la création et à chaque changement de statut.
- **BMS Administrator** (listé avec `Active = TRUE` dans l'onglet `BMS_Administrators`) :
  - **Kanban** : vue par colonnes de statut, glisser-déposer avec mise à jour optimiste (*Optimistic UI*), filtres multicritères (recherche texte, type, administrateur, criticité, priorité, Action Level `L1`/`L2`, Cluster, Sub-Cluster).
  - **Édition complète** : qualification des tickets (assignation via sélecteur avec recherche, `Action_Level`, `Cluster`, `Sub-Cluster`, gestion des pièces jointes) et timeline d'historique en direct.
  - **Dashboard** : 6 KPIs temps réel (dont `L1` et `L2` ouverts) et 3 graphiques (statuts, charge ouverte par administrateur, répartition par type de demande).
  - **Directory** : annuaire consultable et filtrable des BMS Administrators avec nombre de tickets ouverts cliquable et synchronisation manuelle avec Google Sheets.
  - **Requester View** : bouton d'aperçu permettant à un BMS Administrator de visualiser le portail Requester en 1 clic sans modifier ses droits.
  - Reçoit un email de notification lorsqu'un ticket lui est assigné.

---

## 2. Stack technique

### Backend (Google Apps Script, Runtime V8)
| Composant | Rôle |
|---|---|
| **Google Apps Script (V8)** | Serveur Web App (`HtmlService`) et logique métier JavaScript moderne |
| **Google Sheets (`SpreadsheetApp`)** | Base de données relationnelle légère (5 onglets) |
| **Google Drive (`DriveApp`)** | Stockage des pièces jointes organisées par ticket |
| **Email (`MailApp`)** | Envoi des notifications HTML + texte brut |
| **Concurrence (`LockService`)** | Verrou script (timeout 10 s) pour éviter les collisions d'écriture simultanées |
| **Cache (`CacheService`)** | Mise en cache serveur (5 min) de la configuration, de l'annuaire et des statistiques |
| **Propriétés (`PropertiesService`)** | Mémorisation de l'ID du dossier racine Google Drive des pièces jointes |

### Frontend (Single Page App servie via `HtmlService`)
| Librairie | Version / Source | Rôle |
|---|---|---|
| **Alpine.js** | `3.14.1` (jsDelivr) | Réactivité UI, gestion d'état, modales, filtres, combobox |
| **Tailwind CSS** | Play CDN (`cdn.tailwindcss.com`) | Design system et mise en page responsive |
| **SortableJS** | `1.15.2` (jsDelivr) | Drag & Drop fluide entre colonnes du Kanban |
| **Chart.js** | `4.4.3` (jsDelivr) | Graphiques du Dashboard (barres verticales, horizontales, doughnut) |
| **Lucide Icons** | `latest` (unpkg) | Icônes de navigation et boutons |

### Outillage de développement
- **`clasp`** (Command Line Apps Script Projects) : synchronisation locale ↔ Google Apps Script (`.clasp.json`, non poussé en production).

---

## 3. Architecture globale & flux de données

```mermaid
flowchart LR
    subgraph Client["Navigateur (SPA)"]
        UI["Index.html + Styles.html"]
        Alpine["AppScript.html (Alpine.js / SortableJS / Chart.js)"]
        UI <--> Alpine
    end

    subgraph GAS["Google Apps Script (Backend V8)"]
        API["Code.js (doGet + 11 endpoints RPC)"]
        SVC["TicketService.js (CRUD, Lock, Cache, Stats)"]
        NOTIF["NotificationService.js (Emails HTML)"]
        API --> SVC
        SVC --> NOTIF
    end

    subgraph GWS["Google Workspace"]
        SHEETS[("Google Sheet (5 onglets)")]
        DRIVE[("Google Drive (BMS_Support_Attachments)")]
        MAIL["MailApp (Gmail)"]
        CACHE["CacheService + LockService + PropertiesService"]
    end

    Alpine -- "google.script.run" --> API
    SVC <--> SHEETS
    SVC <--> DRIVE
    SVC <--> CACHE
    NOTIF --> MAIL
```

### Cycle de vie d'une requête
1. L'utilisateur ouvre l'URL Web App (`/exec`) → `doGet()` vérifie/initialise la structure du Google Sheet (`ensureDatabaseInitialized()`) et sert `Index.html` (qui inclut `Styles.html` et `AppScript.html` via `<?!= include(...) ?>`).
2. Au chargement, Alpine.js appelle `init()` → `callServer('getInitialData')`.
3. `Code.js` identifie l'utilisateur via `Session.getActiveUser().getEmail()`, vérifie son rôle dans `BMS_Administrators`, puis retourne `{ userEmail, isBmsAdmin, config, tickets }`.
4. Toutes les actions suivantes (création, drag & drop, édition, upload, historique, stats) passent par le wrapper Promise `callServer(fnName, ...args)` qui renvoie toujours `{ success: true, data }` ou `{ success: false, error }`.

---

## 4. Modèle de données (Google Sheets & Drive)

Le classeur Google Sheets contient **5 onglets** créés et maintenus automatiquement :

### 1. `Tickets` (15 colonnes)
| Col | En-tête | Type / Valeurs | Description |
|---|---|---|---|
| A | `ID` | `TCK-1001`, … | Identifiant unique auto-incrémenté |
| B | `Title` | Texte | Titre court du ticket (obligatoire) |
| C | `Description` | Texte multiligne | Détail de la demande |
| D | `Request_Type` | Liste `Config` | Type de demande (`None`, `Action on metadata`, …) |
| E | `Status` | Liste `Config` | `New`, `In Progress`, `Pending`, `Resolved` |
| F | `Priority` | Liste `Config` | `None`, `Default` *(défaut)*, `Urgent` |
| G | `Criticality` | Liste `Config` | `None` *(défaut)*, `Low`, `Medium`, `High` |
| H | `BMS_Administrator` | Email (minuscules) | Administrateur assigné (vide = `Unassigned`) |
| I | `Requester` | Email (minuscules) | Demandeur (préservé, non modifiable) |
| J | `Action_Level` | `L1` / `L2` | Niveau d'action (`L1` par défaut, badge vert/bleu) |
| K | `Created_At` | ISO-8601 | Date/heure de création |
| L | `Updated_At` | ISO-8601 | Date/heure de dernière modification |
| M | `Resolved_At` | ISO-8601 ou vide | Renseigné au passage en `Resolved`, vidé si réouvert |
| N | `Cluster` | Liste `Config` | Classification admin (`None` par défaut) |
| O | `Sub_Cluster` | Liste `Config` | Sous-classification admin (`None` par défaut) |

### 2. `Config` (8 colonnes, lues par nom d'en-tête)
| En-tête | Contenu |
|---|---|
| `Statuses` | Colonnes du Kanban (`New`, `In Progress`, `Pending`, `Resolved`) |
| `Priorities` | `None`, `Default`, `Urgent` |
| `Criticalities` | `None`, `Low`, `Medium`, `High` |
| `Request_Types` | Les 8 types de demandes BMS |
| `Action_Levels` | `L1`, `L2` |
| `Clusters` | Les 8 valeurs de Cluster (`None`, `Documents`, …) |
| `Sub_Clusters` | Les 17 valeurs de Sub-Cluster (`None`, `BDR - Support Request`, …) |
| `Attachments_Folder_ID` | *(Cellule ligne 2, optionnel)* ID d'un dossier Google Drive / Shared Drive personnalisé |

> **Note** : les colonnes de `Config` sont lues par **nom d'en-tête** (insensible à la casse), pas par position fixe. Vous pouvez donc réordonner les colonnes ou éditer les valeurs directement dans Google Sheets sans casser le code.

### 3. `BMS_Administrators` (3 colonnes)
| En-tête | Description |
|---|---|
| `Email` | Adresse email Google Workspace (clé unique, en minuscules) |
| `Name` | Nom complet affiché partout dans l'interface et les emails |
| `Active` | `TRUE` = accès admin + visible dans les sélecteurs ; `FALSE` = accès révoqué tout en conservant l'affichage du vrai nom sur les anciens tickets |

### 4. `Ticket_History` (8 colonnes)
`History_ID` (`HIS-XXXXXXXX`), `Ticket_ID`, `Timestamp`, `Actor`, `Action` (`CREATED` / `UPDATED`), `Field`, `Old_Value`, `New_Value`.

Champs suivis automatiquement : `Status`, `BMS_Administrator`, `Priority`, `Criticality`, `Request_Type`, `Action_Level`, `Cluster`, `Sub_Cluster`, `Title`, `Description`, ainsi que les ajouts/suppressions d'`Attachment`.

### 5. `Ticket_Attachments` (9 colonnes) + Google Drive
`Attachment_ID` (`ATT-XXXXXXXX`), `Ticket_ID`, `File_Name`, `Mime_Type`, `Size_Bytes`, `Drive_File_ID`, `Drive_URL`, `Uploaded_By`, `Uploaded_At`.

Les fichiers binaires sont stockés dans Google Drive sous :
`BMS_Support_Attachments/<Ticket_ID>/<File_Name>` (créé automatiquement à côté du Google Sheet, ou dans le dossier défini par `Config` → `Attachments_Folder_ID`).

---

## 5. Explication détaillée de chaque fichier

### `Code.js` (`Code.gs`) : Point d'entrée & API serveur
Rôle : exposer les fonctions globales appelables par Google Apps Script (`doGet`, `initDatabase`) et par le frontend via `google.script.run`.

- **`doGet(e)`** : appelle `TicketService.ensureDatabaseInitialized()`, évalue `Index.html` et configure le titre (`BMS Support | Ticketing & Kanban`), le viewport et `XFrameOptionsMode.ALLOWALL`.
- **`include(filename)`** : permet d'injecter `Styles.html` et `AppScript.html` dans `Index.html`.
- **`initDatabase()`** : fonction manuelle exécutable depuis l'éditeur Apps Script pour initialiser tous les onglets, créer le dossier Drive et déclencher les autorisations OAuth.
- **11 endpoints RPC** (tous protégés par `getCurrentUserEmail_()` et `try/catch`) :
  - Lecture : `getInitialData()`, `getTickets()`, `getTicketHistory(ticketId)`, `getTicketAttachments(ticketId)`, `getDashboardStats(forceRefresh)`, `refreshConfig()`.
  - Écriture : `createTicket(payload)`, `updateTicketStatus(ticketId, newStatus)`, `updateTicket(payload)`, `uploadTicketAttachment(ticketId, filePayload)`, `deleteTicketAttachment(ticketId, attachmentId)`.
- **Contrôle d'accès** : `updateTicketStatus`, `updateTicket`, `getDashboardStats` et `deleteTicketAttachment` refusent explicitement tout utilisateur non-`isBmsAdmin`.

---

### `TicketService.js` (`TicketService.gs`) : Cœur métier & persistance
Organisé en module IIFE (`const TicketService = (function () { ... })();`) pour encapsuler les constantes et helpers privés (`*_`).

- **Initialisation & migrations douces** :
  - `initDatabase()` / `ensureDatabaseInitialized()` créent automatiquement les onglets manquants (`Tickets`, `Config`, `BMS_Administrators`, `Ticket_History`, `Ticket_Attachments`).
  - `ensureTicketHeaders_()` complète automatiquement les en-têtes manquants sur `Tickets` (`Cluster`, `Sub_Cluster`).
  - `cleanupConfigSheet_()` supprime les anciennes colonnes obsolètes (`Agents` / `BMS_Administrators` dans `Config`) et ajoute les nouvelles colonnes si elles manquent.
- **Configuration & Annuaire (`getConfig`)** :
  - Mis en cache 5 minutes (`CACHE_KEY_CONFIG = 'TICKETING_CONFIG_V7'`).
  - Construit `bmsAdminDirectory` (trié par nom), `bmsAdministrators` (emails actifs uniquement) et `bmsAdminMap` (`email → nom`, incluant les inactifs pour l'historique).
- **Opérations CRUD sécurisées (`LockService`)** :
  - Toutes les écritures (`createTicket`, `updateTicketStatus`, `updateTicket`, `uploadTicketAttachment`, `deleteTicketAttachment`) acquièrent un verrou script (`LOCK_TIMEOUT_MS = 10000`), font un `SpreadsheetApp.flush()` et invalident le cache avant de libérer le verrou.
  - Les emails (`NotificationService`) sont déclenchés **après** libération du verrou pour ne jamais bloquer les autres utilisateurs.
- **Pièces jointes (`uploadTicketAttachment`, `getTicketAttachments`, `deleteTicketAttachment`)** :
  - Décode le Base64, vérifie la taille max (5 Mo), nettoie le nom de fichier (`sanitizeFileName_`), crée le fichier dans le sous-dossier Drive du ticket, applique le partage `DOMAIN_WITH_LINK` (avec repli `addViewer`), enregistre la ligne dans `Ticket_Attachments` et trace l'action dans `Ticket_History`.
  - `getTickets()` calcule `Attachment_Count` en une seule lecture groupée de `Ticket_Attachments` (aucune requête N+1).
- **Analytics (`getDashboardStats`)** :
  - Mis en cache 5 minutes (`CACHE_KEY_STATS = 'TICKETING_STATS_V7'`).
  - Calcule les 6 KPIs (`openTickets`, `l1Open`, `l2Open`, `highCriticalityOpen`, `resolvedLast7Days`, `avgResolutionHours`) et les 3 jeux de données de graphiques (`byStatus`, `byBmsAdmin` trié par charge décroissante, `byRequestType`).

---

### `NotificationService.js` (`NotificationService.gs`) : Notifications email
Module IIFE dédié aux emails automatiques envoyés via `MailApp` sous le nom d'expéditeur **`BMS Support`**.

- **`sendTicketCreatedToRequester(ticket, config)`** : mail de confirmation au Requester après création.
- **`sendStatusUpdatedToRequester(ticket, oldStatus, newStatus, actorEmail, config)`** : mail au Requester à chaque changement de statut (avec transition visuelle et bandeau spécial si `Resolved`).
- **`sendTicketAssignedToBmsAdmin(ticket, actorEmail, config)`** : mail au BMS Administrator lors d'une assignation initiale ou d'une réassignation.
- **Robustesse** :
  - Vérifie la validité de l'email et le quota restant (`MailApp.getRemainingDailyQuota() > 0`).
  - Encapsulé dans un `try/catch` (`sendEmailSafe_`) : un échec d'envoi est journalisé dans Stackdriver sans jamais faire échouer l'opération sur le ticket.
  - Échappe systématiquement toutes les valeurs HTML (`escapeHtml_`) et fournit une version texte brut + une version HTML mise en page avec bouton vers l'application (`ScriptApp.getService().getUrl()`).

---

### `Index.html` : Interface utilisateur
Structure HTML + Tailwind CSS pilotée par Alpine.js (`x-data="ticketingApp()"` sur `<body>`) :

- **Composants globaux** : overlay de chargement, notifications toast (bas droite), bandeau jaune **Requester Preview** (si activé), barre de navigation sticky (brand **BMS Support**, onglets `Kanban` / `Dashboard` / `Directory`, bouton `Requester View`, badge email, bouton `+ New Ticket`).
- **4 vues principales** :
  1. **Requester Portal** (`!isAdminView()`) : tableau de ses propres tickets, badges `Action_Level` et compteur de pièces jointes.
  2. **Kanban Board** (`isAdminView() && activeTab === 'kanban'`) : barre de 8 filtres + colonnes dynamiques selon `config.statuses` + cartes interactives (ID, badge `L1`/`L2`, titre, tags type/criticité/priorité/Cluster/Sub-Cluster, avatar + nom réel de l'admin, trombone pièces jointes, date relative).
  3. **Analytics Dashboard** (`activeTab === 'dashboard'`) : 5 cartes KPI + 3 `<canvas>` Chart.js.
  4. **BMS Administrators Directory** (`activeTab === 'directory'`) : barre de recherche, case *Show inactive*, bouton *Refresh Directory*, tableau avec bouton *Copy* et compteur *Open Tickets* cliquable (redirige vers le Kanban filtré).
- **3 modales** :
  1. **Create New Ticket** : formulaire commun + zone de dépôt de pièces jointes + section BMS Admin (combobox filtrable d'assignation, Action Level, Cluster, Sub-Cluster).
  2. **Edit Ticket (BMS Admin)** : mise en page en 2 colonnes (formulaire d'édition et gestion des pièces jointes à gauche, timeline **Activity History** à droite).
  3. **Detail Ticket (Requester)** : vue lecture seule + pièces jointes (avec ajout possible) + timeline **Activity History**.

---

### `AppScript.html` : Logique frontend Alpine.js
Contient la factory `ticketingApp()` qui gère tout l'état et les interactions côté navigateur :

- **Optimistic UI (Kanban Drag & Drop)** : `initKanbanDragAndDrop()` attache SortableJS aux `.kanban-column`. Lors d'un dépôt, la mutation DOM de SortableJS est annulée immédiatement pour laisser Alpine.js unique source de vérité, le statut change localement à 0 ms (`handleOptimisticStatusChange`), puis l'appel `updateTicketStatus` s'exécute en arrière-plan (avec rollback automatique en cas d'erreur).
- **Protection contre les conditions de course** : `historyRequestSeq`, `attachmentsRequestSeq` et `isActiveModalForTicket()` garantissent qu'une réponse réseau lente d'un ticket A n'écrase jamais la modale d'un ticket B ouvert entre-temps.
- **Upload séquentiel** : à la création, le ticket est d'abord créé puis les fichiers en attente (`createPendingFiles`) sont lus en Base64 (`FileReader`) et envoyés un par un avec affichage de progression (`Uploading 1/3…`) et validation client (non vide, ≤ 5 Mo, ≤ 5 fichiers).
- **Annuaire & recherche insensible aux accents** : `normalizeSearchText()` supprime les diacritiques (`NFD`) afin que taper `simon` trouve `Šimon Hodor`, et `formatShortName()` / `getInitials()` résolvent les vrais noms depuis `config.bmsAdminMap`.
- **Graphiques Chart.js** : `renderCharts()` détruit proprement les instances précédentes avant de redessiner les 3 graphiques.

---

### `Styles.html` : Styles CSS personnalisés
Complète Tailwind CSS pour ce qui nécessite du CSS natif :
- `[x-cloak]` : masque le contenu avant l'initialisation d'Alpine.js (évite le flash d'affichage).
- `.kanban-scroll` : barres de défilement fines pour les colonnes Kanban et les modales.
- `.sortable-ghost`, `.sortable-chosen`, `.sortable-drag` : retour visuel pendant le glisser-déposer.
- `.is-saving` : pulsation douce sur une carte en cours de sauvegarde optimiste.

---

### `appsscript.json` : Manifeste Apps Script
- **`timeZone`** : `Europe/Paris`
- **`runtimeVersion`** : `V8`
- **`exceptionLogging`** : `STACKDRIVER`
- **`oauthScopes`** :
  - `https://www.googleapis.com/auth/spreadsheets` (lecture/écriture Google Sheets)
  - `https://www.googleapis.com/auth/drive` (création/partage/suppression des pièces jointes)
  - `https://www.googleapis.com/auth/userinfo.email` (identification de l'utilisateur connecté)
  - `https://www.googleapis.com/auth/script.send_mail` (envoi des notifications via `MailApp`)
- **`webapp`** : `executeAs: "USER_DEPLOYING"` (le script s'exécute avec le compte déployeur pour éviter de partager le Sheet en écriture à tous les Requesters) et `access` (`DOMAIN` recommandé en production Airbus).

---

## 6. Sécurité, performances & exploitation

- **Isolation des données** : les Requesters ne reçoivent jamais les tickets des autres utilisateurs (filtrage serveur dans `getTickets`, `getTicketHistory`, `getTicketAttachments`, `uploadTicketAttachment`). Le mode *Requester View* est strictement un aperçu réservé aux comptes déjà reconnus comme `isBmsAdmin`.
- **Quotas Google Workspace (Airbus)** :
  - Emails `MailApp` : **1 500 / jour** (compte Gmail perso : 100 / jour).
  - Exécutions simultanées Apps Script : **30**.
  - Limite Google Sheets : **10 millions de cellules** (~100 000 tickets théoriques ; confort optimal Kanban jusqu'à ~2 000 tickets actifs avant archivage annuel des `Resolved`).
- **Maintenance courante (sans toucher au code)** :
  - **Ajouter / désactiver un BMS Administrator** : modifier l'onglet `BMS_Administrators` puis cliquer sur **Refresh Directory** dans l'appli.
  - **Modifier les listes déroulantes** : modifier l'onglet `Config` (effet sous 5 min max, ou immédiat via *Refresh Directory*).
  - **Changer le dossier Drive des pièces jointes** (ex. Shared Drive) : coller le Folder ID dans `Config` → colonne `Attachments_Folder_ID` (ligne 2).
