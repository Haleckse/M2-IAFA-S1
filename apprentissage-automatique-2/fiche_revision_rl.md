# Fiche de Révision — Apprentissage par Renforcement (RL — 1re partie)

**Matière** : Apprentissage Automatique 2 (`KINX9AB1`) — M2 IAFA / IMA  
**Programme couvert** : Première partie de l'apprentissage par renforcement (MDP, Bellman, Policy Iteration, Value Iteration, Q-learning déterministe et stochastique, rétropropagation, SARSA, exploration/exploitation, modélisation de problèmes).  
**Sources** : Cours 4 (`M2_ML2_RL.pdf`, slides 1–48 + exos), TD 2 (`M2_ML2_KINX9AB1-5.pdf`), TP 3 (`tp3-reinfocement-learning.ipynb`), Annales 2022–2023, 2023–2024 et 2024–2025.

> 💡 **L'idée générale du Reinforcement Learning (en 2 phrases)**  
> Imagine un robot (ou un chiot) lâché dans un monde inconnu sans mode d'emploi. Il essaie des actions au hasard : quand il fait quelque chose de bien, il gagne un **bonbon** (*récompense positive*) ; quand il fait une bêtise ou perd du temps, il a une **punition** (*récompense négative*). Son but : apprendre tout seul, par **essais et erreurs**, quelle action choisir dans chaque situation pour accumuler le plus de bonbons possible **sur le long terme**.

---

## 1. Cadre général et Processus de Décision Markovien (MDP)

### 1.1 Différence avec les autres apprentissages
- **$\neq$ Classification (supervisé)** : on ne te donne pas la « bonne réponse » à chaque étape ; on veut apprendre une **séquence d'actions** qui maximise un gain futur.
- **$\neq$ Planification classique** : en RL, l'environnement est souvent **(partiellement) inconnu** ou changeant ; il faut l'explorer en interagissant avec lui.
- **$\neq$ HMM** : dans un HMM il n'y a **ni actions ni récompenses** et les états sont cachés ; dans un MDP il y a des **actions**, des **récompenses**, et les états sont **observables**.

### 1.2 Définition d'un MDP (*Markov Decision Process*)

> 💡 **L'analogie du jeu de plateau**  
> Un MDP, c'est un jeu de plateau complet défini par 4 éléments :
> - **$S$ (les cases du plateau)** : toutes les situations possibles dans lesquelles l'agent peut se trouver.
> - **$A$ et $A(s)$ (les coups autorisés)** : les actions faisables depuis la case $s$ (ex. Haut/Bas/Gauche/Droite, sauf à travers les murs).
> - **$\delta(s, a)$ (la règle de déplacement)** : sur quelle case $s'$ on atterrit quand on fait l'action $a$ depuis $s$.
> - **$r(s, a)$ (les pièces d'or / pièges)** : la récompense immédiate reçue en effectuant $a$ depuis $s$.

Formellement, dans le **cas déterministe**, un MDP est donné par $(S, A, \delta, r)$ :
- $S$ : ensemble d'états ;
- $A(s) \subseteq A$ : ensemble des actions réalisables dans l'état $s$ ;
- $\delta(s, a) \in S$ : état résultant $s'$ ;
- $r(s, a) \in \mathbb{R}$ : récompense immédiate.

**Hypothèse markovienne** : l'état suivant $s'$, les actions possibles $A(s)$ et la récompense $r(s, a)$ **ne dépendent que de l'état courant $s$ et de l'action $a$**, jamais de l'historique des états traversés avant.  
*(Si une info passée compte pour le futur — par exemple « est-ce que le robot est blessé ? » ou « est-ce que le passager est déjà dans le taxi ? » — il faut **l'inclure dans la définition de l'état** !)*

> **Cas non déterministe (stochastique)** : faire l'action $a$ dans l'état $s$ peut mener vers différents états $s'$ avec une probabilité $p(s' \mid s, a) = \delta(s, a, s') \in [0, 1]$ (ex. glace glissante dans Frozen Lake, ou adversaire dans un jeu).

---

## 2. Politique, Récompense à long terme et Facteur $\gamma$

### 2.1 Politique $\pi$

> 💡 **L'analogie des panneaux fléchés**  
> Une **politique $\pi$**, c'est simplement un panneau fléché posé sur **chaque case** du plateau qui dit : *« Si tu es sur cette case $s$, fais cette action $\pi(s)$ ! »*

- **Politique déterministe** : une fonction $\pi : S \to A$ telle que $\pi(s) \in A(s)$.
- *(Nombre de politiques possibles = $\prod_{s \in S} |A(s)|$, souvent gigantesque : impossible de toutes les tester une par une.)*
- **Politique stochastique** : distribution de probabilité $\pi(a \mid s) = P(A = a \mid S = s)$.

### 2.2 Récompense à long terme (horizon infini actualisé) et valeur d'un état

> 💡 **Pourquoi multiplier le futur par $\gamma$ ? (L'analogie du bonbon)**  
> Préfères-tu recevoir **10 € aujourd'hui** ou **10 € dans 10 ans** ? Aujourd'hui, bien sûr ! Le facteur de décroissance (*discount factor*) $\gamma \in ]0, 1[$ applique un « rabais » sur les récompenses futures : un bonbon demain vaut $\gamma$, après-demain $\gamma^2$, etc.  
> **Deux raisons clés** à savoir citer à l'exam :
> 1. **Préférer les gains rapides** (favorise les chemins courts vers le trésor) ;
> 2. **Garantir la convergence mathématique** de la somme infinie lorsque les récompenses sont bornées.

Pour une trajectoire $(s_0, a_0, s_1, a_1, \dots)$ suivie par la politique $\pi$ ($a_i = \pi(s_i)$, $s_{i+1} = \delta(s_i, a_i)$), la **valeur** (ou récompense à long terme) de l'état $s_0$ sous $\pi$, notée $R(\pi, s_0)$ ou $V^\pi(s_0)$, est :
$$R(\pi, s_0) = \sum_{i=0}^{+\infty} \gamma^i\, r(s_i, a_i) = r_0 + \gamma r_1 + \gamma^2 r_2 + \dots$$
*(Dans le cas non déterministe, on prend l'espérance : $R(\pi, s_0) = \mathbb{E}\left[\sum_{i=0}^{+\infty} \gamma^i r(s_i, a_i)\right]$.)*

> **Formule utile (série géométrique — TD 2 Ex 2)** : pour $0 \le \gamma < 1$,
> $$\sum_{i=0}^{+\infty} \gamma^i = \frac{1}{1 - \gamma}$$
> **Conséquence classique** : si on ajoute une constante $K$ à **toutes** les récompenses immédiates d'un MDP à horizon infini, toutes les valeurs à long terme $R(\pi, s)$ augmentent exactement de $\displaystyle\frac{K}{1 - \gamma}$ (cela ne change donc pas quelle politique est optimale !).

### 2.3 Comparaison de politiques et politique optimale $\pi^*$
- $\pi \succeq \pi'$ si $R(\pi, s) \ge R(\pi', s)$ pour **tout** état $s \in S$.
- $\pi^*$ est **optimale** s'il n'existe aucune politique $\pi'$ strictement meilleure ($\pi' \succ \pi^*$).

---

## 3. Équations de Bellman et Fonction $Q$ (quand on connaît le MDP)

### 3.1 Équation de Bellman pour une politique $\pi$

> 💡 **L'astuce magique de Bellman**  
> Au lieu d'additionner une suite infinie de récompenses, on coupe en deux :  
> **Score total depuis $s$ = récompense immédiate de ce pas + $\gamma \times$ (score total depuis la case suivante $s'$)** !

Pour toute politique $\pi$ et tout état $s \in S$ (avec $s' = \delta(s, \pi(s))$) :
$$\boxed{R(\pi, s) = r(s, \pi(s)) + \gamma\, R(\pi, s')}$$

Cela donne un **système linéaire de $|S|$ équations à $|S|$ inconnues** (super facile à résoudre sur un cycle ou un petit graphe, cf. TD 2 Ex 2 et Annale 2022–2023 Q5 !), ou un algorithme itératif d'évaluation.

### 3.2 La fonction $Q$ (valeur d'une paire état–action)

> 💡 **Différence entre $R(s)$ et $Q(s, a)$**  
> - **$R(\pi, s)$** = combien vaut la **case $s$** si on suit les panneaux $\pi$.
> - **$Q(\pi, s, a)$** = combien vaut le fait de **tester la flèche $a$** depuis $s$ (puis de suivre $\pi$ ensuite).

$$Q(\pi, s, a) = r(s, a) + \gamma\, R(\pi, \delta(s, a)) = r(s, a) + \gamma\, Q\big(\pi, s', \pi(s')\big)$$
et on a toujours $R(\pi, s) = Q(\pi, s, \pi(s))$.

**Équation d'optimalité de Bellman** : pour une politique optimale $\pi^*$, pour tous $s \in S$ et $a \in A(s)$ (avec $s' = \delta(s, a)$) :
$$\boxed{Q^*(s, a) = r(s, a) + \gamma \max_{a' \in A(s')} Q^*(s', a')}$$
*(Dans le cas non déterministe : $Q^*(s, a) = \mathbb{E}[r(s, a)] + \gamma \sum_{s'} p(s' \mid s, a) \max_{a'} Q^*(s', a')$.)*

**Politique optimale déduite d'une table $Q$** (Question 1 classique des annales !) :  
Dans chaque état $s$, on choisit simplement l'action qui a la **plus grande valeur dans la colonne $s$** de la table $Q$ :
$$\pi^*(s) = \arg\max_{a \in A(s)} Q(s, a)$$

---

### 3.3 Les 2 algorithmes de Programmation Dynamique (MDP connu)

#### A. Amélioration itérative de politique (*Policy Iteration*)
> 💡 **L'image** : 1) Tu poses des panneaux $\pi$ au hasard ; 2) Tu calcules le score exact $R(\pi, s)$ de chaque case avec ces panneaux ; 3) Pour chaque case, tu regardes si une autre flèche $a$ donnerait un meilleur $Q(\pi, s, a)$ et tu tournes le panneau vers la meilleure flèche ; 4) Tu recommences jusqu'à ce qu'aucun panneau ne bouge !

1. Initialiser une politique $\pi^{(0)}$.
2. Répéter jusqu'à stabilisation :
   - **Évaluation** : calculer $R(\pi, s)$ (par Bellman), puis $Q(\pi, s, a) = r(s, a) + \gamma R(\pi, \delta(s, a))$ pour tout $s, a$.
   - **Amélioration** : pour tout $s \in S$, poser $\pi'(s) \leftarrow \arg\max_{a \in A(s)} Q(\pi, s, a)$.
   - Remplacer $\pi \leftarrow \pi'$.
*(Propriété : chaque amélioration locale garantit $\pi' \succeq \pi$, et avec un nombre fini d'états/actions cela converge en un nombre fini d'étapes vers $\pi^*$.)*

#### B. Amélioration itérative de valeurs (*Value Iteration* — TD 2 Ex 1)
> 💡 **L'image** : Policy Iteration oblige à tout recalculer à chaque fois qu'on change un panneau. Value Iteration est plus direct : tu ne maintiens même pas de politique en cours de route ! Tu pars de $R = 0$ partout, tu mets à jour toutes les cases avec le meilleur $Q$ en boucle, et **à la toute fin**, tu lis les flèches gagnantes !

1. Initialiser $R(s) \leftarrow 0$ pour tout $s \in S$.
2. Répéter (itération par itération) jusqu'à convergence :
   - Pour tout $s \in S$ et tout $a \in A(s)$ : $Q(s, a) \leftarrow r(s, a) + \gamma\, R(\delta(s, a))$
   - Pour tout $s \in S$ : $R(s) \leftarrow \max_{a \in A(s)} Q(s, a)$
3. À la fin, extraire la politique optimale : $\pi^*(s) = \arg\max_{a \in A(s)} Q(s, a)$.

> [!WARNING]
> En **Value Iteration synchrone** (comme dans le TD 2 Ex 1), à l'itération $k$, toutes les valeurs $Q^{(k)}(s, a)$ sont calculées en utilisant les valeurs **$R^{(k-1)}$ de l'itération précédente** (on ne mélange pas les nouvelles valeurs $R^{(k)}$ pendant le calcul de la même itération).

---

## 4. Q-learning : apprendre quand le MDP est INCONNU (CŒUR DES ANNALES !)

Maintenant, on ne connaît plus ni les transitions $\delta$ ni les récompenses $r$ à l'avance : **l'agent explore le labyrinthe dans le noir** en générant des **épisodes** $(s_0, a_0, r_0, s_1, a_1, r_1, \dots)$ et en mettant à jour une table $Q(s, a)$ (souvent initialisée à $0$).

### 4.1 Q-learning dans le cas déterministe (règle de mise à jour simple)

À chaque transition observée $(s, a) \xrightarrow{r} s'$ :
$$\boxed{Q(s, a) \leftarrow r + \gamma \max_{a' \in A(s')} Q(s', a')}$$
- **Cas particulier d'un état terminal $s'$** *(trésor ou trou dans Frozen Lake)* : il n'y a plus d'action après $s'$, donc $\max_{a'} Q(s', a') = 0$, soit simplement :
  $$Q(s, a) \leftarrow r$$

> 💡 **Méthode pratique « à la main » à l'examen**  
> Pour chaque pas $(s, a) \xrightarrow{r} s'$ de la séquence donnée :
> 1. Regarde la colonne de l'état d'arrivée **$s'$** dans ta table $Q$ **actuelle** (déjà mise à jour par les pas précédents !).
> 2. Prends le **maximum** des actions faisables dans $s'$ (ou $0$ si $s'$ est un état terminal).
> 3. Multiplie par $\gamma$ et ajoute la récompense $r$.
> 4. Écris le résultat dans la case **$Q(s, a)$** de ta table !

### 4.2 Amélioration majeure : la Rétropropagation (*Backpropagation* sur un épisode)

> 💡 **L'analogie du téléphone arabe (TRÈS fréquent en annales 2024 et 2025 !)**  
> Imagine un chemin de 6 cases jusqu'au trésor (où seule l'arrivée au trésor vaut $+1$, et les autres pas valent $0$).
> - **Sans rétropropagation** (mise à jour dans l'ordre du début vers la fin) : au 1er essai, quand tu es en case 1, la table vaut $0$ partout $\to$ rien ne change ! Seule la **toute dernière** transition (case 15 $\to$ 16) passe à $1$. Il faudra répéter **6 fois le même essai** pour que l'information du trésor recule d'une case par essai jusqu'à la case 1 !
> - **Avec rétropropagation** : on mémorise toutes les transitions de l'épisode, et **à la fin de l'épisode on met à jour en commençant par la dernière transition et en remontant jusqu'à la première**. Résultat : dès le **1er essai**, la récompense du trésor se propage sur **tout le chemin d'un seul coup** ($1$, puis $\gamma$, puis $\gamma^2$, $\dots$, $\gamma^5$) !

### 4.3 Q-learning dans le cas non déterministe (taux d'apprentissage $\alpha$)

> 💡 **Pourquoi il faut un taux d'apprentissage $\alpha$ quand le sol glisse ?**  
> Si faire l'action $a$ depuis $S$ donne parfois $+1$ et parfois $-1$, la règle simple $Q \leftarrow r + \gamma \max Q$ ferait **osciller** $Q$ entre $+1$ et $-1$ à l'infini sans jamais se stabiliser !  
> Avec $\alpha \in ]0, 1]$, on fait une **moyenne douce** entre l'ancienne connaissance et la nouvelle observation (comme corriger légèrement son estimation à chaque nouvel essai).

Règle de mise à jour stochastique (deux écritures **strictement équivalentes**) :
$$\boxed{Q(s, a) \leftarrow (1 - \alpha)\, Q(s, a) + \alpha\left(r + \gamma \max_{a' \in A(s')} Q(s', a')\right)}$$
$$\iff Q(s, a) \leftarrow Q(s, a) + \alpha\Big(\underbrace{r + \gamma \max_{a' \in A(s')} Q(s', a')}_{\text{cible visée}} - \underbrace{Q(s, a)}_{\text{valeur courante}}\Big)$$
*(Si $\alpha = 1$, on retrouve exactement la règle simple du cas déterministe. On peut aussi faire décroître $\alpha$, ex. $\alpha = \frac{1}{1 + \text{nb\_visites}(s, a)}$.)*

**Théorème de convergence du Q-learning** : si les récompenses immédiates sont bornées, $0 \le \gamma < 1$, et si **chaque paire $(s, a)$ est visitée infiniment souvent** (avec $\alpha$ décroissant convenablement dans le cas stochastique), alors $Q$ converge vers $Q^*$.

### 4.4 Q-learning (*off-policy*) vs SARSA (*on-policy*)
- **Q-learning est *off-policy*** : dans la mise à jour, il utilise $\max_{a'} Q(s', a')$ — il apprend la valeur de la **politique optimale**, même si pendant l'entraînement l'agent explore au hasard.
- **SARSA est *on-policy*** : il utilise l'action $a' = \pi(s')$ que sa **politique courante choisit réellement** :
  $$Q(s, a) \leftarrow (1 - \alpha)\, Q(s, a) + \alpha\big(r + \gamma\, Q(s', \pi(s'))\big)$$

---

## 5. Exploration vs Exploitation et Conception des Récompenses

### 5.1 Compromis Exploration / Exploitation (choix de l'action pendant l'apprentissage)

> 💡 **L'analogie du restaurant**  
> Si tu vas toujours dans ton restaurant habituel (*exploitation*), tu es sûr de bien manger, mais tu risques de rater un restaurant encore meilleur juste à côté. Si tu testes de nouveaux endroits de temps en temps (*exploration*), tu peux faire une super découverte !

- **Stratégie gloutonne (*greedy*)** : choisir toujours $\arg\max_a Q(s, a)$. *Danger : reste bloquée sur les premières actions trouvées et n'explore jamais les actions à $Q = 0$ !*
- **Stratégie $\epsilon$-greedy** *(la plus classique, utilisée en TP3)* :
  - avec probabilité $1 - \epsilon$ : choisir la **meilleure action** $\arg\max_a Q(s, a)$ (*exploitation*) ;
  - avec probabilité $\epsilon$ : choisir une **action au hasard** (*exploration*).
  - *(En pratique, on fait souvent diminuer $\epsilon$ au fil des épisodes : on explore beaucoup au début, puis on exploite de plus en plus.)*
- **Stratégie Softmax** : choisir chaque action avec une probabilité proportionnelle à $\exp(Q(s, a))$ (les actions prometteuses sont testées plus souvent).

> **Question classique d'annale (2022–2023 Q4 & Slide 80)** : *« Sans rien savoir d'autre que la table $Q$, par quelle paire `(état, action)` est-il malin de démarrer le prochain épisode ? »*  
> **Réponse attendue** : choisir une paire **`(s, a)` dont $Q(s, a) = 0$** (jamais encore explorée !), afin de découvrir sa vraie récompense et éviter de rester bloqué sur un optimum local.

### 5.2 Pièges de conception des récompenses (*Reward Shaping* — Annale 2025 & TP3)
Des récompenses mal réglées peuvent produire des comportements absurdes :
1. **Récompenses trop rares** *(ex. $0$ partout, $+1$ au trésor)* : l'apprentissage est **très lent** car l'agent erre au hasard sans aucun signal tant qu'il ne touche pas le trésor.
2. **Coût de déplacement $-1$ mais récompense du trésor trop faible ($+1$)** : si le trésor est à 6 pas, l'atteindre rapporte $-5 + 1 = -4 < 0$ ! L'agent est alors **découragé d'aller au trésor** (il préférera les actions non explorées à $0$, ou pire, un trou qui arrête l'épisode avec seulement $-1$ !).  
   $\implies$ **Solution** : donner au trésor une récompense **nettement supérieure** au coût maximal d'un trajet (ex. $+20$ ou $+100$).
3. **Trous / échecs à $0$ ou $-1$** : si chaque pas coûte $-1$ et tomber dans un trou coûte $0$ ou $-1$ (et termine l'épisode), l'agent peut apprendre à **se jeter dans le trou le plus proche** pour éviter d'accumuler les $-1$ !  
   $\implies$ **Solution** : associer aux trous / échecs une **forte pénalité négative** (ex. $-10$ ou $-100$).

### 5.3 Comment modéliser un problème RL à l'examen *(ex. Labyrinthe 2024, CartPole 2024)*
Si l'énoncé te demande de *« poser un problème comme un problème de renforcement »*, coche systématiquement ces **5 points** :
1. **États $S$** : quelles variables décrivent *complètement* la situation pour que la propriété de Markov soit vraie ? Préciser si elles sont **discrètes** ou **continues** *(ex. pour CartPole : position $x \in [-P, P]$, angle $\theta \in [-30^\circ, 30^\circ]$, **et les vitesses** $\dot{x}, \dot{\theta}$ sinon l'état n'est pas markovien !)*
2. **Actions $A(s)$** : liste exacte des actions possibles *(ex. `{gauche, droite}` ou `{N, S, E, O}`)*.
3. **Récompenses $r(s, a)$** : ce qu'on gagne/perd à chaque pas et aux états particuliers *(ex. $+1$ par pas tant que le bâton ne tombe pas, et $-100$ s'il tombe ou touche la butée ; ou $-t$ par déplacement dans un labyrinthe où l'on veut aller le plus vite possible + bonus au trésor)*.
4. **Déterministe ou non ?** : la même action dans le même état mène-t-elle toujours au même résultat ? Justifier.
5. **Conditions de fin d'un épisode (états terminaux)** : quand arrêter un essai *(ex. trésor atteint, trou/chute $|\theta| > 30^\circ$, butée $|x| \ge P$, ou **limite maximale de temps $T_{\max}$** pour éviter qu'un essai dure infiniment)*.

---

## 6. Checklist « Jour de l'Examen » RL — Les 7 pièges à éviter

1. **Ne pas oublier que la table $Q$ évolue PENDANT l'épisode** : dans Q-learning, quand tu fais le pas 2 d'une séquence, utilise la table $Q$ **déjà modifiée** par le pas 1 !
2. **Ne pas confondre Q-learning normal vs avec rétropropagation** :
   - *Sans rétropropagation* : on met à jour dans l'ordre chronologique (pas 1 $\to$ pas 2 $\to \dots \to$ dernier pas).
   - *Avec rétropropagation* : on garde les transitions de l'épisode et on met à jour **en sens inverse** (dernier pas $\to \dots \to$ pas 1).
3. **Attention au $\max_{a'} Q(s', a')$ quand la table est initialisée à $0$ et les récompenses sont négatives !**  
   Si $Q(s', \text{Bas}) = -1$ mais que $Q(s', \text{Droite}) = 0$ (non encore testé), alors $\max_{a'} Q(s', a') = \mathbf{0}$ (et NON $-1$ !). *Piège énorme de l'Annale 2025 Q2.3 !*
4. **État terminal $s'$** : si $s'$ est un état final (trésor ou trou), il n'y a pas d'action après, donc le terme $\gamma \max_{a'} Q(s', a')$ vaut **$0$** : $Q(s, a) \leftarrow r$.
5. **En Value Iteration synchrone (TD 2 Ex 1)** : utilise bien les valeurs $R$ de l'itération précédente pour calculer tous les $Q$ de la nouvelle itération.
6. **Pour modéliser un système physique (CartPole)** : pense aux **vitesses** ($\dot{x}, \dot{\theta}$) en plus des positions ($x, \theta$), et n'oublie pas la **limite $T_{\max}$** comme condition de fin d'épisode !
7. **Savoir justifier $\gamma < 1$** : favorise les récompenses rapides + assure la convergence de la somme infinie $\sum \gamma^i r_i$.
