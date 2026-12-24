# 1. Introduction et contexte de l'alternance

## 1.1. Présentation d'Airbus Defence and Space

Airbus Defence and Space est la division du groupe Airbus dédiée aux activités spatiales, aéronautiques militaires, de renseignement, de cybersécurité et de systèmes connectés critiques. Évoluant dans un secteur à haute intensité technologique et réglementaire, la division doit livrer des produits et des services conformes à sa stratégie industrielle, au juste niveau de qualité, de délai et de coût (*Quality, Time, Cost*), tout en répondant aux attentes exigeantes des clients, des autorités de certification et des organismes de régulation.

Ce positionnement impose deux contraintes structurantes qui influencent directement tout projet informatique au sein de la division :

1. **La conformité normative et la traçabilité :** l'ensemble des processus de conception, de production et de support doit respecter des référentiels internationaux stricts, en particulier la norme **EN9100**, référentiel qualité spécifique à l'aéronautique, l'espace et la défense.
2. **La souveraineté et la confidentialité des données :** le caractère sensible des données industrielles et opérationnelles interdit le recours à des services d'intelligence artificielle publics hébergés hors périmètre contrôlé, imposant l'utilisation exclusive d'infrastructures validées en interne et de modèles hébergés localement (*on-premise*).

## 1.2. Le *Business Management System* : cadre métier et gouvernance

Mon alternance s'inscrit au sein de l'équipe **Business Management System (BMS)** d'Airbus Defence and Space. Le BMS constitue le cadre global de référence regroupant l'ensemble des exigences métier, des politiques internes, des directives opérationnelles, des processus et des responsabilités permettant à la division d'exécuter ses activités clés de manière cohérente et conforme. Certains processus, exigences ou documents sont opérés de manière transverse entre Airbus et ses divisions.

Sur le plan structurel, le BMS repose sur trois dimensions fondamentales complétées par un socle documentaire. Par souci de confidentialité, les outils logiciels internes qui supportent ces dimensions sont désignés ici par leur fonction générique :

1. **Gouvernance (*Governance*) :** elle assure l'alignement stratégique entre les fonctions et les *Business Units* en définissant l'ensemble unique des règles et exigences métier (*Airbus Business Requirements*) auxquelles ADS doit se conformer, au moyen d'un référentiel centralisé de gestion des exigences.
2. **Processus (*Process*) :** elle définit et décrit de manière séquentielle comment les activités opérationnelles doivent être exécutées pour satisfaire les exigences des clients et des autorités. Ces processus sont centralisés dans un portail interne dédié et modélisés via un outil spécialisé.
3. **Organisation (*Organisation*) :** elle formalise la structure organisationnelle de la division, les missions, les responsabilités et leur déploiement par délégation en cascade à travers des manuels d'organisation.
4. **Documents (*Documents*) :** ce socle garantit la conformité aux standards externes et aux règles internes en précisant comment travailler et qui réalise chaque tâche. La documentation opérationnelle, structurée en plusieurs types documentaires, est conservée dans le référentiel central de gestion documentaire de la division.

Le fonctionnement du BMS s'appuie également sur des rôles officiellement nominés, enregistrés dans les référentiels de gouvernance et d'architecture de processus. Du côté de la gouvernance interviennent les *Airbus External Requirements Representatives (AERR)*, les *Field of Requirement Owners (FoRO)* et les *Directive Owners (DO)*. Du côté des processus interviennent les *Major Process Owners (MPO)*, les *Process Owners (PO)*, les *Process Management Teams (PMT)* et les *Process Operational Managers (POM)*, complétés par les *BMS Representatives* qui constituent le point de contact unique des directions et *Business Units*.

Enfin, le **BMS Support** joue un rôle d'interface quotidien auprès de l'ensemble des collaborateurs : il traite les demandes d'information, les remontées d'incidents, les demandes d'accès aux outils BMS, les modifications de métadonnées, les demandes liées aux modèles de processus ainsi que les propositions d'amélioration continue.

```mermaid
flowchart TB
    subgraph BMS["Airbus Defence and Space : Business Management System (BMS)"]
        direction LR
        GOV["Gouvernance<br/>Exigences métier<br/>(AERR, FoRO, DO)"]
        PROC["Processus<br/>Activités et modèles<br/>(MPO, PO, PMT, POM)"]
        ORG["Organisation<br/>Manuels, rôles et<br/>délégations"]
        DOC["Socle documentaire<br/>Procédures et directives<br/>(Référentiel interne)"]
    end

    SUP["BMS Support<br/>(Mission 1 : Ticketing Google Workspace)"]
    BOT["Chatbot BMS sur DAISEI<br/>(Mission 2 : API et Pipeline RAG)"]
    AUD["Audit Interne EN9100<br/>(Mission 3 : BI et Matching IA)"]

    BMS <--> SUP
    DOC --> BOT
    PROC --> BOT
    BMS --> AUD
```

## 1.3. Problématique globale et articulation des trois missions

La richesse du BMS, qui regroupe de nombreux processus, directives et documents vivants, engendre des défis majeurs d'accessibilité, de réactivité du support et d'exploitation analytique des données de conformité. C'est autour de cette problématique commune que s'articulent les trois missions principales confiées au cours de mon alternance :

1. **Mission 1 : remplacement de l'outil de ticketing du BMS Support.** L'outil de suivi de tickets actuellement employé impose l'attribution d'une licence payante à chaque collaborateur souhaitant ouvrir une demande, le contrat actuel négocié avec l'éditeur empêche son ouverture à l'ensemble de la division. L'objectif est de recueillir les besoins métier, d'arbitrer entre les solutions disponibles et de concevoir rapidement une alternative accessible à tous.
2. **Mission 2 : évaluation et amélioration du Chatbot BMS.** L'équipe BMS expérimente un assistant conversationnel fondé sur **DAISEI**, une plateforme d'IA interne hébergée localement et reposant sur des modèles open source, via un *preset* pilote couvrant six processus. Toutefois, la documentation du BMS évolue fréquemment et ni le référentiel documentaire interne ni les *presets* de DAISEI ne disposent d'API d'ingestion, rendant la maintenance manuelle longue et répétitive. L'objectif est d'évaluer le dispositif actuel et de concevoir une approche plus robuste et maintenable, notamment en exploitant directement l'API de DAISEI pour piloter un pipeline d'*embeddings* personnalisé, en vue d'un déploiement à l'échelle de la division.
3. **Mission 3 : valorisation des données de l'Audit Interne.** L'équipe d'audit interne souhaite exploiter son historique d'audits pour piloter son activité et mieux cibler les points à auditer. La mission comprend un volet BI, consacré à la conception de tableaux de bord adaptés à chaque rôle, et un volet IA visant à automatiser l'analyse des constats de non-conformité (*findings*) afin de les associer aux chapitres correspondants de la norme EN9100.

Ces trois chantiers illustrent la complémentarité attendue en Master 2 IAFA : savoir concevoir des outils logiciels fiables pour répondre à une urgence métier (Mission 1), tout en mobilisant des méthodes rigoureuses d'intelligence artificielle, telles que la génération augmentée (RAG), les représentations vectorielles, le traitement automatique du langage et l'évaluation quantitative, dans le respect des contraintes de souveraineté industrielle (Missions 2 et 3).

## 1.4. Objectifs et organisation du document

Ce Livrable 1 dresse le bilan scientifique, méthodologique et technique de la première phase de l'alternance, couvrant la période de septembre à décembre 2026. Le rapport s'articule autour de quatre axes majeurs. La section 2 établit l'état de l'art relatif aux architectures serverless de ticketing, aux systèmes conversationnels RAG souverains et aux méthodes BI et NLP appliquées à l'audit interne normatif (EN9100). La section 3 détaille les méthodes et approches adoptées sur chacun des trois chantiers. La section 4 présente les premières expérimentations conduites, les prototypes et pipelines déjà opérationnels ainsi que les limites techniques observées. Enfin, la section 5 expose les modalités de gestion de projet, le calendrier d'alternance 2026/2027 et l'analyse des risques, avant une conclusion et les perspectives de travail pour le second semestre en section 6.
