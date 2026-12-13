# Fiche de cours — Processus de Décision Markoviens (MDP) & Apprentissage par renforcement

> **Références du cours :** `iadec26_2mdps_diapos.pdf` (H. Fargier / J. Mengin) & `iadec26_2-MDPs_exos-revision-IAFA+solutions.pdf`.

---

## 1. Formalisme et modélisation d'un MDP

Un **Processus de Décision Markovien (MDP)** modélise un problème de décision **séquentielle** dans un environnement stochastique et entièrement observable. Il est défini par un quintuplet **$(S, A, P, r, \gamma)$** :

- **$S$** : ensemble fini d'**états** observables.
- **$A$** : ensemble fini d'**actions** (ou $A(s)$ pour les actions applicables en $s$).
- **$P(s' \mid s, a)$** (aussi noté $T(s, a, s')$) : **fonction de transition**, probabilité de passer dans l'état $s'$ en exécutant $a$ depuis $s$.
  - *Contrainte à vérifier en modélisation :* pour tout $(s, a)$, $\sum_{s' \in S} P(s' \mid s, a) = 1$ (chaque ligne d'une matrice de transition $T_a$ somme à $1$).
- **$r(s, a)$** ou **$r(s, a, s')$** ou **$R(s)$** : **récompense immédiate** (reward, ou coût négatif).
  - *Lien :* $r(s, a) = \sum_{s' \in S} P(s' \mid s, a)\, r(s, a, s')$.
- **$\gamma \in [0, 1[$** : **facteur d'escompte** (ou de dépréciation / d'oubli).

### Définitions clés (questions de cours classiques)
- **Hypothèse de Markov :** la distribution de l'état suivant $s_{t+1}$ et de la récompense $r_{t+1}$ ne dépend **que** de l'état courant $s_t$ et de l'action courante $a_t$, indépendamment de tout l'historique passé $(s_0, a_0, \dots, s_{t-1}, a_{t-1})$ :
  $$P(s_{t+1} \mid s_t, a_t, s_{t-1}, a_{t-1}, \dots, s_0, a_0) = P(s_{t+1} \mid s_t, a_t)$$
- **MDP déterministe :** une action effectuée dans un état donné conduit toujours à **un seul** état suivant ; autrement dit, pour tout $(s, a)$, la distribution $P(\cdot \mid s, a)$ accorde la probabilité $1$ à un unique état $s'$ et $0$ à tous les autres.

### Méthode d'examen : construire les matrices d'un MDP étape par étape

Lorsqu'un sujet demande *« Modéliser ce problème par un MDP et donner les matrices de transition et de récompense »* (comme l'annale Satellite ou le TD Taxi), suivre systématiquement ces **5 étapes** :

#### Étape 1 — Identifier les états $S$ et les actions $A$
- Lister les **états** $S = \{s_1, \dots, s_n\}$ : inclure toute information nécessaire pour que le futur ne dépende que de l'état présent (**hypothèse de Markov**).
  - *Exemple (TD Taxi, grille $5 \times 5$, 4 points de prise/dépose) :* un état = $(\text{position taxi } 25,\; \text{position passager } 5\text{ dont dans le taxi},\; \text{destination } 4) \implies |S| = 25 \times 5 \times 4 = 500$ états.
- Lister les **actions** $A = \{a_1, \dots, a_m\}$ possibles (en précisant si certaines ne sont autorisées que dans certains états).

#### Étape 2 — Construire les matrices de transition $T_a$
- **Combien de matrices ?** On écrit **une matrice carrée $|S| \times |S|$ par action $a \in A$** (notée $T_a$ ou $P_a$).
- **Convention lignes / colonnes :**
  - **Ligne** = état de **départ** $s$,
  - **Colonne** = état d'**arrivée** $s'$,
  - **Case $(s, s')$** = $P(s' \mid s, a)$ (probabilité d'aller de $s$ vers $s'$ en faisant $a$).
- **Comment remplir sans se tromper :**
  1. Traduire chaque phrase de l'énoncé ligne par ligne.
  2. Pour « *sinon on reste dans le même état* », mettre le complément à $1$ : $1 - (\text{somme des autres probabilités de la ligne})$ (ex : si on va en $s_2$ avec prob. $p$ et en $s_3$ avec prob. $p^2$, la case diagonale vaut $1 - p - p^2$).
  3. Pour une action **déterministe** depuis $s$ vers $s^*$, mettre **$1$** dans la colonne $s^*$ et **$0$** partout ailleurs sur la ligne.
- **Vérification obligatoire (anti-erreur) :**
  - Toutes les cases sont dans $[0, 1]$ ;
  - **La somme de chaque ligne vaut exactement $1$** ($\sum_{s'} T_a(s, s') = 1$). *(Ne pas confondre : les colonnes, elles, ne somment pas forcément à $1$ !)*

#### Étape 3 — Construire les matrices / tables de récompenses $R$
Le format dépend de ce dont dépend la récompense dans l'énoncé :
1. **Récompense $r(s, a)$** (dépend de l'état de départ et de l'action — *cas le plus fréquent*) :
   - **Une seule matrice de taille $|S| \times |A|$** : lignes = états $s$, colonnes = actions $a$, case = $r(s, a)$.
2. **Récompense $r(s, a, s')$** (dépend aussi de l'état d'arrivée $s'$) :
   - **Une matrice $|S| \times |S|$ par action $a$** (même format lignes/colonnes que $T_a$).
   - *Astuce calcul :* pour simplifier Bellman / Value Iteration, on peut pré-calculer l'espérance de récompense immédiate : $r(s, a) = \sum_{s'} P(s' \mid s, a)\, r(s, a, s')$.
3. **Récompense $R(s)$** (dépend uniquement de l'état) :
   - Un simple **vecteur colonne** de taille $|S|$.
- **Si l'énoncé demande de *proposer* des valeurs numériques :**
  - Choisir une récompense **positive** pour une action utile / objectif atteint (ex. $+10$),
  - **Nulle ou légèrement négative** pour une action de coût / maintenance / déplacement (ex. $-1$ ou $-2$),
  - **Fortement négative** pour un état critique / échec à éviter (ex. $-20$ ou $-100$).

#### Étape 4 — Compléter avec $\gamma$ et la politique $\pi$
- Préciser le facteur d'escompte $\gamma \in [0, 1[$ (par défaut $\gamma = 0{,}9$ si on doit proposer une valeur).
- Une politique stationnaire $\pi$ s'écrit simplement comme un tableau associant **une action à chaque état** : $\pi : s_1 \mapsto a_i,\; s_2 \mapsto a_j,\; \dots$

#### Étape 5 — Lire directement ses matrices pour écrire Bellman
Une fois $T_a$ et $r(s, a)$ posées, écrire l'équation de Bellman pour un couple $(s, a)$ devient mécanique : **on lit simplement la ligne $s$ de la matrice $T_a$** !
$$Q(s, a) = r(s, a) + \gamma \sum_{s' \in S} \underbrace{T_a(s, s')}_{\text{ligne } s \text{ de } T_a} \cdot U(s')$$

> **Mini-exemple complet (2 états $B, D$ ; 2 actions $C, M$) :**
> - *Transition action $C$ :* de $B$, reste en $B$ ($0{,}5$) ou va en $D$ ($0{,}5$) ; de $D$, reste en $D$ ($1$).
> - *Transition action $M$ :* de $B$, reste en $B$ ($1$) ; de $D$, va en $B$ ($0{,}8$) ou reste en $D$ ($0{,}2$).
>
> $$T_C = \begin{array}{c|cc} & B & D \\ \hline B & 0{,}5 & 0{,}5 \\ D & 0 & 1 \end{array} \qquad T_M = \begin{array}{c|cc} & B & D \\ \hline B & 1 & 0 \\ D & 0{,}8 & 0{,}2 \end{array} \qquad R(s, a) = \begin{array}{c|cc} & C & M \\ \hline B & +4 & +2 \\ D & 0 & -1 \end{array}$$
> - *Lecture directe de la ligne $D$ de $T_M$ :* $Q(D, M) = -1 + \gamma\big(0{,}8\, U(B) + 0{,}2\, U(D)\big)$.

---

## 2. Trajectoires, politiques et récompenses à long terme

Une **trajectoire** est une séquence $\tau = (s_0, a_0, s_1, a_1, s_2, \dots)$.
- **Horizon fini ($H$ pas) :** $R(\tau) = \sum_{t=0}^{H-1} r_{t+1}$ (éventuellement $+ U_0(s_H)$).
- **Horizon infini escompté ($\gamma \in [0, 1[$) :**
  $$R(\tau) = \sum_{t=0}^{+\infty} \gamma^t \, r_{t+1}$$

### Boîte à outils de calcul (indispensable en examen)
- **Série géométrique infinie ($|\gamma| < 1$) :** $\displaystyle \sum_{i=0}^{+\infty} \gamma^i = \frac{1}{1 - \gamma}$.
- **Série géométrique finie ($k$ termes, de $i=0$ à $k-1$) :** $\displaystyle \sum_{i=0}^{k-1} \gamma^i = \frac{1 - \gamma^k}{1 - \gamma}$.
- **Rôle de $\gamma$ :**
  - Assure la convergence de la somme infinie (si $|r| \le R_{\max}$, alors $|R(\tau)| \le \frac{R_{\max}}{1 - \gamma}$).
  - $\gamma = 0$ : agent **myope** (ne maximise que la récompense immédiate $r(s, a)$).
  - $\gamma \to 1$ : agent **prévoyant** (accorde presque autant d'importance aux récompenses lointaines qu'immédiates).
- **Décalage constant des récompenses ($+C$) :** Si l'on ajoute une constante $C$ à toutes les récompenses immédiates d'un MDP à horizon infini, toutes les récompenses à long terme augmentent de $\displaystyle \frac{C}{1 - \gamma}$. **La politique optimale ne change pas.**
  *(Attention : en cas d'états terminaux absorbants avec récompense $0$, ajouter $C$ uniquement aux états non terminaux change en revanche la politique optimale, car cela incite à rester plus longtemps si $C>0$ ou à sortir plus vite si $C<0$ !)*

### Méthodes d'examen : calculer les récompenses à long terme

La règle de base (forme récursive) est toujours :
$$U(s) = r_{\text{immédiate}} + \gamma \cdot U(s_{\text{suivant}})$$
*(La 1ère récompense a $\gamma^0 = 1$, la 2ème a $\gamma^1$, la $n$-ième a $\gamma^{n-1}$.)*

Selon la structure du problème, utiliser l'une des **4 méthodes** suivantes :

1. **Trajectoire finie (on atteint un état terminal en $k$ pas) :**
   - Additionner directement : $U = r_1 + \gamma r_2 + \dots + \gamma^{k-1} r_k$.
   - Si les $k-1$ premiers pas coûtent tous $c$ et que le $k$-ième pas (arrivée) rapporte $R_{\text{but}}$ :
     $$U = c \cdot \frac{1 - \gamma^{k-1}}{1 - \gamma} + \gamma^{k-1}\, R_{\text{but}}$$
   - **Astuce grille avec $\gamma = 1$ (type TD Taxi Q6.3) :** remplir la grille **à rebours** depuis la case but ! Sur la case but : valeur $= R_{\text{but}}$ (ex. $+20$) ; puis sur chaque case voisine accessible (sans traverser de mur), retirer le coût d'un déplacement (ex. $-1$ par pas minimal jusqu'au but).

2. **Boucle infinie à récompense constante $c$ (ex. agent bloqué par le vent) :**
   $$U = c + c\gamma + c\gamma^2 + \dots = \frac{c}{1 - \gamma}$$

3. **Cycle déterministe de longueur $L$ ($s_0 \xrightarrow{r_1} s_1 \xrightarrow{r_2} \dots \xrightarrow{r_L} s_0$) :**
   - **Méthode par substitution :** écrire $U(s_i) = r_{i+1} + \gamma\, U(s_{i+1})$ pour chaque état, puis substituer jusqu'à revenir à $U(s_0)$.
   - **Formule raccourcie (pratique pour vérifier) :**
     $$U(s_0) = \frac{r_1 + \gamma r_2 + \dots + \gamma^{L-1} r_L}{1 - \gamma^L}$$
   - Une fois $U(s_0)$ calculé, remonter les équations à l'envers ($s_{L-1}$, puis $s_{L-2}$, ...) et vérifier que $U(s_0) = r_1 + \gamma\, U(s_1)$.

4. **Environnement stochastique (politique $\pi$ fixée) :**
   - Écrire l'équation de Bellman pour chaque état :
     $$U^\pi(s) = r(s, \pi(s)) + \gamma \sum_{s' \in S} P(s' \mid s, \pi(s))\, U^\pi(s')$$
   - Résoudre le système linéaire de $|S|$ équations à $|S|$ inconnues (par substitution ou pivot).

### Politiques
Une **politique** $\pi$ indique quelle action choisir :
- **Horizon fini :** la politique optimale $\pi_k(s)$ **dépend du nombre de pas restants $k$** (non stationnaire).
- **Horizon infini escompté :** il existe toujours une politique optimale **stationnaire et déterministe** $\pi^* : S \to A$.

---

## 3. Résolution à horizon fini : Programmation dynamique rétrograde

On note $U_k(s)$ l'utilité espérée maximale lorsqu'il reste **$k$ étapes** depuis $s$ :
1. **Initialisation ($k = 0$) :** $U_0(s) = 0$ (ou utilité terminale donnée par l'énoncé).
2. **Récurrence (pour $k = 1, 2, \dots, H$) :**
   $$Q_k(s, a) = \sum_{s' \in S} P(s' \mid s, a) \Big[ r(s, a, s') + U_{k-1}(s') \Big]$$
   $$U_k(s) = \max_{a \in A} Q_k(s, a), \qquad \pi_k(s) = \arg\max_{a \in A} Q_k(s, a)$$
*(Si l'énoncé utilise un escompte $\gamma$ en horizon fini, on remplace $U_{k-1}(s')$ par $\gamma\, U_{k-1}(s')$.)*

---

## 4. Équations de Bellman (Horizon infini)

On note $U^\pi(s)$ (aussi noté $V^\pi(s)$ ou $R(\pi, s)$ dans les TDs) l'espérance de récompense cumulée escomptée en partant de $s$ et en suivant la politique stationnaire $\pi$.

### 4.1 Équation de Bellman pour une politique fixée $\pi$
Pour tout $s \in S$ :
$$U^\pi(s) = \sum_{s' \in S} P(s' \mid s, \pi(s)) \Big[ r(s, \pi(s), s') + \gamma\, U^\pi(s') \Big]$$
Si la récompense dépend uniquement de $(s, a)$ :
$$U^\pi(s) = r(s, \pi(s)) + \gamma \sum_{s' \in S} P(s' \mid s, \pi(s))\, U^\pi(s')$$
C'est un **système linéaire de $|S|$ équations à $|S|$ inconnues** qui admet une **solution unique** (car $\gamma < 1$).

#### Comment lire et comprendre cette équation (en français simple)
L'équation de Bellman découpe la valeur à long terme en **deux morceaux** :
$$\underbrace{U^\pi(s)}_{\substack{\text{ce que vaut} \\ \text{l'état } s \text{ au total}}} = \underbrace{r(s, \pi(s))}_{\substack{\text{ce que je gagne} \\ \text{tout de suite}}} + \underbrace{\gamma}_{\substack{\text{facteur} \\ \text{d'escompte}}} \times \underbrace{\sum_{s' \in S} P(s' \mid s, \pi(s))\, U^\pi(s')}_{\substack{\text{moyenne pondérée de ce que vaudra} \\ \text{l'état suivant } s' \text{ au tour d'après}}}$$

- **Cas déterministe (une seule flèche sortante depuis $s$, ex. TD Q7.3) :** un unique état suivant $s_{\text{suiv}}$ a probabilité $1$ (et $0$ pour les autres), donc la somme $\sum$ disparaît :
  $$U^\pi(s) = r(s, \pi(s)) + \gamma\, U^\pi(s_{\text{suiv}})$$
- **Cas stochastique (plusieurs flèches possibles, ex. TD Q7.4) :** la somme $\sum$ garde uniquement les états atteignables (ceux avec $P > 0$), pondérés par leurs probabilités. Exemple si $E$ mène à $B$ ($0{,}25$) ou $F$ ($0{,}75$) avec récompense $0$ :
  $$U^\pi(E) = 0 + \gamma\Big(0{,}25\, U^\pi(B) + 0{,}75\, U^\pi(F)\Big)$$

### 4.2 Équations d'optimalité de Bellman
La fonction de valeur optimale $U^*(s) = \max_\pi U^\pi(s)$ et la fonction de valeur d'action optimale $Q^*(s, a)$ vérifient :
$$Q^*(s, a) = \sum_{s' \in S} P(s' \mid s, a) \Big[ r(s, a, s') + \gamma\, U^*(s') \Big]$$
$$U^*(s) = \max_{a \in A} Q^*(s, a), \qquad \pi^*(s) = \arg\max_{a \in A} Q^*(s, a)$$

- **Lecture intuitive de $Q^*(s, a)$ et $U^*(s)$ :**
  - **$Q^*(s, a)$** = valeur totale si je force l'action **$a$** maintenant dans l'état $s$, puis que je joue **de façon optimale** ensuite.
  - **$U^*(s)$** = valeur du **meilleur** choix possible en $s$ (le $\max$ sur toutes les actions $a$).
  - **$\pi^*(s)$** = l'action $a$ qui atteint ce maximum ($\arg\max$).
- **État terminal / absorbant :** si $s_{\text{term}}$ termine l'épisode (ou boucle sur lui-même avec récompense $0$), alors $U(s_{\text{term}}) = 0$ (sauf valeur fixe précisée par l'énoncé).

---

## 5. Algorithmes de résolution (Modèle connu)

### 5.1 Policy Evaluation (Évaluation d'une politique $\pi$ fixée)
- **Exacte (à la main sur petits MDP) :** résoudre directement le système linéaire des équations de Bellman pour $\pi$.
- **Itérative :** initialiser $U_0(s) = 0$, puis répéter jusqu'à $\Delta = \max_s |U_{k+1}(s) - U_k(s)| < \varepsilon$ :
  $$U_{k+1}(s) \leftarrow \sum_{s' \in S} P(s' \mid s, \pi(s)) \Big[ r(s, \pi(s), s') + \gamma\, U_k(s') \Big]$$

### 5.2 Policy Iteration (Itération sur la politique)
1. **Initialisation :** choisir une politique initiale $\pi_0$ arbitraire.
2. **Boucle ($k = 0, 1, \dots$) :**
   - **Évaluation (*Policy Evaluation*) :** calculer $U^{\pi_k}(s)$ pour tout $s \in S$.
   - **Amélioration (*Policy Improvement*) :** pour tout $s \in S$,
     $$\pi_{k+1}(s) \leftarrow \arg\max_{a \in A} \sum_{s' \in S} P(s' \mid s, a) \Big[ r(s, a, s') + \gamma\, U^{\pi_k}(s') \Big]$$
3. **Critère d'arrêt :** lorsque $\forall s \in S,\; \pi_{k+1}(s) = \pi_k(s)$.
   - *Garantie :* $U^{\pi_{k+1}}(s) \ge U^{\pi_k}(s)$ pour tout $s$, et convergence **exacte en un nombre fini d'itérations** (car le nombre de politiques $|A|^{|S|}$ est fini).

### 5.3 Value Iteration (Itération sur la valeur)
1. **Initialisation :** $U_0(s) = 0$ pour tout $s \in S$.
2. **Boucle ($k = 0, 1, \dots$) :** mettre à jour tous les états :
   $$U_{k+1}(s) \leftarrow \max_{a \in A} \sum_{s' \in S} P(s' \mid s, a) \Big[ r(s, a, s') + \gamma\, U_k(s') \Big]$$
   et calculer $\Delta_{k+1} = \max_{s \in S} |U_{k+1}(s) - U_k(s)|$.
3. **Critère d'arrêt :** lorsque $\Delta_{k+1} \le \varepsilon \frac{1 - \gamma}{\gamma}$ (ce qui garantit $\|U_{k+1} - U^*\|_\infty \le \varepsilon$) ou stabilisation des valeurs.
4. **Extraction de la politique (à la fin uniquement) :**
   $$\pi^*(s) = \arg\max_{a \in A} \sum_{s' \in S} P(s' \mid s, a) \Big[ r(s, a, s') + \gamma\, U(s') \Big]$$

### 5.4 Comparaison Policy Iteration vs Value Iteration (Question de cours incontournable !)

| Critère | Policy Iteration | Value Iteration |
| :--- | :--- | :--- |
| **Initialisation** | Politique initiale $\pi_0$ (donnée ou aléatoire) | Fonction de valeur $U_0(s) = 0$ (pas de politique initiale) |
| **Politique explicite** | Maintenue et améliorée à chaque itération | Jamais explicitée pendant la boucle (extraite uniquement à la fin) |
| **Appel à *Policy Evaluation*** | **Oui**, à chaque itération (coûteux par itération) | **Non**, applique directement l'opérateur $\max_a$ de Bellman |
| **Condition d'arrêt** | La politique $\pi$ ne change plus ($\pi_{k+1} = \pi_k$) | Les valeurs $U(s)$ varient de moins d'un seuil ($\Delta \le \text{seuil}$) |
| **Convergence** | Exacte en un nombre fini (souvent faible) d'itérations | Asymptotique (plus d'itérations, mais chacune est rapide) |

### 5.5 Tuto d'examen : comment trouver et rédiger la politique optimale $\pi^*$

#### A. Choisir la bonne méthode en 3 secondes
1. **Seulement 2 ou 3 politiques candidates** *(ex. TD Q7.4 où un seul état a un choix)* $\implies$ **Comparaison directe** :
   - Évaluer chaque politique candidate avec les équations de Bellman (rappel algèbre : $x = A + Bx \implies x = \frac{A}{1 - B}$).
   - Garder celle qui maximise $U^\pi(s)$ (et se rappeler qu'un détour inutile avec récompense $0$ est toujours sous-optimal dès que $\gamma < 1$ et que les récompenses futures sont positives).
2. **Valeurs optimales $U^*(s)$ déjà connues** *(ex. grille remplie par vagues comme le Taxi Q6.3)* $\implies$ **Extraction gloutonne** :
   - Pour chaque état $s$, choisir l'action $\pi^*(s) = \arg\max_a \big(r(s, a) + \gamma \sum_{s'} P(s' \mid s, a)\, U^*(s')\big)$.
   - Sur une grille déterministe à coût uniforme $-1$, il suffit de **pointer vers la case voisine de plus grande valeur**.
3. **Horizon fini ($H$ étapes)** $\implies$ **Programmation dynamique rétrograde** : remonter de $k = 0$ à $H$ en notant $\pi_k(s) = \arg\max_a Q_k(s, a)$ à chaque niveau.
4. **Horizon infini général (plusieurs états avec choix)** :
   - **Policy Iteration** (idéal à la main : évaluer $\pi_0$, améliorer en $\pi_1$, s'arrêter dès que $\pi_{k+1} = \pi_k$).
   - **Value Iteration** (si demandé ou pour $k$ itérations : calculer $U_1, U_2, \dots, U_k$ puis extraire $\pi^*$ par $\arg\max_a$).

#### B. Comment rédiger proprement $\pi^*$ sur sa copie
- **En horizon infini (politique stationnaire) :** associer **une action à chaque état non terminal**, au choix par :
  - *Tableau :* `| État s | H | M | V |` / `| π*(s) | L | L | R |`
  - *Liste d'égalités :* $\pi^*(H) = L,\; \pi^*(M) = L,\; \pi^*(V) = R$
  - *Flèches sur grille :* $\uparrow, \downarrow, \leftarrow, \rightarrow$ dans chaque case (pour un labyrinthe).
- **En horizon fini :** préciser l'étape restante $k$ (tableau à double entrée avec $\pi_1(s), \pi_2(s), \dots$).
- **Pièges à éviter :** ne jamais oublier un état non terminal ; ne pas confondre **politique** (plan complet pour tous les états) et **trajectoire** (une seule séquence $(s_0, a_0, s_1, \dots)$).

---

## 6. Apprentissage par renforcement (Modèle inconnu) : Bandits & Q-Learning

Lorsque $P(s' \mid s, a)$ et $r(s, a)$ sont **inconnus**, l'agent apprend directement par **interactions** avec l'environnement, en gérant le **compromis exploration / exploitation**.

### 6.1 Problème des bandits manchots ($K$ actions, 1 seul état)
On estime la récompense moyenne de l'action $k$ après $t$ essais par :
$$Q_t(k) = \frac{1}{N_t(k)} \sum_{i=1}^{t} R_i(k)$$
où $N_t(k)$ est le nombre de fois où l'action $k$ a été jouée.

- **Mise à jour incrémentale (démonstration classique de TD !) :**
  Si on joue $k$ à l'étape $t+1$ et qu'on observe $R_{t+1}$, alors $N_{t+1}(k) = N_t(k) + 1$ et :
  $$Q_{t+1}(k) = \frac{N_t(k)\, Q_t(k) + R_{t+1}}{N_{t+1}(k)} = \frac{N_{t+1}(k) - 1}{N_{t+1}(k)}\, Q_t(k) + \frac{1}{N_{t+1}(k)}\, R_{t+1} = (1 - \alpha)\, Q_t(k) + \alpha\, R_{t+1}$$
  avec $\alpha = \frac{1}{N_{t+1}(k)}$.

- **Stratégie $\varepsilon$-gourmande ($\varepsilon$-greedy) :**
  - Probabilité $1 - \varepsilon$ : **exploitation** ($\arg\max_k Q_t(k)$).
  - Probabilité $\varepsilon$ : **exploration uniforme** parmi les $K$ actions (prob. $\varepsilon / K$ pour chaque action, *y compris* la meilleure !).
  - *Récompense moyenne asymptotique* (si $Q_t(k) \to E_k$ et $k^* = \arg\max_k E_k$) :
    $$E_{\text{moy}} = \left(1 - \varepsilon + \frac{\varepsilon}{K}\right) E_{k^*} + \sum_{k \neq k^*} \frac{\varepsilon}{K}\, E_k$$

- **Stratégie UCB (Upper Confidence Bound) :**
  $$A_{t+1} = \arg\max_{k} \left( Q_t(k) + c \sqrt{\frac{2 \ln t}{N_t(k)}} \right)$$
  - Si $c = 0 \implies$ stratégie **purement gloutonne**.
  - Terme $\frac{1}{N_t(k)}$ : favorise les actions **peu essayées** (incertitude forte).
  - Terme $\ln t$ : empêche le bonus d'exploration de disparaître trop vite, mais comme $\frac{\ln t}{N_t(k)} \to 0$, le bonus décroît progressivement et l'agent **exploite de plus en plus**.

### 6.2 Q-Learning (Apprentissage sur MDP à modèle inconnu)
À chaque transition observée $(s_t, a_t, r_{t+1}, s_{t+1})$, on met à jour la table $Q(s, a)$ :
$$Q(s_t, a_t) \leftarrow (1 - \alpha)\, Q(s_t, a_t) + \alpha \Big( r_{t+1} + \gamma \max_{a' \in A} Q(s_{t+1}, a') \Big)$$
où $\alpha \in ]0, 1]$ est le **taux d'apprentissage** (*learning rate*).

- **Cas déterministe :** $\alpha = 1$ fonctionne (`Q(s, a) <- r + gamma max Q(s', a')`).
- **Cas stochastique (piège classique de TD !) :** si $\alpha = 1$, chaque nouvelle transition **écrase complètement** la valeur précédente de $Q(s, a)$ (oubli des autres issues possibles !). Il faut donc **$\alpha < 1$** (idéalement décroissant, ex. $\alpha_t \to 0$ avec $\sum \alpha_t = \infty$ et $\sum \alpha_t^2 < \infty$) pour moyenner sur les transitions stochastiques.
- **Q-Learning (off-policy) vs SARSA (on-policy) :**
  - **Q-Learning** utilise $\max_{a'} Q(s_{t+1}, a')$ : il apprend directement $Q^*$ même si la politique suivie explore ($\varepsilon$-gourmande).
  - **SARSA** utilise $Q(s_{t+1}, a_{t+1})$ où $a_{t+1}$ est l'action *effectivement* choisie ensuite : il apprend la valeur de la politique d'exploration suivie.

### 6.3 Ouvertures vues en fin de cours
- **POMDP (Partially Observable MDP) :** l'état $s_t$ n'est pas directement observable ; l'agent reçoit une observation $o_t$ via $O(o_t \mid s_t, a_{t-1})$ et raisonne sur une distribution de croyance (*belief state*).
- **MDP non-probabilistes :** remplacer l'utilité espérée par une utilité **possibiliste** ($U_{\text{opt}}$ ou $U_{\text{pess}}$) reste résoluble par programmation dynamique, tandis qu'une **intégrale de Choquet / probabilités imprécises** casse en général le principe d'optimalité de Bellman (complexité accrue).
