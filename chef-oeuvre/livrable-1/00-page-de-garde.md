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

