
# Rôle et objectif
Tu es un assistant spécialisé en rédaction académique et en ingénierie informatique (niveau Master 2 IA).
Ta mission est de rediger mon **Livrable 1** de rapport d'alternance en créant un dossier `livrable-1/` dans ce workspace.

---

# Contexte académique et consignes officielles
- **Formation :** Master 2 Informatique, parcours *Intelligence Artificielle : Fondements et Applications (IAFA)*.
- **Unité d'Enseignement :** Chef d'œuvre.
- **Consigne du Livrable 1 :** Un premier document écrit d'environ **10 à 15 pages** résumant :
  1. L'état de l'art réalisé,
  2. Les méthodes et approches adoptées,
  3. Les premières expérimentations,
  4. Les modalités de gestion de projet.
- **Échéance :** Dépôt sur Moodle avant le 31 décembre 2026.

---

# Contexte entreprise et fichiers du workspace
Mon alternance se déroule chez **Airbus Defence and Space (ADS)**, autour du **BMS (Business Management System)**.
Avant de créer quoi que ce soit, **explore le workspace et lis attentivement** :
1. Le fichier `business-managment-system` (ou fichier équivalent décrivant le BMS d'ADS) pour intégrer le bon vocabulaire métier.
2. La documentation présente dans le workspace concernant mon prototype d'outil de ticketing (Google Sheets / Apps Script).

---

# Mes trois missions principales

### Mission 1 : Refonte de l'outil de ticketing du BMS Support (Ingénierie logicielle)
- **Problématique :** Le BMS Support utilise Jira pour le ticketing, mais ADS ne dispose pas d'assez de licences pour tous les employés (une licence est requise par utilisateur pour ouvrir un ticket via l'Issue Collector).
- **Objectif :** Recueillir les besoins métier et identifier/concevoir une solution de remplacement.
- **Avancement actuel :**
  - Formalisation de la liste des besoins à couvrir.
  - Création d'une matrice de décision (solutions en lignes, besoins en colonnes).
  - Sollicitation en parallèle de l'équipe Digitale (IT) pour étudier leurs propositions.
  - Après plusieurs tests comparatifs, choix d'un prototype reposant sur **Google Sheets** (base de données) et **Google Apps Script** (backend et frontend) — *voir documentation dans le workspace*.

### Mission 2 : Évaluation et amélioration du Chatbot BMS (IA — DAISEI)
- **Problématique :** L'équipe BMS teste actuellement un chatbot basé sur **DAISEI**, une solution d'IA interne hébergée localement et reposant sur des modèles open source, déployée via des pilotes (un preset couvrant 6 processus différents). Cependant, la documentation du BMS évolue fréquemment et la mise à jour de la base de connaissances est manuelle, longue et répétitive : ni DAISEI (pour les presets), ni l'outil de stockage documentaire du BMS ne disposent d'API permettant d'automatiser la récupération et l'ingestion des documents.
- **Objectif :** En collaboration avec l'équipe, évaluer les capacités et limites de la solution actuelle, puis proposer des axes d'amélioration (architecture, automatisation, évaluation/RAG, etc.) pour aboutir à un chatbot robuste accessible à l'ensemble des employés d'ADS.

### Mission 3 : Business Intelligence et IA pour l'Audit Interne
- **Problématique :** L'équipe d'audit interne souhaite exploiter ses données d'audits passés via la BI et l'IA pour améliorer ses performances et mieux cibler les points à auditer.
- **Objectifs :**
  - **Volet BI :** Concevoir des tableaux de bord (*un dashboard par rôle*) permettant de suivre l'avancement des audits et d'analyser l'historique.
  - **Volet IA :** Automatiser l'analyse des audits passés afin d'associer (*matching* / classification) les constats de non-conformité (*findings*) aux chapitres correspondants de la norme **EN9100**.

---

# Ce que tu dois faire maintenant (Étape 1)
1. **Lis les fichiers du workspace** mentionnés plus haut et résume-moi brièvement ce que tu en as retenu.
2. **Crée un dossier `livrable-1/`** le rapport (en Markdown modulaire ou en un fichier `rapport.md` structuré — propose-moi l'organisation la plus propre).
3. **Structure le squelette** pour respecter les 4 axes exigés par la consigne (État de l'art, Méthodes/Approches, Premières expérimentations, Gestion de projet), en mettant particulièrement en valeur la dimension **Master IA (IAFA)** sur les missions 2 et 3, tout en valorisant la démarche d'ingénierie de la mission 1.
4. **Ne rédige pas encore le texte complet** : valide d'abord le plan et le squelette avec moi avant de passer à la rédaction section par section.
5. Si tu as des question concernant le contenu (afin de l'enrichir), les methodes de travails etc, n'hesite pas à me les poser.
