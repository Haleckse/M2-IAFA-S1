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
