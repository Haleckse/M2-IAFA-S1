# 2. État de l'art

Cette section synthétise les bases scientifiques et techniques qui éclairent les décisions prises au cours des trois missions.

## 2.1. Outils de ticketing interne et architectures serverless

Dans les grandes organisations industrielles, la gestion des demandes internes repose traditionnellement sur des plateformes d'*IT Service Management* (ITSM) commerciales. Si ces outils offrent une richesse fonctionnelle étendue (gestion de contrats de service, intégrations multiples, workflows complexes), ils présentent deux écueils majeurs lorsqu'il s'agit d'outiller une équipe support transverse à l'échelle d'une division entière. D'une part, leur modèle économique repose fréquemment sur des licences nominatives par utilisateur, ce qui rend économiquement prohibitif l'accès direct pour des milliers de demandeurs occasionnels. D'autre part, leur déploiement et leur personnalisation mobilisent des cycles de projet longs, peu compatibles avec une urgence opérationnelle.

Face à ces contraintes, l'arbitrage classique entre acquisition et développement sur mesure (*Make vs. Buy*) tend de plus en plus vers des architectures **serverless** légères bâties directement sur la suite bureautique déjà déployée dans l'entreprise, telle que Google Workspace. En s'appuyant sur un environnement d'exécution managé comme Google Apps Script couplé à Google Sheets et Google Drive, une organisation bénéficie d'un coût de licence marginal nul, d'une authentification fédérée native sur les comptes professionnels existants et d'un déploiement quasi immédiat sans infrastructure serveur dédiée à administrer.

Toutefois, détourner un tableur cloud pour en faire le socle de persistance d'une application multi-utilisateurs impose d'appliquer des patrons d'ingénierie logicielle rigoureux afin de garantir la fiabilité du système. Quatre exigences ressortent particulièrement dans la pratique :

1. **Contrôle d'accès par rôle côté serveur :** la séparation entre demandeurs et administrateurs doit être appliquée avant l'envoi des données au navigateur, en exécutant le code avec les droits du compte déployeur afin de ne jamais exposer directement le classeur source en écriture.
2. **Gestion de la concurrence :** en l'absence de moteur transactionnel relationnel complet, l'acquisition d'un verrou d'écriture explicite (verrouillage pessimiste) est indispensable pour prévenir les collisions lors de créations ou de mises à jour simultanées.
3. **Performance et expérience utilisateur :** la mise en cache côté serveur des référentiels peu volatils et l'adoption d'une interface réactive, mettant à jour l'affichage localement avant confirmation serveur avec mécanisme de retour arrière (*rollback*) en cas d'erreur, compensent la latence inhérente aux appels distants.
4. **Traçabilité et maîtrise des quotas :** l'enregistrement systématique des changements d'état dans un journal d'audit dédié et l'anticipation des plafonds de la plateforme (quotas d'emails quotidiens, exécutions simultanées, volumétrie maximale du tableur) conditionnent la pérennité de la solution en production.

## 2.2. Assistants conversationnels d'entreprise et architectures RAG souveraines

### 2.2.1. Enjeux des modèles de langage en environnement sensible

L'essor des grands modèles de langage a profondément transformé l'accès à la connaissance en entreprise, en permettant d'interroger des corpus documentaires volumineux en langage naturel. Néanmoins, dans les secteurs de la défense et de l'aérospatiale, l'utilisation de services cloud grand public ou d'API externes est exclue en raison des risques de fuite de propriété intellectuelle, des exigences de confidentialité industrielle et des réglementations de contrôle des exportations.

Cette contrainte explique le développement de plateformes internes hébergées localement, telles que **DAISEI**, s'appuyant sur des modèles open source ou à poids ouverts. Ce déploiement souverain garantit que les requêtes utilisateurs et les documents métier ne quittent jamais l'infrastructure maîtrisée de l'entreprise. En contrepartie, les modèles hébergés en interne disposent souvent de capacités brutes ou de fenêtres contextuelles plus contraintes que les plus grands modèles propriétaires cloud, ce qui rend la qualité de l'architecture d'ancrage documentaire encore plus déterminante.

### 2.2.2. Fondements du paradigme RAG : limites des presets statiques et intérêt d'un pipeline personnalisé

Un LLM entraîné sur un corpus généraliste ne connaît pas les procédures internes d'une organisation et demeure sujet au phénomène d'**hallucination**, c'est-à-dire la génération d'affirmations plausibles sur la forme mais factuellement erronées. Le paradigme de **génération augmentée par récupération (RAG)**, formalisé par Lewis et al. (2020) puis synthétisé dans l'état de l'art de Gao et al. (2024), répond à cette limite en découplant la capacité linguistique du modèle de la base de connaissances métier. Lors d'une requête, un module de recherche extrait les passages les plus pertinents d'un corpus indexé, qui sont ensuite injectés dans le contexte du LLM afin de contraindre la génération à s'appuyer exclusivement sur ces sources.

En entreprise, une première étape consiste souvent à utiliser une fonctionnalité clé-en-main proposée par la plateforme interne, sous la forme d'espaces préconfigurés (*presets*) dans lesquels les documents sont déposés manuellement via une interface web. Si cette approche facilite le prototypage rapide, elle atteint vite ses limites face à une documentation vivante comme celle d'un BMS. Lorsque les procédures évoluent fréquemment et que ni le référentiel documentaire interne ni les *presets* ne proposent d'API de synchronisation, la mise à jour manuelle devient chronophage et source d'erreurs. Ce décalage provoque une dérive documentaire : l'assistant répond sur la base de versions obsolètes ou mélange des documents issus de plusieurs processus cohabitant dans un même espace. De plus, les *presets* de la plateforme DAISEI fonctionnent comme une boîte noire, offrant peu de visibilité sur la méthode de découpage des documents.

À l'inverse, l'exploitation directe de l'API du LLM interne pour construire un **pipeline RAG personnalisé** redonne aux ingénieurs la maîtrise complète de chaque étape clé :

1. **Prétraitement et découpage :** la qualité de la recherche dépend fortement de la segmentation des documents (découpage à taille fixe avec recouvrement, découpage récursif respectant la structure des titres, ou découpage sémantique). L'ajout de métadonnées structurées (identifiant du processus, date de révision, type documentaire) permet de filtrer précisément le périmètre de recherche et d'éviter les confusions inter-processus.
2. **Représentations vectorielles (*embeddings*) et recherche :** les passages textuels sont projetés dans un espace vectoriel dense à l'aide de modèles d'encodeurs sémantiques (*Bi-Encoders*, introduits notamment avec Sentence-BERT par Reimers et Gurevych, 2019, et popularisés en recherche documentaire par *Dense Passage Retrieval*, Karpukhin et al., 2020). La proximité entre une question et un passage est mesurée par similarité cosinus. Dans les architectures avancées, cette recherche dense est combinée à une recherche lexicale (BM25) au sein d'une **recherche hybride**, afin de capturer aussi bien le sens global que les acronymes exacts très présents dans l'aérospatiale.
3. **Ré-ordonnancement et ancrage :** une étape optionnelle de *Cross-Encoder* permet de réévaluer finement les meilleurs candidats retenus avant de les transmettre au LLM, qui est ensuite instruit de citer explicitement ses sources et de déclarer son incapacité à répondre lorsque l'information est absente du contexte.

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

Un système conversationnel déployé en environnement qualité ne peut être jugé sur de simples impressions subjectives. La littérature récente (Es et al., 2024) structure l'évaluation d'un pipeline RAG autour d'une triade de métriques complémentaires, permettant de distinguer une défaillance du moteur de recherche (*retrieval*) d'une défaillance du modèle génératif (*generation*) :

1. **Fidélité (*Faithfulness*) :** mesure dans quelle proportion les affirmations contenues dans la réponse générée sont effectivement déductibles du contexte récupéré, ce qui permet de détecter les hallucinations.
2. **Pertinence de la réponse (*Answer Relevance*) :** évalue l'adéquation directe entre la réponse fournie et la question posée par l'utilisateur.
3. **Précision et rappel du contexte (*Context Precision / Recall*) :** quantifient la capacité du moteur de recherche à remonter les passages véritablement utiles tout en écartant le bruit documentaire.

Des frameworks comme **RAGAS** (Es et al., 2024) ou l'approche **LLM-as-a-Judge** (Zheng et al., 2023) automatisent l'estimation de ces métriques à partir d'un jeu de questions de référence (*golden dataset*). Néanmoins, dans un contexte métier exigeant comme le BMS, l'évaluation automatique comporte des biais (préférence de style, angles morts sur le jargon interne) et doit impérativement être calibrée par une revue humaine conduite avec des experts des processus (*Subject Matter Experts*).

## 2.3. Business Intelligence et NLP pour l'audit interne et la norme EN9100

### 2.3.1. Audit interne aérospatial, norme EN9100 et Business Intelligence par rôle

La norme **EN9100** (version européenne de la norme internationale AS9100) définit les exigences relatives aux systèmes de management de la qualité dans les secteurs de l'aéronautique, de l'espace et de la défense. Construite sur le socle de la norme ISO 9001, elle s'organise de manière hiérarchique autour de sept grands chapitres opérationnels (chapitres 4 à 10 : contexte de l'organisme, leadership, planification, support, réalisation des activités opérationnelles, évaluation des performances et amélioration), déclinés en sous-clauses intégrant des exigences sectorielles critiques telles que la gestion des risques opérationnels, la maîtrise des configurations ou la prévention des pièces contrefaites.

Lors des audits internes, les auditeurs consignent des constats de non-conformité (*findings*) sous forme de fiches combinant des attributs structurés (entité auditée, gravité, statut de clôture, échéance) et des descriptions rédigées en langage naturel. L'exploitation de cet historique par la **Business Intelligence (BI)** s'inscrit dans une logique d'audit fondé sur les risques (*risk-based auditing*). Pour être actionnables, les tableaux de bord doivent suivre une conception orientée rôles : les auditeurs opérationnels ont besoin de vues de suivi fin des audits en cours et des plans d'action ouverts, tandis que les responsables qualité et les managers nécessitent des indicateurs agrégés mettant en évidence les tendances récurrentes, les processus les plus exposés et les chapitres EN9100 les plus fréquemment impactés.

### 2.3.2. Méthodes NLP pour le matching sémantique entre constats et clauses normatives

Associer automatiquement un constat d'audit (*finding*) au chapitre ou à la sous-clause EN9100 pertinente relève d'un problème de **mise en correspondance sémantique (*semantic matching*)** et de **classification multi-classe** (voire multi-label lorsqu'un même constat touche plusieurs exigences). Cette tâche présente des difficultés scientifiques bien documentées en NLP industriel : les constats sont souvent courts, rédigés par des auditeurs aux styles variés, riches en acronymes internes, et le nombre d'exemples historiques par clause est fréquemment déséquilibré (certaines clauses générant beaucoup de constats, d'autres très peu).

Trois grandes familles d'approches coexistent dans la littérature pour traiter ce problème :

| Famille d'approche                                                                        | Principe technique                                                            | Forces principales                                                                                         | Limites en contexte industriel                                                                                   |
| ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Lexicale classique** (TF-IDF, BM25 + classifieur linéaire)                              | Pondération de fréquence de termes et appariement par mots-clés exacts        | Très rapide, déterministe, coût nul en calcul, facilement déployable localement                            | Sensible aux synonymes, aux reformulations et à l'écart lexical entre constat terrain et texte normatif          |
| **Embeddings denses et Reranking** (*Bi-Encoders* + similarité cosinus / *Cross-Encoder*) | Projection du constat et des clauses EN9100 dans un espace sémantique commun  | Capture la proximité sémantique sans entraînement lourd, coût d'inférence faible, fonctionne *on-premise*  | Explicabilité limitée au score de similarité, sensible à la qualité de formulation des descriptions de référence |
| **LLM par Prompting** (*Zero-Shot* / *Few-Shot* via API interne, sortie JSON structurée)  | Raisonnement contextuel du LLM sur la taxonomie EN9100 et le texte du constat | Très performant sans large jeu annoté, capable de produire une **justification explicite** du rattachement | Dépendance forte aux **quotas de requêtes API** (*rate limits*), latence plus élevée, sensibilité au prompt      |

Une approche hybride tend à s'imposer dans les systèmes industriels matures : utiliser des représentations denses pour présélectionner rapidement les chapitres candidats (*Top-k*), puis mobiliser un LLM interne pour affiner la décision et générer une explication lisible lorsque le budget de requêtes le permet.

### 2.3.3. Contraintes industrielles : quotas API, explicabilité et supervision humaine

Le passage d'un prototype NLP à un outil d'aide à l'audit interne soulève enfin trois exigences opérationnelles majeures. Premièrement, l'usage d'une API de modèle de langage interne sur plusieurs centaines ou milliers de constats historiques se heurte fréquemment à des limites de débit et à des plafonds de requêtes par clé API, ce qui impose des stratégies d'optimisation (regroupement par lots ou *batching*, mise en cache des résultats déjà traités, gestion des reprises sur erreur et dimensionnement préalable des quotas avec les équipes d'infrastructure). Deuxièmement, dans un domaine régi par des certifications officielles, une prédiction sans explication est inacceptable : le système doit privilégier une **explicabilité** concrète (extrait pertinent du constat, clause associée et justification courte) et proposer, le cas échéant, les trois meilleures hypothèses (*Top-3*). Troisièmement, la décision finale doit rester sous contrôle humain selon un paradigme **Human-in-the-Loop**, où l'IA accélère l'analyse et la détection de tendances tout en laissant à l'auditeur la responsabilité de valider le rattachement normatif.
