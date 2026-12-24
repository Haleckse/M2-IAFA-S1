# Livrable 1 — Rapport d'alternance (Master 2 IAFA — UE Chef d'œuvre)

## Organisation du dossier

Ce dossier adopte une architecture **Markdown modulaire** (un fichier par grande partie) afin de faciliter :
- la rédaction et la relecture section par section ;
- le suivi du budget de pages (objectif : **10 à 15 pages** au total) ;
- l'assemblage ultérieur en un document unique (`rapport-complet.md`) ou l'export en PDF / LaTeX (via Pandoc).

```text
livrable-1/
├── README.md                          # Plan directeur, budget de pages et règles de confidentialité
├── 00-page-de-garde.md                # Page de garde (Alex Tsan — Université de Toulouse), résumé / abstract
├── 01-introduction-contexte.md        # Contexte ADS, BMS (anonymisé) et présentation des 3 missions
├── 02-etat-de-l-art.md                # Axe 1 : État de l'art (Ticketing/Serverless, RAG/API souverain, BI & NLP/EN9100)
├── 03-methodes-et-approches.md        # Axe 2 : Méthodes et approches adoptées sur les 3 missions
├── 04-premieres-experimentations.md   # Axe 3 : Premières expérimentations (Prototype M1, API DAISEI + Apps Script M2, Dashboard V1 & Pipeline M3)
├── 05-gestion-de-projet.md            # Axe 4 : Modalités de gestion de projet, planning officiel 2026–2027 et risques
├── 06-conclusion-perspectives.md      # Bilan intermédiaire et feuille de route jusqu'aux soutenances (fin août 2027)
├── 07-bibliographie-glossaire.md      # Références académiques/techniques et glossaire métier/IA
└── figures/                           # (À créer au besoin) Schémas, diagrammes, visuels anonymisés
```

## Règles de confidentialité appliquées
- **Aucun nom de logiciel interne ou tiers de l'entreprise** n'est mentionné (les référentiels internes d'exigences, de processus, de gestion documentaire et les outils ITSM tiers sont désignés par leur fonction générique).
- **Éléments autorisés :** Airbus Defence and Space (ADS), le cadre BMS, la **stack technique Google** (Google Workspace, Google Sheets, Google Apps Script, Google Drive, MailApp, `clasp`), les bibliothèques frontend open source du prototype, la norme publique **EN9100**, et le nom **DAISEI** (sans détailler les modèles internes spécifiques).

## Budget de pages cible (12 à 14 pages hors annexes)

| Fichier | Section | Pages cibles | Statut |
|---|---|---:|---|
| [00-page-de-garde.md](00-page-de-garde.md) | Page de garde & Résumé | 1 p. | Rédigé |
| [01-introduction-contexte.md](01-introduction-contexte.md) | 1. Introduction et contexte de l'alternance | 1,5 p. | Rédigé |
| [02-etat-de-l-art.md](02-etat-de-l-art.md) | 2. État de l'art | 3,5 p. | Rédigé |
| [03-methodes-et-approches.md](03-methodes-et-approches.md) | 3. Méthodes et approches adoptées | 3,0 p. | Rédigé (style simplifié) |
| [04-premieres-experimentations.md](04-premieres-experimentations.md) | 4. Premières expérimentations | 2,75 p. | Rédigé (style simplifié) |
| [05-gestion-de-projet.md](05-gestion-de-projet.md) | 5. Gestion de projet | 1,5 p. | Rédigé (style simplifié) |
| [06-conclusion-perspectives.md](06-conclusion-perspectives.md) | 6. Conclusion et perspectives | 0,75 p. | Rédigé |
| [07-bibliographie-glossaire.md](07-bibliographie-glossaire.md) | 7. Bibliographie et glossaire | 1,0 p. | Rédigé |
| **Total estimé** | | **~14,0 p.** *(hors page de garde)* | |

## Positionnement scientifique (Master 2 IAFA)

- **Fil conducteur :** Ingénierie logicielle agile et conception de pipelines d'IA souverains au service de la gouvernance, des processus et de l'audit interne chez **Airbus Defence and Space (BMS)**, dans un environnement à fortes contraintes de confidentialité et de conformité normative (**EN9100**).
- **Mise en valeur IA (Missions 2 & 3) :**
  - *Mission 2 (Chatbot BMS — DAISEI)* : passage d'une plateforme à *presets* statiques à un **pipeline RAG personnalisé via l'API de DAISEI** (calcul et gestion directe des embeddings, interface légère Google Apps Script), gestion du *knowledge drift* et protocole d'évaluation quantitative.
  - *Mission 3 (Audit Interne BI & IA)* : mise en correspondance sémantique (*semantic matching*) / classification de constats de non-conformité (*findings*) vers les chapitres **EN9100** via un pipeline automatisé (avec gestion des contraintes de quotas API, explicabilité et *Human-in-the-Loop*), couplée à des tableaux de bord décisionnels par rôle.
- **Mise en valeur Ingénierie Logicielle (Mission 1) :** Recueil de besoins, matrice de décision multicritère (arbitrage face à une solution ITSM commerciale payante et complexe en contexte d'urgence) et réalisation d'une application web *serverless* complète sur Google Workspace.
