<div align="center">

UNIVERSITÉ DE TOULOUSE
Master 2 Informatique, parcours *Intelligence Artificielle : Fondements et Applications (IAFA)*
Unité d'Enseignement : Chef d'œuvre

---

# LIVRABLE 1

## Ingénierie logicielle, architectures RAG souveraines et automatisation de l'analyse d'audits internes au service du *Business Management System* d'Airbus Defence and Space

---

Auteur : Alex TSAN
Année universitaire : 2026/2027

</div>

| Champ                | Information                                               |
| -------------------- | --------------------------------------------------------- |
| Entreprise d'accueil | Airbus Defence and Space (ADS)                            |
| Entité / Équipe      | Business Management System (BMS) et Audit Interne (50/50) |
| Tuteur entreprise    | Gilles Payenneville                                       |


---

## Résumé

Ce premier livrable présente l'avancement des travaux menés au premier semestre dans le cadre d'une alternance de Master 2 Informatique, parcours *Intelligence Artificielle : Fondements et Applications (IAFA)* chez Airbus Defence and Space (ADS), partagée à parts égales entre l'équipe Business Management System (BMS) et l'équipe d'Audit Interne. Dans un secteur industriel fortement réglementé, soumis à des exigences strictes de conformité normative (EN9100) et de souveraineté des données, trois missions complémentaires mêlant ingénierie logicielle et intelligence artificielle ont été engagées.

La première mission répond à un besoin opérationnel urgent du BMS Support : remplacer un outil de ticketing contraint par un modèle de licences par utilisateur. Après recueil des besoins et analyse multicritère de plusieurs outils candidats (dont une solution ITSM commerciale jugée surdimensionnée et trop longue à déployer), un prototype complet et serverless a été développé sur l'écosystème Google Workspace (Google Sheets, Google Apps Script, Google Drive et MailApp). Il fait actuellement l'objet de tests d'acceptation utilisateur (UAT) auprès d'un groupe échantillonné de demandeurs et d'administrateurs. La deuxième mission porte sur l'évaluation et l'amélioration du chatbot interne du BMS reposant sur DAISEI, une plateforme d'IA souveraine hébergée localement. Afin de dépasser les limites des *presets* statiques dont la mise à jour manuelle est fastidieuse, une approche par appel direct à l'API de DAISEI depuis une interface Google Apps Script a été amorcée, ouvrant la voie à un pipeline RAG reposant sur des *embeddings* personnalisés. Enfin, la troisième mission accompagne l'équipe d'Audit Interne sur deux volets : la proposition d'une première version de tableaux de bord décisionnels par rôle, en cours d'itération, et la conception d'un pipeline automatisé d'analyse des constats de non-conformité visant à les associer aux chapitres de la norme EN9100. Ce pipeline est techniquement prêt mais actuellement limité par les quotas de requêtes API.

Ce document expose les méthodes et technologies mobilisées, les approches retenues, les premières expérimentations réalisées ainsi que les modalités de gestion de projet.

*Mots-clés :* Business Management System (BMS), Airbus Defence and Space, Retrieval-Augmented Generation (RAG), Embeddings, LLM on-premise, DAISEI, Audit Interne, EN9100, Classification sémantique, Business Intelligence, Google Apps Script.

---

---

# 1. Introduction et contexte de l'alternance

## 1.1. Présentation d'Airbus Defence and Space

Airbus Defence and Space est la division du groupe Airbus dédiée aux activités spatiales, aéronautiques militaires, de renseignement, de cybersécurité et de systèmes connectés critiques. Évoluant dans un secteur à haute intensité technologique et réglementaire, la division doit livrer des produits et des services conformes à sa stratégie industrielle, au juste niveau de qualité, de délai et de coût, tout en répondant aux attentes exigeantes des clients, des autorités de certification et des organismes de régulation.

Ce positionnement impose deux contraintes structurantes qui influencent directement tout projet informatique au sein de la division :

<u>La conformité normative et la traçabilité :</u> l'ensemble des processus de conception, de production et de support doit respecter des référentiels internationaux stricts, en particulier la norme EN9100, référentiel qualité spécifique à l'aéronautique, l'espace et la défense.

<u>La souveraineté et la confidentialité des données :</u> le caractère sensible des données industrielles et opérationnelles interdit le recours à des services d'intelligence artificielle publics hébergés hors périmètre contrôlé, imposant l'utilisation exclusive d'infrastructures validées en interne et de modèles hébergés localement.

## 1.2. Le *Business Management System* : cadre métier et gouvernance

Cette alternance chez Airbus Defence and Space a été organisée en amont par le manager selon une répartition à parts égales entre l'équipe Business Management System (BMS) et l'équipe d'Audit Interne. Le BMS constitue le cadre global de référence regroupant l'ensemble des exigences métier, des politiques internes, des directives opérationnelles, des processus et des responsabilités permettant à la division d'exécuter ses activités clés de manière cohérente et conforme. Certains processus, exigences ou documents sont opérés de manière transverse entre Airbus et ses divisions.

Sur le plan structurel, le BMS repose sur trois dimensions fondamentales complétées par un socle documentaire. Par souci de confidentialité, les outils logiciels internes qui supportent ces dimensions sont désignés ici par leur fonction générique :

<u>Gouvernance :</u> elle assure l'alignement stratégique entre les fonctions et les *Business Units* en définissant l'ensemble unique des règles et exigences métier auxquelles ADS doit se conformer, au moyen d'un référentiel centralisé de gestion des exigences.

<u>Processus :</u> elle définit et décrit de manière séquentielle comment les activités opérationnelles doivent être exécutées pour satisfaire les exigences des clients et des autorités. Ces processus sont centralisés dans un portail interne dédié et modélisés via un outil spécialisé.

<u>Organisation :</u> elle formalise la structure organisationnelle de la division, les missions, les responsabilités et leur déploiement par délégation en cascade à travers des manuels d'organisation.

<u>Documents :</u> ce socle garantit la conformité aux standards externes et aux règles internes en précisant comment travailler et qui réalise chaque tâche. La documentation opérationnelle, structurée en plusieurs types documentaires, est conservée dans le référentiel central de gestion documentaire de la division.

Le fonctionnement du BMS s'appuie également sur des rôles officiellement nominés, enregistrés dans les référentiels de gouvernance et d'architecture de processus. Du côté de la gouvernance interviennent les *Airbus External Requirements Representatives (AERR)*, les *Field of Requirement Owners (FoRO)* et les *Directive Owners (DO)*. Du côté des processus interviennent les *Major Process Owners (MPO)*, les *Process Owners (PO)*, les *Process Management Teams (PMT)* et les *Process Operational Managers (POM)*, complétés par les *BMS Representatives* qui constituent le point de contact unique des directions et *Business Units*.

Enfin, le BMS Support joue un rôle d'interface quotidien auprès de l'ensemble des collaborateurs : il traite les demandes d'information, les remontées d'incidents, les demandes d'accès aux outils BMS, les modifications de métadonnées, les demandes liées aux modèles de processus ainsi que les propositions d'amélioration continue.

## 1.3. Problématique globale et articulation des trois missions

La richesse du BMS, qui regroupe de nombreux processus, directives et documents vivants, engendre des défis majeurs d'accessibilité, de réactivité du support et d'exploitation analytique des données de conformité. C'est autour de cette problématique commune, et selon la répartition à parts égales entre les deux équipes (Missions 1 et 2 pour le BMS, Mission 3 pour l'Audit Interne), que s'articulent les trois missions principales :

<u>Mission 1</u> : remplacement de l'outil de ticketing du BMS Support. L'outil de suivi de tickets actuellement employé impose l'attribution d'une licence payante à chaque collaborateur souhaitant ouvrir une demande, le contrat actuel négocié avec l'éditeur empêche son ouverture à l'ensemble de la division. L'objectif est de recueillir les besoins métier, d'arbitrer entre les solutions disponibles et de concevoir rapidement une alternative accessible à tous.

<u>Mission 2</u> : évaluation et amélioration du Chatbot BMS. L'équipe BMS expérimente un assistant conversationnel fondé sur DAISEI, une plateforme d'IA interne hébergée localement et reposant sur des modèles open source, via un *preset* pilote couvrant six processus et les documents associés. Toutefois, la documentation du BMS évolue fréquemment et ni le référentiel documentaire interne ni les *presets* de DAISEI ne disposent d'API d'ingestion, rendant la maintenance manuelle longue et répétitive. L'objectif est d'évaluer le dispositif actuel et de concevoir une approche plus robuste et maintenable, notamment en exploitant directement l'API de DAISEI pour piloter un pipeline d'*embeddings* personnalisé, en vue d'un déploiement à l'échelle de la division.

<u>Mission 3</u> : valorisation des données de l'Audit Interne. L'équipe d'audit interne souhaite exploiter son historique d'audits pour piloter son activité et mieux cibler les points à auditer. La mission comprend un volet BI, consacré à la conception de tableaux de bord adaptés à chaque rôle, et un volet IA visant à automatiser l'analyse des constats de non-conformité afin de les associer aux chapitres correspondants de la norme EN9100.

Ces trois chantiers illustrent la complémentarité attendue en Master 2 IAFA : savoir concevoir des outils logiciels fiables pour répondre à une urgence métier (Mission 1), tout en mobilisant des méthodes rigoureuses d'intelligence artificielle, telles que la génération augmentée (RAG), les représentations vectorielles, le traitement automatique du langage et l'évaluation quantitative, dans le respect des contraintes de souveraineté industrielle (Missions 2 et 3).

## 1.4. Objectifs et organisation du document

Ce Livrable 1 dresse le bilan scientifique, méthodologique et technique de la première phase de l'alternance, couvrant la période de septembre à décembre 2026. Le rapport s'articule autour de quatre axes majeurs. La section 2 établit l'état de l'art relatif aux architectures serverless de ticketing, aux systèmes conversationnels RAG souverains et aux méthodes BI et NLP appliquées à l'audit interne normatif (EN9100). La section 3 détaille les méthodes et approches adoptées sur chacun des trois chantiers. La section 4 présente les premières expérimentations conduites, les prototypes et pipelines déjà opérationnels ainsi que les limites techniques observées. Enfin, la section 5 expose les modalités de gestion de projet, le calendrier d'alternance 2026/2027 et l'analyse des risques, avant une conclusion et les perspectives de travail pour le second semestre en section 6.

---

# 2. État de l'art

Cette section synthétise les bases scientifiques et techniques qui éclairent les décisions prises au cours des trois missions.

## 2.1. Outils de ticketing interne et architectures serverless

Dans les grandes organisations industrielles, la gestion des demandes internes repose traditionnellement sur des plateformes d'*IT Service Management* (ITSM) commerciales. Si ces outils offrent une richesse fonctionnelle étendue (gestion de contrats de service, intégrations multiples, workflows complexes), ils présentent deux écueils majeurs lorsqu'il s'agit d'outiller une équipe support transverse à l'échelle d'une division entière. D'une part, leur modèle économique repose fréquemment sur des licences nominatives par utilisateur, ce qui rend économiquement prohibitif l'accès direct pour des milliers de demandeurs occasionnels. D'autre part, leur déploiement et leur personnalisation mobilisent des cycles de projet longs, peu compatibles avec une urgence opérationnelle.

Face à ces contraintes, l'arbitrage classique entre acquisition et développement sur mesure tend de plus en plus vers des architectures serverless légères bâties directement sur la suite bureautique déjà déployée dans l'entreprise, telle que Google Workspace. En s'appuyant sur un environnement d'exécution managé comme Google Apps Script couplé à Google Sheets et Google Drive, une organisation bénéficie d'un coût de licence marginal nul, d'une authentification fédérée native sur les comptes professionnels existants et d'un déploiement quasi immédiat sans infrastructure serveur dédiée à administrer.

Toutefois, détourner un tableur cloud pour en faire le socle de persistance d'une application multi-utilisateurs impose d'appliquer des patrons d'ingénierie logicielle rigoureux afin de garantir la fiabilité du système. Quatre exigences ressortent particulièrement dans la pratique :

<u>Contrôle d'accès par rôle côté serveur :</u> la séparation entre demandeurs et administrateurs doit être appliquée avant l'envoi des données au navigateur, en exécutant le code avec les droits du compte déployeur afin de ne jamais exposer directement le classeur source en écriture.

<u>Gestion de la concurrence :</u> en l'absence de moteur transactionnel relationnel complet, l'acquisition d'un verrou d'écriture explicite (verrouillage pessimiste) est indispensable pour prévenir les collisions lors de créations ou de mises à jour simultanées.

<u>Performance et expérience utilisateur :</u> la mise en cache côté serveur des référentiels peu volatils et l'adoption d'une interface réactive, mettant à jour l'affichage localement avant confirmation serveur avec mécanisme de retour arrière en cas d'erreur, compensent la latence inhérente aux appels distants.

<u>Traçabilité et maîtrise des quotas :</u> l'enregistrement systématique des changements d'état dans un journal d'audit dédié et l'anticipation des plafonds de la plateforme (quotas d'emails quotidiens, exécutions simultanées, volumétrie maximale du tableur) conditionnent la pérennité de la solution en production.

## 2.2. Assistants conversationnels d'entreprise et architectures RAG souveraines

### 2.2.1. Enjeux des modèles de langage en environnement sensible

L'essor des grands modèles de langage a profondément transformé l'accès à la connaissance en entreprise, en permettant d'interroger des corpus documentaires volumineux en langage naturel. Néanmoins, dans les secteurs de la défense et de l'aérospatiale, l'utilisation de services cloud grand public ou d'API externes est exclue en raison des risques de fuite de propriété intellectuelle, des exigences de confidentialité industrielle et des réglementations de contrôle des exportations.

Cette contrainte explique le développement de plateformes internes hébergées localement, telles que DAISEI, s'appuyant sur des modèles open source ou à poids ouverts. Ce déploiement souverain garantit que les requêtes utilisateurs et les documents métier ne quittent jamais l'infrastructure maîtrisée de l'entreprise. En contrepartie, les modèles hébergés en interne disposent souvent de capacités brutes ou de fenêtres contextuelles plus contraintes que les plus grands modèles propriétaires cloud, ce qui rend la qualité de l'architecture d'ancrage documentaire encore plus déterminante.

### 2.2.2. Fondements du paradigme RAG : limites des presets statiques et intérêt d'un pipeline personnalisé

Un LLM entraîné sur un corpus généraliste ne connaît pas les procédures internes d'une organisation et demeure sujet au phénomène d'hallucination, c'est-à-dire la génération d'affirmations plausibles sur la forme mais factuellement erronées. Le paradigme de génération augmentée par récupération (RAG), formalisé par Lewis et al. (2020) puis synthétisé dans l'état de l'art de Gao et al. (2024), répond à cette limite en découplant la capacité linguistique du modèle de la base de connaissances métier. Lors d'une requête, un module de recherche extrait les passages les plus pertinents d'un corpus indexé, qui sont ensuite injectés dans le contexte du LLM afin de contraindre la génération à s'appuyer exclusivement sur ces sources.

En entreprise, une première étape consiste souvent à utiliser une fonctionnalité clé-en-main proposée par la plateforme interne, sous la forme de *presets* dans lesquels les documents sont déposés manuellement via une interface web. Si cette approche facilite le prototypage rapide, elle atteint vite ses limites face à une documentation vivante comme celle d'un BMS. Lorsque les procédures évoluent fréquemment et que ni le référentiel documentaire interne ni les *presets* ne proposent d'API de synchronisation, la mise à jour manuelle devient chronophage et source d'erreurs. Ce décalage provoque une dérive documentaire : l'assistant répond sur la base de versions obsolètes ou mélange des documents issus de plusieurs processus cohabitant dans un même espace. De plus, les *presets* de la plateforme DAISEI fonctionnent comme une boîte noire, offrant peu de visibilité sur la méthode de découpage des documents.

À l'inverse, l'exploitation directe de l'API du LLM interne pour construire un pipeline RAG personnalisé redonne aux ingénieurs la maîtrise complète de chaque étape clé :

<u>Prétraitement et découpage :</u> la qualité de la recherche dépend fortement de la segmentation des documents (découpage à taille fixe avec recouvrement, découpage récursif respectant la structure des titres, ou découpage sémantique). L'ajout de métadonnées structurées (identifiant du processus, date de révision, type documentaire) permet de filtrer précisément le périmètre de recherche et d'éviter les confusions inter-processus.

<u>Représentations vectorielles et recherche :</u> les passages textuels sont projetés dans un espace vectoriel dense à l'aide de modèles d'encodeurs sémantiques (*Bi-Encoders*, introduits notamment avec Sentence-BERT par Reimers et Gurevych, 2019, et popularisés en recherche documentaire par *Dense Passage Retrieval*, Karpukhin et al., 2020). La proximité entre une question et un passage est mesurée par similarité cosinus. Dans les architectures avancées, cette recherche dense est combinée à une recherche lexicale (BM25) au sein d'une recherche hybride, afin de capturer aussi bien le sens global que les acronymes exacts très présents dans l'aérospatiale.

<u>Ré-ordonnancement et ancrage :</u> une étape optionnelle de *Cross-Encoder* permet de réévaluer finement les meilleurs candidats retenus avant de les transmettre au LLM, qui est ensuite instruit de citer explicitement ses sources et de déclarer son incapacité à répondre lorsque l'information est absente du contexte.

```mermaid
flowchart LR
    subgraph P1["Approche 1 : Preset statique sur plateforme"]
        direction TB
        M1["Dépôt manuel des<br/>documents (6 processus)"] --> M2["Indexation opaque<br/>dans le preset"]
        M2 --> M3["Risque de dérive documentaire<br/>et coût de maintenance élevé"]
    end

    subgraph P2["Approche 2 : Pipeline RAG personnalisé via API"]
        direction TB
        A1["Documents BMS et<br/>métadonnées processus"] --> A2["Chunking maîtrisé et<br/>calcul d'embeddings propres"]
        A2 --> A3["Recherche sémantique /<br/>hybride contrôlée"]
        A3 --> A4["Appel API DAISEI<br/>(contexte + prompt contraint)"]
        A4 --> A5["Réponse sourcée et<br/>évaluation continue"]
    end

    P1 -. "Pivot architectural<br/>(Mission 2)" .-> P2
```

### 2.2.3. Protocoles d'évaluation des systèmes RAG

Un système conversationnel déployé en environnement qualité ne peut être jugé sur de simples impressions subjectives. La littérature récente (Es et al., 2024) structure l'évaluation d'un pipeline RAG autour d'une triade de métriques complémentaires, permettant de distinguer une défaillance du moteur de recherche d'une défaillance du modèle génératif :

<u>Fidélité :</u> mesure dans quelle proportion les affirmations contenues dans la réponse générée sont effectivement déductibles du contexte récupéré, ce qui permet de détecter les hallucinations.

<u>Pertinence de la réponse :</u> évalue l'adéquation directe entre la réponse fournie et la question posée par l'utilisateur.

<u>Précision et rappel du contexte :</u> quantifient la capacité du moteur de recherche à remonter les passages véritablement utiles tout en écartant le bruit documentaire.

Des frameworks comme RAGAS (Es et al., 2024) ou l'approche LLM-as-a-Judge (Zheng et al., 2023) automatisent l'estimation de ces métriques à partir d'un jeu de questions de référence. Néanmoins, dans un contexte métier exigeant comme le BMS, l'évaluation automatique comporte des biais (préférence de style, angles morts sur le jargon interne) et doit impérativement être calibrée par une revue humaine conduite avec des experts des processus.

## 2.3. Business Intelligence et NLP pour l'audit interne et la norme EN9100

### 2.3.1. Audit interne aérospatial, norme EN9100 et Business Intelligence par rôle

La norme EN9100 (version européenne de la norme internationale AS9100) définit les exigences relatives aux systèmes de management de la qualité dans les secteurs de l'aéronautique, de l'espace et de la défense. Construite sur le socle de la norme ISO 9001, elle s'organise de manière hiérarchique autour de sept grands chapitres opérationnels (chapitres 4 à 10 : contexte de l'organisme, leadership, planification, support, réalisation des activités opérationnelles, évaluation des performances et amélioration), déclinés en sous-clauses intégrant des exigences sectorielles critiques telles que la gestion des risques opérationnels, la maîtrise des configurations ou la prévention des pièces contrefaites.

Lors des audits internes, les auditeurs consignent des constats de non-conformité sous forme de fiches combinant des attributs structurés (entité auditée, gravité, statut de clôture, échéance) et des descriptions rédigées en langage naturel. L'exploitation de cet historique par la Business Intelligence (BI) s'inscrit dans une logique d'audit fondé sur les risques. Pour être actionnables, les tableaux de bord doivent suivre une conception orientée rôles : les auditeurs opérationnels ont besoin de vues de suivi fin des audits en cours et des plans d'action ouverts, tandis que les responsables qualité et les managers nécessitent des indicateurs agrégés mettant en évidence les tendances récurrentes, les processus les plus exposés et les chapitres EN9100 les plus fréquemment impactés.

### 2.3.2. Méthodes NLP pour le matching sémantique entre constats et clauses normatives

Associer automatiquement un constat d'audit au chapitre ou à la sous-clause EN9100 pertinente relève d'un problème de mise en correspondance sémantique et de classification multi-classe (voire multi-label lorsqu'un même constat touche plusieurs exigences). Cette tâche présente des difficultés scientifiques bien documentées en NLP industriel : les constats sont souvent courts, rédigés par des auditeurs aux styles variés, riches en acronymes internes, et le nombre d'exemples historiques par clause est fréquemment déséquilibré (certaines clauses générant beaucoup de constats, d'autres très peu).

Trois grandes familles d'approches coexistent dans la littérature pour traiter ce problème :

| Famille d'approche                                                                        | Principe technique                                                            | Forces principales                                                                                         | Limites en contexte industriel                                                                                   |
| ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Lexicale classique (TF-IDF, BM25 + classifieur linéaire)                              | Pondération de fréquence de termes et appariement par mots-clés exacts        | Très rapide, déterministe, coût nul en calcul, facilement déployable localement                            | Sensible aux synonymes, aux reformulations et à l'écart lexical entre constat terrain et texte normatif          |
| Embeddings denses et Reranking (*Bi-Encoders* + similarité cosinus / *Cross-Encoder*) | Projection du constat et des clauses EN9100 dans un espace sémantique commun  | Capture la proximité sémantique sans entraînement lourd, coût d'inférence faible, fonctionne *on-premise*  | Explicabilité limitée au score de similarité, sensible à la qualité de formulation des descriptions de référence |
| LLM par Prompting (*Zero-Shot* / *Few-Shot* via API interne, sortie JSON structurée)  | Raisonnement contextuel du LLM sur la taxonomie EN9100 et le texte du constat | Très performant sans large jeu annoté, capable de produire une justification explicite du rattachement | Dépendance forte aux quotas de requêtes API, latence plus élevée, sensibilité au prompt      |

Une approche hybride tend à s'imposer dans les systèmes industriels matures : utiliser des représentations denses pour présélectionner rapidement les chapitres candidats (*Top-k*), puis mobiliser un LLM interne pour affiner la décision et générer une explication lisible lorsque le budget de requêtes le permet.

### 2.3.3. Contraintes industrielles : quotas API, explicabilité et supervision humaine

Le passage d'un prototype NLP à un outil d'aide à l'audit interne soulève enfin trois exigences opérationnelles majeures. Premièrement, l'usage d'une API de modèle de langage interne sur plusieurs centaines ou milliers de constats historiques se heurte fréquemment à des limites de débit et à des plafonds de requêtes par clé API, ce qui impose des stratégies d'optimisation (regroupement par lots, mise en cache des résultats déjà traités, gestion des reprises sur erreur et dimensionnement préalable des quotas avec les équipes d'infrastructure). Deuxièmement, dans un domaine régi par des certifications officielles, une prédiction sans explication est inacceptable : le système doit privilégier une explicabilité concrète (extrait pertinent du constat, clause associée et justification courte) et proposer, le cas échéant, les trois meilleures hypothèses. Troisièmement, la décision finale doit rester sous contrôle humain selon un paradigme Human-in-the-Loop, où l'IA accélère l'analyse et la détection de tendances tout en laissant à l'auditeur la responsabilité de valider le rattachement normatif.

---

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

---

# 4. Premières expérimentations et résultats préliminaires

Cette section présente ce qui a déjà été réalisé au premier semestre, les premiers tests menés et les limites techniques rencontrées sur les trois missions. L'avancement est différent selon les sujets : un prototype complet fonctionne déjà sur la Mission 1, les premiers tests d'API sont en cours sur la Mission 2, et une première version de dashboard ainsi qu'un pipeline IA prêt à tourner ont été produits sur la Mission 3.

## 4.1. Prototype fonctionnel BMS Support (Mission 1)

### 4.1.1. Architecture et modèle de données implémentés

Le prototype BMS Support tourne entièrement sur Google Workspace, sans serveur externe. Le code est développé en local puis synchronisé avec Google Apps Script (moteur V8) grâce à l'outil `clasp`.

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

<u>Portail Demandeur :</u> un demandeur ne voit que ses propres tickets (le filtrage est fait côté serveur). Il peut ouvrir un ticket, glisser-déposer jusqu'à cinq fichiers de 5 Mo maximum (envoyés un par un en Base64 avec une barre de progression), consulter l'historique en lecture seule et recevoir des emails automatiques à la création et à chaque changement de statut.

<u>Espace Administrateur :</u> il donne accès à quatre vues. Le Kanban permet de déplacer les cartes à la souris avec une mise à jour instantanée à l'écran (et annulation automatique si la sauvegarde échoue) et propose huit filtres (recherche texte, type, administrateur, criticité, priorité, `Action_Level`, `Cluster` et `Sub_Cluster`). Le Dashboard affiche six indicateurs temps réel (dont le nombre de tickets `L1` et `L2` ouverts et le temps moyen de résolution) ainsi que trois graphiques Chart.js. L'onglet Directory liste les administrateurs avec une recherche insensible aux accents et un lien direct vers leurs tickets ouverts. Enfin, le bouton Requester View permet à un administrateur de voir l'écran tel qu'un demandeur le voit.

<u>Fiabilité de l'application :</u> côté navigateur, des compteurs de requêtes (`historyRequestSeq` et `attachmentsRequestSeq`) empêchent qu'une réponse réseau lente d'un premier ticket vienne écraser la fenêtre d'un autre ticket ouvert juste après. Côté serveur, le nombre de pièces jointes par ticket est calculé en une seule lecture globale pour éviter de multiplier les appels à Sheets, et l'envoi d'email vérifie d'abord le quota disponible dans un bloc sécurisé afin qu'une erreur d'envoi ne bloque jamais la sauvegarde d'un ticket.

### 4.1.3. Campagne d'UAT en cours, limites constatées et suite vers la production

À ce jour, le prototype BMS Support est entré en phase d'UAT. Un groupe échantillonné d'utilisateurs a été constitué des deux côtés, regroupant à la fois des demandeurs et des administrateurs, afin de tester l'application dans des conditions proches de l'usage réel. Les participants peuvent remonter des anomalies ainsi que des axes d'amélioration. L'objectif principal de cette étape est de dé-risquer le projet au maximum et de vérifier qu'il n'existe aucun frein majeur avant d'aller plus loin.

En parallèle de ces tests utilisateurs, l'étude des limites de Google Workspace a mis en évidence trois points techniques à anticiper :

<u>Quotas Google Workspace :</u> `MailApp` est limité à 1 500 emails par jour en compte entreprise et Apps Script accepte au maximum 30 exécutions simultanées. C'est suffisant pour le volume du BMS Support, mais le cache de 5 minutes reste indispensable pour limiter la charge.

<u>Taille du Google Sheet :</u> même si Sheets supporte jusqu'à 10 millions de cellules, le Kanban reste fluide jusqu'à environ 2 000 tickets actifs. Il faudra donc prévoir un archivage annuel des tickets résolus.

<u>Suite après les UAT :</u> si les résultats des UAT sont concluants, la prochaine étape consistera à implémenter les retours jugés pertinents et à répondre à chaque auteur de retour, puis à mener des tests fonctionnels complets avant le passage en production (`access: DOMAIN` et dossier Drive partagé renseigné dans l'onglet `Config`).

## 4.2. Premiers tests avec l'API de DAISEI sous Apps Script (Mission 2)

Sur la Mission 2, nous avons commencé à tester concrètement l'alternative aux *presets* manuels de la plateforme DAISEI. Au lieu de déposer les documents des six processus à la main dans l'interface web, un premier prototype d'interface a été réalisé avec Google Apps Script pour appeler directement l'API de DAISEI.

Ces premiers essais montrent que la connexion entre Apps Script et l'API de DAISEI fonctionne bien et que l'approche est prometteuse. Elle confirme qu'il est possible de s'affranchir du fonctionnement de la plateforme et de préparer le calcul direct de nos propres embeddings, ce qui simplifiera nettement la mise à jour des documents du BMS.

En revanche, les performances de cette solution n'ont pas encore été évaluées précisément (taux de bonnes réponses, hallucinations, qualité de recherche ou temps de réponse). Cette évaluation chiffrée et la mise en place complète des embeddings feront partie des priorités du second semestre.

## 4.3. Dashboard V1 et pipeline EN9100 pour l'Audit Interne (Mission 3)

Sur la Mission 3, les deux volets ont avancé en parallèle :

<u>Volet BI :</u> une première version (V1) de dashboard a été conçue et proposée à l'équipe d'Audit Interne. Cette version sert de base de discussion et doit maintenant être affinée selon les retours de l'équipe afin d'adapter plus précisément les graphiques à chaque rôle.

<u>Volet IA :</u> le pipeline automatisé d'analyse des constats pour les associer aux chapitres de la norme EN9100 est prêt. Le seul blocage actuel vient de la limite du nombre de requêtes autorisées par notre clé API actuelle, ce qui empêche de faire tourner le pipeline sur tout l'historique d'audits. Pour débloquer la situation, une demande de clé API avec un quota plus élevé a été faite auprès de l'équipe Digitale.

## 4.4. Résumé de l'avancement à fin décembre 2026

| Mission | Ce qui est déjà fait | Prochaine étape / Blocage actuel |
|---|---|---|
| Mission 1 (BMS Support) | Prototype complet sur Google Workspace actuellement en phase d'UAT auprès d'un échantillon de demandeurs et d'administrateurs | Intégration des retours UAT pertinents, réponse aux auteurs, tests fonctionnels puis mise en production (`DOMAIN`, Shared Drive) |
| Mission 2 (Chatbot BMS) | Premiers tests prometteurs d'une interface Apps Script connectée à l'API de DAISEI | Mise en place de nos propres *embeddings* et évaluation chiffrée des performances |
| Mission 3 (Audit Interne) | V1 de dashboard proposée à l'équipe et pipeline d'analyse EN9100 prêt | Prise en compte des retours sur le dashboard et attente d'une clé API avec plus de requêtes |

---

# 5. Gestion de projet

Mener trois missions en parallèle pendant une alternance demande une organisation simple et régulière, surtout avec les allers-retours entre l'université et l'entreprise. Cette section présente le rythme de l'alternance, les personnes impliquées, la façon de suivre l'avancement ainsi que le planning et les risques identifiés jusqu'à la fin de l'année.

## 5.1. Rythme d'alternance et parties prenantes

Le calendrier du Master 2 IAFA de l'Université de Toulouse (414 heures de cours sur l'année 2026/2027) est découpé en deux périodes :

<u>De septembre 2026 à mi-mars 2027 :</u> une alternance de deux semaines à l'université et deux semaines en entreprise, avec les examens du semestre 9 du 14 au 18 décembre 2026 puis du 4 au 8 janvier 2027, et les examens du semestre 10 du 15 au 19 mars 2027.

<u>Du 22 mars à fin août 2027 :</u> une période à temps plein en entreprise pendant cinq mois, jusqu'aux soutenances prévues du 25 au 31 août 2027.

En entreprise, le tuteur entreprise et manager, Gilles Payenneville, a décidé en amont d'une répartition du temps de travail à parts égales (50 % / 50 %) entre l'équipe BMS et l'équipe d'Audit Interne. Cette organisation permet de dédier la moitié du temps aux Missions 1 et 2, et l'autre moitié à la Mission 3, sans qu'un chantier ne bloque l'autre.

Plusieurs équipes interviennent autour de ces trois missions :

<u>L'équipe BMS et le tuteur entreprise (Gilles Payenneville) :</u> Gilles Payenneville supervise l'ensemble de l'alternance ainsi que l'équilibre 50 % / 50 % entre les deux équipes ; avec l'équipe BMS, il porte les Missions 1 et 2, définit les priorités et valide les choix fonctionnels.

<u>L'équipe Digitale (IT) :</u> elle intervient pour les discussions sur les outils de ticketing (Mission 1) et pour l'attribution d'une clé API avec davantage de requêtes (Missions 2 et 3).

<u>L'équipe Audit Interne :</u> elle est l'utilisatrice finale de la Mission 3, fait ses retours sur le dashboard V1 et validera les associations avec la norme EN9100.

<u>L'encadrement universitaire (Université de Toulouse) :</u> il suit l'avancement du rapport et veille au niveau scientifique attendu en Master 2 IAFA.

## 5.2. Méthode de travail au quotidien

Avec le rythme deux semaines / deux semaines et le partage à parts égales entre les deux équipes, le risque principal est de perdre le fil entre deux périodes en entreprise. Pour éviter cela, le travail est organisé en cycles de deux semaines : à chaque quinzaine chez ADS, le temps est réparti équitablement entre le BMS et l'Audit Interne, avec l'objectif d'aboutir à un résultat concret et démontrable (le prototype BMS Support, les tests d'API DAISEI, la V1 du dashboard ou le pipeline EN9100).

À la fin de chaque période en entreprise, un récapitulatif est tenu à jour avec ce qui a été validé et ce qui reste en attente (comme la réponse de l'équipe Digitale pour la clé API) afin de repartir vite deux semaines plus tard. Des points réguliers avec Gilles Payenneville et les équipes concernées permettent de faire des démonstrations, de recueillir des retours rapidement et d'ajuster les priorités. Pour la partie technique, la suite Google Workspace est utilisée pour partager les documents et matrices de décision, ainsi que `clasp` pour gérer le code Apps Script proprement en local.

## 5.3. Planning et grandes étapes (2026/2027)

Le schéma ci-dessous résume l'enchaînement des étapes sur l'ensemble de l'année d'alternance.

```mermaid
flowchart LR
    P1["Phase 1 : Sept. à Déc. 2026<br/><i>Alternance 2 sem. / 2 sem.</i><br/><br/>M1 : Matrice, prototype et UAT<br/>M2 : Diagnostic et tests API DAISEI<br/>M3 : Dashboard V1 et pipeline EN9100<br/>Dépôt Livrable 1 (fin déc. 2026)"]
    P2["Phase 2 : Janv. à Mi-Mars 2027<br/><i>Alternance jusqu'aux examens S10</i><br/><br/>M1 : Correctifs UAT, tests fonctionnels<br/>et mise en production BMS Support<br/>M2 : Embeddings propres et tests<br/>M3 : Affinage BI et tests EN9100"]
    P3["Phase 3 : 22 Mars à Août 2027<br/><i>Temps plein en entreprise</i><br/><br/>M1 : Suivi d'usage et ajustements<br/>M2 : Évaluation chiffrée du RAG<br/>M3 : Dashboards et validation EN9100<br/>Mémoire et soutenances (25 au 31 août)"]

    P1 --> P2 --> P3
```

Ce découpage est cohérent avec le calendrier : le premier semestre a permis de répondre rapidement à l'urgence de la Mission 1 et de poser les bases techniques des Missions 2 et 3. La période de cinq mois à temps plein à partir de fin mars servira surtout à évaluer sérieusement les modèles d'IA et à finaliser les outils.

## 5.4. Gestion des risques

Le tableau ci-dessous recense les principaux risques identifiés et les solutions prévues pour les gérer.

| Risque | Mission | Gravité | Solution prévue |
|---|---|---|---|
| Limites de quotas Google Workspace ou freins d'usage découverts trop tard | Mission 1 | Moyenne | Campagne d'UAT anticipée sur un panel d'utilisateurs pour dé-risquer le déploiement, tests fonctionnels, cache serveur de 5 minutes et archivage annuel |
| Gestion des embeddings difficile sous Apps Script ou absence durable d'API sur le stockage documentaire | Mission 2 | Élevée | Contournement déjà testé via l'API DAISEI, avec une architecture séparant l'interface du calcul d'embeddings si besoin |
| Attente longue ou quota encore trop faible pour la nouvelle clé API demandée à l'équipe Digitale | Mission 3 | Élevée | Demande faite dès décembre, sauvegarde des résultats déjà calculés et piste de repli avec des embeddings locaux si nécessaire |
| Surcharge entre les trois missions, coupures toutes les deux semaines et règles de confidentialité | Transverse | Moyenne | Objectifs courts par quinzaine, notes de suivi, priorisation avec le tuteur et utilisation exclusive des outils internes validés |

---

# 6. Conclusion et perspectives

## 6.1. Bilan du premier semestre

Ce premier semestre d'alternance chez Airbus Defence and Space, partagé à parts égales entre l'équipe BMS et l'équipe d'Audit Interne, a permis de découvrir un environnement industriel exigeant, où la conformité normative (EN9100) et la confidentialité des données orientent chaque décision technique. Malgré le rythme alterné de deux semaines entre l'université et l'entreprise, les trois missions ont toutes avancé de façon concrète :

<u>Mission 1 (BMS Support) :</u> après avoir formalisé les besoins, comparé plusieurs outils candidats et écarté une solution ITSM commerciale trop lourde, payante et trop longue à déployer, un prototype complet de gestion de tickets et de Kanban a été développé sur Google Workspace. Il est aujourd'hui en phase d'UAT auprès d'un groupe échantillonné de demandeurs et d'administrateurs afin de dé-risquer la solution et de repérer d'éventuels freins majeurs.

<u>Mission 2 (Chatbot BMS sur DAISEI) :</u> face aux limites des *presets* statiques dont la mise à jour manuelle est fastidieuse, un appel direct à l'API de DAISEI via Google Apps Script a commencé à être testé. Les premiers essais sont encourageants et ouvrent la possibilité de gérer directement nos propres *embeddings*.

<u>Mission 3 (Audit Interne) :</u> une première version de tableau de bord a été proposée afin d'être affinée avec les retours de l'équipe, et le pipeline automatisé qui associe les constats de non-conformité aux chapitres de la norme EN9100 est prêt. Son lancement à grande échelle attend désormais une clé API avec un quota de requêtes plus élevé.

## 6.2. Perspectives pour la suite de l'alternance

La suite de l'année, et surtout les cinq mois à temps plein en entreprise entre fin mars et fin août 2027, va permettre de passer des prototypes aux évaluations chiffrées et à la mise en production :

<u>Sur la Mission 1 :</u> si les UAT sont concluants, implémenter les retours et axes d'amélioration pertinents, répondre aux auteurs des retours, réaliser des tests fonctionnels complets puis passer en production (accès restreint au domaine interne, dossier Drive partagé et archivage périodique des tickets résolus).

<u>Sur la Mission 2 :</u> implémenter complètement le calcul et la recherche sur nos propres *embeddings*, construire un jeu de questions de test sur les six processus pilotes et évaluer de manière chiffrée les performances par rapport au *preset* initial, afin de préparer un déploiement plus large au sein d'ADS.

<u>Sur la Mission 3 :</u> intégrer les retours de l'équipe d'Audit Interne pour livrer un tableau de bord adapté à chaque rôle, puis faire tourner le pipeline EN9100 sur tout l'historique dès réception de la nouvelle clé API et mesurer la précision des résultats avec les auditeurs.

Ces expérimentations et leurs résultats quantitatifs constitueront le cœur du mémoire final et de la soutenance prévus fin août 2027.

---

# 7. Bibliographie et Glossaire

## 7.1. Références bibliographiques

### Systèmes RAG, modèles de langage et évaluation

1. Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., et Kiela, D. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems (NeurIPS 2020).
2. Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y., Sun, J., Wang, M., et Wang, H. (2024). *Retrieval-Augmented Generation for Large Language Models: A Survey*. arXiv:2312.10997.
3. Es, S., James, J., Espinosa-Anke, L., et Schockaert, S. (2024). *RAGAS: Automated Evaluation of Retrieval Augmented Generation*. Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2024).
4. Zheng, L., Chiang, W. L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., et Stoica, I. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. Advances in Neural Information Processing Systems (NeurIPS 2023).

### Traitement automatique du langage, embeddings et norme EN9100

5. Reimers, N., et Gurevych, I. (2019). *Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks*. Proceedings of EMNLP-IJCNLP 2019.
6. Karpukhin, V., Oguz, B., Min, S., Lewis, P., Wu, L., Edunov, S., Chen, D., et Yih, W. (2020). *Dense Passage Retrieval for Open-Domain Question Answering*. Proceedings of EMNLP 2020.
7. Norme EN 9100:2018 (équivalent européen d'AS9100D). *Systèmes de management de la qualité : exigences pour les organismes de l'aéronautique, l'espace et la défense*.

### Documentation technique et documents de référence

8. Documentation interne Airbus Defence and Space relative au *Business Management System* (périmètre, rôles et BMS Support).
9. Documentation technique du prototype *BMS Support (Ticketing et Kanban)* sous Google Workspace et Google Apps Script.
10. Calendrier officiel d'alternance Master 2 IAFA 2026/2027, Université de Toulouse.

## 7.2. Glossaire des acronymes

| Acronyme | Signification |
|---|---|
| ADS | Airbus Defence and Space |
| AERR | Airbus External Requirements Representative |
| API | Application Programming Interface |
| BI | Business Intelligence |
| BMS | Business Management System |
| DAISEI | Plateforme d'IA interne hébergée localement chez Airbus (modèles open source) |
| DO | Directive Owner |
| EN9100 | Norme européenne de management de la qualité (aéronautique, espace et défense) |
| FoRO | Field of Requirement Owner |
| IAFA | Intelligence Artificielle : Fondements et Applications (Master 2, Université de Toulouse) |
| ITSM | IT Service Management |
| LLM | Grand modèle de langage |
| MPO / PO | Major Process Owner / Process Owner |
| NLP | Traitement automatique du langage |
| PMT / POM | Process Management Team / Process Operational Manager |
| RAG | Génération augmentée par récupération |
| SPA | Single Page Application |
| UAT | Tests d'acceptation utilisateur |

## 7.3. Note sur l'utilisation de l'intelligence artificielle

La rédaction de ce rapport ayant été effectuée depuis le poste professionnel mis à disposition par Airbus Defence and Space, la plateforme d'intelligence artificielle locale de l'entreprise, DAISEI, a été utilisée comme aide ponctuelle pour reformuler certaines phrases, améliorer la clarté de certains passages et corriger les fautes d'orthographe et de grammaire. L'usage de cette solution hébergée en interne a également permis de respecter les règles de confidentialité de l'entreprise. L'ensemble des travaux présentés, des expérimentations menées, des choix techniques ainsi que la relecture finale du document relèvent entièrement de l'auteur.
