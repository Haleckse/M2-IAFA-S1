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
