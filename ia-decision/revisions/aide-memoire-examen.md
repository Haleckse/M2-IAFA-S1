# Aide-mémoire manuscrit d'examen — IA & Décision

> **Organisation prête à recopier à la main** (format **2 feuilles A4 recto-verso** = 4 faces) :
> - **Feuille 1 — Recto :** Décision sous incertitude (Ignorance totale + Risque / Utilité espérée)
> - **Feuille 1 — Verso :** Décision sous incertitude (Possibilités + Choquet + Probas imprécises + Dempster-Shafer)
> - **Feuille 2 — Recto :** Processus de Markov — MDP (Modélisation, Matrices, Récompenses à long terme, Bellman)
> - **Feuille 2 — Verso :** MDP & RL (Horizon fini, Policy/Value Iteration, Différences PI/VI, Bandits, Q-Learning)

---

## FEUILLE 1 — RECTO : Décision sous incertitude (1/2)

### 1. Cadre & Dominance
- Matrice $(A \times S)$ : **lignes = actions $a_i$** (ce qu'on choisit), **colonnes = états $s_j$** (hasard), cases = $u(a_i, s_j)$.
- **Coût fixe** (assurance, ticket) : retranché dans **toutes les colonnes** de la ligne !
- **Dominance stricte :** $\forall s,\; u(a, s) > u(a', s)$ $\to$ éliminer $a'$.

### 2. Ignorance totale (aucune proba)

| Critère | Formule | Choix | Ordinal / Cardinal & Piège |
| :--- | :--- | :--- | :--- |
| **Wald (Maximin)** | $W(a) = \min_s u(a,s)$ | $\max_a$ | Ordinal. Pessimiste ; bcp d'ex-æquo. |
| **Maximax** | $M(a) = \max_s u(a,s)$ | $\max_a$ | Ordinal. Optimiste. |
| **Hurwicz ($\alpha \in [0,1]$)** | $H_\alpha(a) = \alpha \max_s u + (1-\alpha)\min_s u$ | $\max_a$ | Cardinal. $\alpha=0 \Rightarrow$ Wald, $\alpha=1 \Rightarrow$ Maximax. |
| **Laplace** | $L(a) = \frac{1}{\|S\|}\sum_s u(a,s)$ | $\max_a$ | Cardinal. **Sensible au découpage des états.** |
| **Savage (Minimax Regret)** | $R(a,s) = \max_{a'} u(a',s) - u(a,s)$ ; $S(a) = \max_s R(a,s)$ | **$\min_a$** | Cardinal. **Viole IIA** (ajouter une action non choisie peut inverser le classement). |
| **Leximin** | Trier $u_{(1)}(a) \le \dots \le u_{(n)}(a)$, ordre lexico | $\max_{\text{lex}}$ | Ordinal. Raffine Wald, respecte Pareto. |

- **Recette Savage (anti-erreur) :** (1) $\max$ **par colonne** $M_j$ $\to$ (2) remplacer chaque case par $M_j - u(a_i, s_j) \ge 0$ (au moins un $0$/colonne) $\to$ (3) $\max$ **par ligne** $\to$ (4) **$\min$** des lignes.

### 3. Décision dans le risque — Utilité espérée (VNM)
- **Formule :** $EU(a) = \sum_{s \in S} P(s)\cdot u(c(a, s)) \quad \to \quad a^* = \arg\max_a EU(a)$.
- **Axiomes VNM :** préordre total (complet + transitif), continuité, **indépendance** ($L_1 \succeq L_2 \iff pL_1 + (1-p)L_3 \succeq pL_2 + (1-p)L_3$).
- **Unicité :** $u$ unique à une **transformation affine positive** près ($u' = \alpha u + \beta,\; \alpha > 0$) $\implies$ on peut fixer $u(x_{\min}) = 0$ (et $u(x_{\max}) = 1$).
- **Équivalent certain ($EC$) :** $u(EC) = EU(X) \iff EC = u^{-1}(EU(X))$.
- **Prime de risque :** $\rho = \mathbb{E}[X] - EC$.

| Attitude | Forme de $u$ | Dérivée | $u(\mathbb{E}[X])$ vs $EU(X)$ | $EC$ vs $\mathbb{E}[X]$ | Prime $\rho$ |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Averse (ConCAVE)** | Concave (ex. $\sqrt{x}, \ln x$) | $u'' < 0$ | $u(\mathbb{E}[X]) > EU(X)$ | $EC < \mathbb{E}[X]$ | $\rho > 0$ |
| **Neutre** | Linéaire ($ax+b$) | $u'' = 0$ | $u(\mathbb{E}[X]) = EU(X)$ | $EC = \mathbb{E}[X]$ | $\rho = 0$ |
| **Favorable (ConVEXE)** | Convexe (ex. $x^2, e^x$) | $u'' > 0$ | $u(\mathbb{E}[X]) < EU(X)$ | $EC > \mathbb{E}[X]$ | $\rho < 0$ |

- **Astuce « condition d'aversion sur $u$ » (sans formule de $u$, avec $u(0)=0$) :**
  Pour comparer $x$ sûr entre $0$ et $M$ : trouver $q = \frac{x}{M}$ (donne $\mathbb{E} = x$). Concave $\iff u(x) > q\, u(M) \iff \frac{u(x)}{u(M)} > \frac{x}{M}$.
- **Élicitation :** $u(x) = p$ où $x \sim \langle (x_{\max}, p), (x_{\min}, 1-p) \rangle$.

### 4. Les 2 paradoxes (questions de cours)
- **Allais (1953) :** *effet de certitude* $\implies$ viole l'**axiome d'indépendance** de VNM ($A_1 = (100\text{M}, 1) \succ A_2 = (500\text{M}:0{,}10,\; 100\text{M}:0{,}89,\; 0:0{,}01)$ mais $B_2 = (500\text{M}:0{,}10,\; 0:0{,}90) \succ B_1 = (100\text{M}:0{,}11,\; 0:0{,}89)$).
- **Ellsberg (1961) :** *aversion à l'ambiguïté* (urne 30 Rouges + 60 Noires/Jaunes inconnues) : on préfère $R$ ($1/3$ connu) à $N$ (inconnu), mais $N \cup J$ ($2/3$ connu) à $R \cup J$ (inconnu) $\implies$ **incompatible avec une probabilité additive unique** (viole la chose sûre).

---

## FEUILLE 1 — VERSO : Décision sous incertitude (2/2)

### 5. Théorie des possibilités (qualitatif)
- **Distribution normalisée :** $\pi : S \to [0, 1]$ avec $\max_{s \in S} \pi(s) = 1$.
- **Possibilité :** $\Pi(E) = \max_{s \in E} \pi(s)$ ($\Pi(\emptyset) = 0$) ; $\Pi(A \cup B) = \max(\Pi(A), \Pi(B))$.
- **Nécessité (certitude) :** $N(E) = 1 - \Pi(\overline{E}) = \min_{s \notin E}(1 - \pi(s))$ ($N(S) = 1$) ; $N(A \cap B) = \min(N(A), N(B))$.
- **Preuve clé ($N(A) > 0 \implies \Pi(A) = 1$) :** $N(A) > 0 \iff 1 - \Pi(\overline{A}) > 0 \iff \Pi(\overline{A}) < 1$. Or $\max(\Pi(A), \Pi(\overline{A})) = \Pi(S) = 1$, donc $\Pi(A) = 1$. *(Contraposée : $\Pi(A) < 1 \implies N(A) = 0$.)*
- **Intervalle flou (triangle / trapèze) :** noyau = $\{\pi = 1\}$, support = $\{\pi > 0\}$ ; lire $\pi(x)$ par interpolation linéaire sur les pentes, puis $\Pi(E) = \sup_{x \in E}\pi(x)$ et $N(E) = 1 - \sup_{x \notin E}\pi(x)$.
- **Utilités possibilistes** (avec $u \in [0, 1]$, ex. $u(x) = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$) :
  - **Optimiste :** $U_{\text{opt}}(a) = \max_{s \in S} \min\big(\pi(s),\; u(a, s)\big)$
  - **Pessimiste :** $U_{\text{pess}}(a) = \min_{s \in S} \max\big(1 - \pi(s),\; u(a, s)\big)$
  - *Vérif :* $\pi \equiv 1 \Rightarrow$ Maximax / Wald ; toujours $U_{\text{pess}}(a) \le U_{\text{opt}}(a)$.

### 6. Capacités, Intégrale de Choquet & RDU
- **À quoi ça sert ?** C'est l'équivalent de l'espérance $EU$ quand les poids $\mu(E)$ ne sont **pas additifs** (ex. $\mu = \underline{P}$, $\mu = Bel$, ou $\mu(E) = \varphi(P(E))$ en RDU). Une **capacité** vérifie $\mu(\emptyset) = 0$, $\mu(S) = 1$, et $E \subseteq F \implies \mu(E) \le \mu(F)$.
- **Méthode « des marches d'escalier » pour calculer $C_\mu(a)$ (sur 3 états, zéro indice compliqué) :**
  1. **Trier les utilités de $a$ du PLUS PETIT au PLUS GRAND** *(⚠️ l'ordre change selon l'action !)* :
     $$u_1 \le u_2 \le u_3 \qquad (\text{états correspondants : } e_1,\; e_2,\; e_3)$$
  2. **Additionner les 3 marches en enlevant le plus petit état à chaque marche :**
     $$C_\mu(a) = \underbrace{u_1 \cdot \mu(S)}_{\substack{\text{socle garanti} \\ (\mu(S) = 1)}} \;+\; \underbrace{(u_2 - u_1) \cdot \mu(\{e_2, e_3\})}_{\text{on enlève } e_1} \;+\; \underbrace{(u_3 - u_2) \cdot \mu(\{e_3\})}_{\text{on enlève } e_1 \text{ et } e_2}$$
     *(S'il y a $n$ états, on continue pareil : $+ (u_k - u_{k-1})\,\mu(\{e_k, \dots, e_n\})$. Si toutes les utilités valent $c$, alors $C_\mu(a) = c$.)*
- **Exemple chiffré :** $u(B)=1,\; u(S)=5,\; u(C)=8$ avec $\mu(\{S, C\}) = 0{,}6$ et $\mu(\{C\}) = 0{,}1$ :
  1. Tri croissant : **$B(1) < S(5) < C(8)$**.
  2. $C_\mu(a) = 1 \times 1 \;+\; (5 - 1) \times \mu(\{S, C\}) \;+\; (8 - 5) \times \mu(\{C\}) = 1 + 4(0{,}6) + 3(0{,}1) = \mathbf{3{,}7}$.
- **Cas particuliers :** $\mu = P$ (additif) $\implies C_P(a) = EU(a)$. **RDU :** $\mu(E) = \varphi(P(E))$ ($\varphi$ convexe comme $p^2 \Rightarrow$ pessimiste ; $\varphi$ concave $\Rightarrow$ optimiste).

### 7. Probabilités imprécises ($\mathcal{P}$)
- **Étape 0 (si l'intervalle du 3ème état $s_3$ n'est pas donné) :** comme $P(s_1)+P(s_2)+P(s_3)=1$,
  $$\underline{p}_3 = \max(0,\; 1 - \overline{p}_1 - \overline{p}_2), \qquad \overline{p}_3 = \min(1,\; 1 - \underline{p}_1 - \underline{p}_2)$$
- À partir des intervalles $P(s_i) \in [\underline{p}_i, \overline{p}_i]$ :
  $$\underline{P}(E) = \max\!\left(\sum_{s_i \in E} \underline{p}_i,\; 1 - \sum_{s_j \notin E} \overline{p}_j\right), \qquad \overline{P}(E) = 1 - \underline{P}(\overline{E})$$
- **$\Gamma$-maximin (pessimiste) :** $\min_{P \in \mathcal{P}} \mathbb{E}_P[u(a)] = C_{\underline{P}}(a)$ *(vérif rapide : mettre la proba max sur le pire état et min sur le meilleur !)*.
- **$\Gamma$-maximax (optimiste) :** $\max_{P \in \mathcal{P}} \mathbb{E}_P[u(a)] = C_{\overline{P}}(a)$.

### 8. Fonctions de croyance (Dempster-Shafer)
- **Masse $m : 2^S \to [0, 1]$** ($\sum_E m(E) = 1$, éléments focaux : $m(E) > 0$). Capteur de fiabilité $\alpha$ indiquant $A$ : $m(A) = \alpha$, $m(S) = 1 - \alpha$.
- **Croyance / Plausibilité :**
  $$Bel(A) = \sum_{\emptyset \neq E \subseteq A} m(E) \quad (\text{inclus dans } A), \qquad Pl(A) = \sum_{E \cap A \neq \emptyset} m(E) = 1 - Bel(\overline{A}) \quad (\text{intersecte } A)$$
  Encadrement : $\mathbf{Bel(A) \le P(A) \le Pl(A)}$.
- **Fusion conjonctive de $m_1$ et $m_2$ :** tableau (focaux de $m_1$ en lignes, focaux de $m_2$ en colonnes), case = $(B \cap C,\; m_1(B)\cdot m_2(C))$, puis additionner les cases donnant le même ensemble $A$ :
  $$m_{1,2}(A) = \sum_{B \cap C = A} m_1(B)\, m_2(C), \qquad \text{conflit } K = m_{1,2}(\emptyset)$$
  *(Vérif : somme de toutes les masses y compris $m_{1,2}(\emptyset) = 1$. Si normalisation Dempster demandée : diviser $A \neq \emptyset$ par $1 - K$.)*
- **Critères de décision sous $m$ :**
  - **Pessimiste :** $C_{Bel}(a) = \sum_E m(E) \min_{s \in E} u(a, s)$ *(averse à l'ambiguïté)*.
  - **Optimiste :** $C_{Pl}(a) = \sum_E m(E) \max_{s \in E} u(a, s)$.
  - **Pignistique ($q$, Laplace) :** $q(s) = \sum_{E \ni s} \frac{m(E)}{|E|}$ puis $EU_q(a) = \sum_s q(s)\, u(a, s)$ *(neutre face à l'ambiguïté)*.
  - **Propriété :** $q \in \mathcal{F}(m)$ et **$C_{Bel}(a) \le EU_q(a) \le C_{Pl}(a)$**.

### 9. Guide opérationnel des tableaux — Décision sous incertitude

| Situation | Lignes | Colonnes | Comment remplir chaque case & conclure |
| :--- | :--- | :--- | :--- |
| **Matrice de décision** *(données)* | Actions $a_i$ | États $s_j$ | Mettre $u(a_i, s_j)$. Retrancher tout coût fixe dans **toutes** les colonnes de la ligne. |
| **Regrets (Savage)** | Actions $a_i$ | États $s_j$ | (1) $\max$ par **colonne** $M_j$ $\to$ (2) case $= M_j - u(a_i, s_j) \ge 0$ (au moins un $0$/colonne) $\to$ (3) $\max$ par **ligne** $\to$ (4) choisir le **$\min$** des lignes. |
| **Fusion $m_{1,2}$** *(2 capteurs)* | Boîtes $B$ de $m_1$ *(+ poids)* | Boîtes $C$ de $m_2$ *(+ poids)* | Case $= (B \cap C,\; m_1(B)\cdot m_2(C))$. Regrouper les ensembles identiques en additionnant les poids. **Vérif : somme totale $= 1$** (avec $\emptyset$). |
| **Décision $C_{Bel}$ / $C_{Pl}$** *(sous $m$)* | Actions $a_i$ | Boîtes $E$ de $m$ *(+ poids $m(E)$)* | Pour $C_{Bel}$ : mettre $\min_{s \in E} u(a_i, s)$ *(pire cas DANS la boîte)* ; pour $C_{Pl}$ : $\max_{s \in E} u(a_i, s)$. Total ligne $= \sum_E m(E)\cdot \text{case}$. Choisir le **$\max$** des totaux. *(Recherche de zone $Z$ : $+z-\text{coût}$ si $E \subseteq Z$, $-\text{coût}$ sinon.)* |

---

## FEUILLE 2 — RECTO : Processus de Décision Markoviens — MDP (1/2)

### 1. Formalisme & Définitions (questions de cours)
- **MDP :** quintuplet $(S, A, P, r, \gamma)$ : états finis $S$, actions finies $A$, transitions $P(s' \mid s, a)$ (ou $T(s, a, s')$), récompense $r(s, a)$ (ou $r(s, a, s')$), facteur d'escompte $\gamma \in [0, 1[$.
- **Hypothèse de Markov :** $P(s_{t+1} \mid s_t, a_t, s_{t-1}, \dots, s_0) = P(s_{t+1} \mid s_t, a_t)$ (le futur ne dépend que du présent).
- **MDP déterministe :** pour tout $(s, a)$, la distribution $P(\cdot \mid s, a)$ donne la probabilité **$1$ à un unique état** $s'$ et $0$ à tous les autres.
- **Compter $|S|$ :** produit cartésien des variables nécessaires à Markov. *(Piège : un objet/passager ramassable sur $k$ lieux a **$k + 1$** états en incluant « transporté » ! Ex. Taxi $5\times 5$ : $25 \times 5 \times 4 = 500$.)*

### 2. Construire les matrices d'un MDP (méthode anti-erreur)
- **Matrices de transition $T_a$ :** **1 matrice carrée $|S| \times |S|$ par action $a$**.
  - **Ligne = départ $s$**, **Colonne = arrivée $s'$**, case $= P(s' \mid s, a)$.
  - « *Sinon on reste* » $\to$ complément à $1$ sur la diagonale ($1 - \sum$ autres probas).
  - **Vérification obligatoire :** **chaque ligne somme à $1$** (pas forcément les colonnes !).
- **Matrice de récompenses :**
  - Si $r(s, a)$ : **1 matrice $|S| \times |A|$** (lignes = états, colonnes = actions).
  - Si $r(s, a, s')$ : **1 matrice $|S| \times |S|$ par action** (et $r(s, a) = \sum_{s'} P(s' \mid s, a)\, r(s, a, s')$).
  - Si valeurs à proposer : $+10$ (objectif), $-1/-2$ (coût normal), $-20/-100$ (échec à éviter).

### 3. Facteur d'escompte $\gamma$ & Récompenses à long terme
- **Utilité cumulée :** $R(\tau) = \sum_{t=0}^{+\infty} \gamma^t\, r_{t+1} = r_1 + \gamma r_2 + \gamma^2 r_3 + \dots$ *(1er pas : $\gamma^0$, $n$-ième pas : $\gamma^{n-1}$)*.
- **Rôle de $\gamma$ :** garantit la convergence ($|R(\tau)| \le \frac{R_{\max}}{1-\gamma}$) et la préférence pour le présent.
  - $\gamma = 0 \implies$ **myope** (ne regarde que $r(s, a)$).
  - $\gamma \to 1 \implies$ **prévoyant** (long terme). $\gamma = 1$ uniquement en horizon fini ou avec état terminal certain.
  - Changer $\gamma$ peut **changer $\pi^*$**. Avec $\gamma < 1$ et gains $> 0$, un détour gratuit ($r=0$) est toujours sous-optimal ($\gamma > \gamma^2$).
- **Séries géométriques :** $\sum_{i=0}^{+\infty} \gamma^i = \frac{1}{1 - \gamma}$ ; $\sum_{i=0}^{k-1} \gamma^i = \frac{1 - \gamma^k}{1 - \gamma}$.
- **Décalage constant $+C$** (sur toutes les récompenses en horizon infini) : toutes les utilités augmentent de **$\frac{C}{1 - \gamma}$**, et **$\pi^*$ ne change pas**.
- **Les 4 méthodes de calcul de $U(s)$ :**
  1. **Trajectoire finie ($k$ pas) :** $r_1 + \gamma r_2 + \dots + \gamma^{k-1} r_k$ ; grille avec $\gamma = 1$ $\to$ remplir **par vagues à rebours** depuis le but ($R_{\text{but}}$, puis $-1$ par pas sans traverser de mur).
  2. **Boucle constante $c$ :** $U = \frac{c}{1 - \gamma}$.
  3. **Cycle déterministe de longueur $L$ :** $U(s_0) = \frac{r_1 + \gamma r_2 + \dots + \gamma^{L-1} r_L}{1 - \gamma^L}$, puis remonter $U(s_{L-1}), \dots$
  4. **Stochastique (politique $\pi$ fixée) :** système linéaire de Bellman.

### 4. Équations de Bellman
- **Politique fixée $\pi$** ($U^\pi(s)$ aussi noté $V^\pi(s)$ ou $R(\pi, s)$) :
  $$U^\pi(s) = r(s, \pi(s)) + \gamma \sum_{s' \in S} P(s' \mid s, \pi(s))\, U^\pi(s')$$
  *(Lire directement la ligne $s$ de $T_{\pi(s)}$ ! En déterministe : un seul terme $r + \gamma U^\pi(s_{\text{suiv}})$.)*
  - **Astuce algèbre (isoler $U^\pi$) :** poser $x = U^\pi(s)$. Toute équation **$x = A + B\,x$** donne **$x = \dfrac{A}{1 - B}$**.
- **Optimalité :**
  $$Q^*(s, a) = r(s, a) + \gamma \sum_{s' \in S} P(s' \mid s, a)\, U^*(s'), \qquad U^*(s) = \max_{a \in A} Q^*(s, a), \qquad \pi^*(s) = \arg\max_{a \in A} Q^*(s, a)$$
  *(État terminal / absorbant : $U(s_{\text{term}}) = 0$ sauf indication contraire.)*

---

## FEUILLE 2 — VERSO : Algorithmes MDP & Apprentissage par renforcement (2/2)

### 5. Horizon fini ($H$ pas) — Programmation dynamique rétrograde
- Initialisation ($k = 0$) : $U_0(s) = 0$ (ou récompense terminale donnée).
- Pour $k = 1, 2, \dots, H$ (il reste $k$ pas) :
  $$Q_k(s, a) = r(s, a) + \sum_{s'} P(s' \mid s, a)\, U_{k-1}(s'), \qquad U_k(s) = \max_a Q_k(s, a), \qquad \pi_k(s) = \arg\max_a Q_k(s, a)$$
- ⚠️ La politique optimale $\pi_k(s)$ **dépend de $k$** (non stationnaire) ! (Ajouter $\gamma$ devant $U_{k-1}$ si précisé.)

### 6. Horizon infini — Algorithmes (modèle connu)
- **Policy Evaluation (pour $\pi$ fixée) :** soit **système linéaire exact** (à la main sur 2–3 états), soit **itératif** ($U_{k+1}(s) \leftarrow r(s, \pi(s)) + \gamma \sum_{s'} P(s' \mid s, \pi(s)) U_k(s')$ jusqu'à $\Delta < \varepsilon$).
- **Policy Iteration :**
  1. Choisir $\pi_0$.
  2. **Évaluer** $\pi_k \to U^{\pi_k}$ (*Policy Evaluation*).
  3. **Améliorer :** $\pi_{k+1}(s) \leftarrow \arg\max_a \big[r(s, a) + \gamma \sum_{s'} P(s' \mid s, a)\, U^{\pi_k}(s')\big]$.
  4. **Arrêt** dès que $\forall s,\; \pi_{k+1}(s) = \pi_k(s)$ (exact en nombre fini d'itérations).
- **Value Iteration :**
  1. Initialiser $U_0(s) = 0$.
  2. Itérer : $U_{k+1}(s) \leftarrow \max_a \big[r(s, a) + \gamma \sum_{s'} P(s' \mid s, a)\, U_k(s')\big]$ et $\Delta_{k+1} = \max_s |U_{k+1}(s) - U_k(s)|$.
  3. **Arrêt** quand $\Delta_{k+1} \le \varepsilon \frac{1-\gamma}{\gamma}$ (garantit $\|U_{k+1} - U^*\|_\infty \le \frac{\gamma}{1-\gamma}\Delta_{k+1} \le \varepsilon$).
  4. **Extraire $\pi^*$ à la fin** par $\arg\max_a$.

#### Différences Policy Iteration vs Value Iteration (question de cours !)
1. **Initialisation / politique :** PI part d'une politique $\pi_0$ explicite ; VI part de $U_0 = 0$ sans expliciter de politique pendant la boucle (extraite à la fin).
2. **Appel à *Policy Evaluation* :** PI appelle *Policy Evaluation* à chaque itération ; VI jamais (applique directement le $\max_a$).
3. **Arrêt / convergence :** PI s'arrête quand $\pi$ ne change plus (convergence exacte finie) ; VI quand les valeurs $U(s)$ ne varient plus ($\Delta \le \text{seuil}$, asymptotique).

#### Comment trouver & écrire $\pi^*$ en examen
- **2–3 politiques possibles (TD Q7.4) :** évaluer chaque politique par Bellman et prendre le $\max$.
- **$U^*$ déjà connue :** $\pi^*(s) = \arg\max_a Q^*(s, a)$ (sur grille $-1$, pointer vers le plus grand voisin).
- **Rédaction propre :** donner **une action par état non terminal** (tableau `s | π*(s)`, liste `π*(H)=L, ...`, ou flèches sur grille ; en horizon fini : préciser $\pi_1, \pi_2, \dots$).

### 7. Bandits manchots & Apprentissage par renforcement (modèle inconnu)
- **Mise à jour incrémentale de $Q$ (preuve en 3 lignes) :**
  Avec $N_{t+1}(k) = N_t(k) + 1$ et $\alpha = \frac{1}{N_{t+1}(k)}$ :
  $$Q_{t+1}(k) = \frac{N_t(k)\, Q_t(k) + R_{t+1}}{N_{t+1}(k)} = \frac{N_{t+1}(k) - 1}{N_{t+1}(k)}\, Q_t(k) + \frac{1}{N_{t+1}(k)}\, R_{t+1} = (1 - \alpha)\, Q_t(k) + \alpha\, R_{t+1}$$
- **$\varepsilon$-gourmand ($K$ machines, $k^*$ meilleure) :** exploite $k^*$ avec prob. $1 - \varepsilon$, explore uniformément ($\varepsilon / K$ chacune, **y compris $k^*$**). Récompense moyenne limite :
  $$E_{\text{moy}} = \left(1 - \varepsilon + \frac{\varepsilon}{K}\right) E_{k^*} + \sum_{k \neq k^*} \frac{\varepsilon}{K}\, E_k$$
- **UCB :** choisir $k$ qui maximise $Q_t(k) + c\sqrt{\frac{2\ln t}{N_t(k)}}$.
  - $c = 0 \implies$ **glouton**. $1/N_t(k)$ favorise les actions **peu essayées**. $\ln t$ ralentit la décroissance mais $\frac{\ln t}{N_t(k)} \to 0 \implies$ on **explore au début**, puis on **exploite de plus en plus**.
- **Q-Learning (sur MDP sans modèle) :** à chaque transition $(s_t, a_t, r_{t+1}, s_{t+1})$ :
  $$Q(s_t, a_t) \leftarrow (1 - \alpha)\, Q(s_t, a_t) + \alpha\Big(r_{t+1} + \gamma \max_{a'} Q(s_{t+1}, a')\Big)$$
  - Si $\alpha = 1$ : $Q(s_t, a_t) \leftarrow r_{t+1} + \gamma \max_{a'} Q(s_{t+1}, a')$. **Piège stochastique :** $\alpha = 1$ écrase / oublie les passages précédents $\implies$ il faut **$\alpha < 1$** (décroissant) en stochastique !
- **Q-Learning vs SARSA :** Q-Learning est **off-policy** (utilise $\max_{a'} Q(s_{t+1}, a')$, apprend $Q^*$) ; SARSA est **on-policy** (utilise $Q(s_{t+1}, a_{t+1})$ de l'action réellement jouée).
- **POMDP :** état $s_t$ **partiellement observable** via une observation $o_t$ ($O(o_t \mid s_t, a_{t-1})$) $\to$ raisonne sur une distribution de croyance (*belief state*).

### 8. Guide opérationnel des tableaux — MDP & RL

| Situation | Lignes | Colonnes | Comment remplir chaque case & vérifier |
| :--- | :--- | :--- | :--- |
| **Transitions $T_a$** *(1 matrice par action $a$)* | État de **départ** $s$ | État d'**arrivée** $s'$ | Mettre $P(s' \mid s, a)$. « Sinon reste » $= 1 - \sum$ autres probas. **Vérif obligatoire : somme de chaque ligne $= 1$.** |
| **Récompenses $r(s, a)$** *(cas courant)* | États $s$ | Actions $a$ | Mettre $r(s, a)$. *(Si $r(s, a, s')$ : faire **1 matrice $s \times s'$ par action $a$**.)* |
| **Politique $\pi^*$** *(horizon infini)* | 1 ligne `s` / 1 ligne `π*(s)` | Tous les états non terminaux | Mettre **une unique action** par état *(ou flèches $\uparrow\downarrow\leftarrow\rightarrow$ directement sur une grille)*. |
| **Horizon fini ($H$ pas)** | États $s$ | Pas restants $k = 0, 1, \dots, H$ | Colonne $k=0$ : $U_0(s)$. Remplir colonne $k$ depuis $k-1$ en notant $U_k(s)$ **et** $\pi_k(s)$. |
| **Value Iteration** | Itérations $k = 0, 1, 2, \dots$ | $U_k(s_1), \dots, U_k(s_n)$ + $\Delta_k$ | Init $U_0 = 0$. Ligne $k$ calculée depuis ligne $k-1$ via $\max_a$. $\Delta_k = \max_s \|U_k(s) - U_{k-1}(s)\|$. Extraire $\pi^*$ à la fin. |
| **Q-Learning à la main** | Transitions observées $(s_t \to s_{t+1}, r)$ | Tous les couples $(s, a)$ possibles | Init à $0$. À chaque ligne, ne modifier **que** la colonne $(s_t, a_t)$ avec $(1-\alpha)Q(s_t, a_t) + \alpha(r + \gamma \max_{a'} Q(s_{t+1}, a'))$. |
