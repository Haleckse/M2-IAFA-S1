# Cahier d'exercices — Processus de Décision Markoviens (MDP) & Apprentissage par renforcement

> **Mode d'emploi :** Traite chaque exercice sur papier (en gardant les fractions ou $2$ décimales) sans regarder les solutions. Toutes les **Corrections** détaillées sont regroupées en bas de page.

---

## Exercice 1 — Modélisation d'un MDP et espace d'états (type annale)

### Partie A — Modélisation d'un drone de livraison
Un drone de livraison évolue entre 3 états de batterie : **$H$ (Haute)**, **$M$ (Moyenne)** et **$V$ (Vide)**. À chaque pas de temps, il peut choisir entre deux actions :
- **$L$ (Livrer un colis)** :
  - Depuis $H$ : rapporte $+10$ ; reste en $H$ avec prob. $0{,}2$, passe en $M$ avec prob. $0{,}7$, passe en $V$ avec prob. $0{,}1$.
  - Depuis $M$ : rapporte $+10$ ; reste en $M$ avec prob. $0{,}3$, passe en $V$ avec prob. $0{,}7$.
  - Depuis $V$ : échoue (récompense $-20$) et reste en $V$ avec prob. $1$.
- **$R$ (Recharger à la base)** :
  - Quel que soit l'état ($H, M$ ou $V$), coûte $-2$ et ramène toujours le drone en $H$ avec prob. $1$.

1. Formaliser ce problème sous forme de MDP $(S, A, P, r, \gamma)$ en donnant explicitement les **deux matrices de transition** $T_L$ et $T_R$ et la table des récompenses $r(s, a)$. Vérifier que chaque ligne somme à $1$.
2. Proposer intuitivement une politique $\pi$ qui semble raisonnable pour maximiser l'utilité espérée à long terme.

### Partie B — Cardinalité d'un espace d'états (style TD Taxi)
Un robot livreur évolue dans un entrepôt représenté par une grille $4 \times 4$ ($16$ cases). Au début d'un épisode, un colis attend sur l'un des $3$ quais de chargement ($Q_1, Q_2, Q_3$) et doit être livré sur l'un des $2$ quais d'expédition ($E_1, E_2$). Le robot peut transporter au plus un colis à la fois.
Pour modéliser ce problème par un MDP respectant l'hypothèse de Markov, combien d'états faut-il au minimum ? Justifier.

---

## Exercice 2 — Récompenses à long terme, cycles et décalage constant

1. On considère un processus déterministe cyclique à 3 états :
   $$A \xrightarrow{r = 4} B \xrightarrow{r = -1} C \xrightarrow{r = 2} A \to \dots$$
   Avec un facteur d'escompte $\gamma = 0{,}8$, calculer les récompenses à long terme $U(A)$, $U(B)$ et $U(C)$.
2. Un agent se déplace sur une grille et subit une récompense de $-1$ à chaque pas, sauf lorsqu'il atteint la case cible (récompense $+100$ puis fin de l'épisode).
   - S'il atteint la cible au bout de $6$ déplacements (soit $5$ pas à $-1$, puis le 6ème pas à $+100$), exprimer sa récompense cumulée en fonction de $\gamma$, puis calculer sa valeur pour $\gamma = 0{,}9$.
   - Si à cause du vent il se retrouve piégé dans une boucle infinie sans jamais atteindre la cible (récompense $-1$ indéfiniment), quelle est sa récompense cumulée pour $\gamma = 0{,}9$ ?
3. Démontrer que si l'on ajoute une constante $C$ à toutes les récompenses immédiates d'un MDP à horizon infini escompté ($\gamma \in [0, 1[$), toutes les utilités à long terme augmentent de $\frac{C}{1 - \gamma}$ et la politique optimale reste inchangée.

---

## Exercice 3 — MDP à horizon fini (Programmation dynamique rétrograde)

Un robot nettoyeur peut être dans deux états : **$P$ (Propre)** ou **$S$ (Sale)**, avec deux actions :
- **$N$ (Nettoyer)** : coût $-2$. De $S$, passe en $P$ avec prob. $0{,}8$ et reste en $S$ avec prob. $0{,}2$. De $P$, reste en $P$ avec prob. $1$.
- **$R$ (Se reposer)** : récompense $0$. De $P$, reste en $P$ avec prob. $0{,}7$ et passe en $S$ avec prob. $0{,}3$. De $S$, reste en $S$ avec prob. $1$.

On travaille à **horizon fini $H = 2$** (sans escompte : $\gamma = 1$), avec les utilités terminales $U_0(P) = 10$ et $U_0(S) = 0$.

1. Calculer $U_1(P), U_1(S)$ et la politique optimale $\pi_1$ lorsqu'il reste $1$ pas.
2. Calculer $U_2(P), U_2(S)$ et la politique optimale $\pi_2$ lorsqu'il reste $2$ pas.
3. Pourquoi la politique optimale n'est-elle pas stationnaire ici ?

---

## Exercice 4 — Équations de Bellman et Policy Iteration complet

Un serveur peut être dans deux états : **$B$ (Bon état)** ou **$D$ (Dégradé)**. À horizon infini avec $\gamma = 0{,}5$, l'administrateur choisit entre deux actions :
- **$C$ (Continuer)** :
  - De $B$ : récompense $+4$, passe en $B$ (prob. $0{,}5$) ou en $D$ (prob. $0{,}5$).
  - De $D$ : récompense $0$, reste en $D$ (prob. $1$).
- **$M$ (Maintenir)** :
  - De $B$ : récompense $+2$, reste en $B$ (prob. $1$).
  - De $D$ : récompense $-1$, passe en $B$ (prob. $0{,}8$) ou reste en $D$ (prob. $0{,}2$).

Appliquer l'algorithme **Policy Iteration** à partir de la politique initiale $\pi_0(B) = C,\; \pi_0(D) = C$ :
1. **Itération 0 :** Évaluer $\pi_0$ (système linéaire de Bellman), puis calculer la politique améliorée $\pi_1$.
2. **Itération 1 :** Évaluer $\pi_1$ (résoudre le système linéaire), puis calculer $\pi_2$.
3. Conclure sur la politique optimale $\pi^*$ et les valeurs optimales $U^*(B), U^*(D)$.

---

## Exercice 5 — Value Iteration à la main

On reprend exactement le MDP de l'**Exercice 4** ($S = \{B, D\}$, $A = \{C, M\}$, $\gamma = 0{,}5$) en initialisant $U_0(B) = 0$ et $U_0(D) = 0$.

1. Effectuer **3 itérations** de **Value Iteration** ($k = 1, 2, 3$) en détaillant $Q_k(s, a)$, $U_k(s)$ et $\Delta_k = \max_s |U_k(s) - U_{k-1}(s)|$.
2. Extraire la politique $\pi_3$ à l'issue de la 3ème itération. Est-elle déjà égale à $\pi^*$ ?
3. Sachant que le critère d'arrêt garantit $\|U_k - U^*\|_\infty \le \frac{\gamma}{1 - \gamma} \Delta_k$, quelle borne supérieure d'erreur obtient-on après la 3ème itération ? Vérifier avec les valeurs exactes $U^*$ trouvées à l'Exercice 4.

---

## Exercice 6 — Apprentissage par renforcement : Bandits & Q-Learning

### Partie A — Bandits manchots ($\varepsilon$-gourmand, démonstration de $Q$, UCB)
On dispose de $3$ machines à sous d'espérances réelles $E_1 = 1{,}2$, $E_2 = 0{,}3$ et $E_3 = -0{,}6$.
1. On applique une stratégie **$\varepsilon$-gourmande** avec $\varepsilon = 0{,}15$. En supposant que $Q_t(\text{mach}_k) \to E_k$, vers quelle récompense moyenne par coup converge-t-on ?
2. Démontrer que lorsqu'on joue la machine $k$ à l'itération $t+1$ et qu'on observe $R_{t+1}$, la moyenne empirique vérifie :
   $$Q_{t+1}(\text{mach}_k) = (1 - \alpha)\, Q_t(\text{mach}_k) + \alpha\, R_{t+1} \qquad \text{avec } \alpha = \frac{1}{N_{t+1}(\text{mach}_k)}$$
3. À l'instant $t = 20$ ($\ln 20 \approx 3$), on utilise **UCB** avec $c = 1$ :
   $$\text{Score}(k) = Q_t(\text{mach}_k) + c\sqrt{\frac{2 \ln t}{N_t(\text{mach}_k)}}$$
   On a $Q_{20} = (1{,}1,\; 0{,}4,\; 0{,}8)$ et $N_{20} = (15,\; 4,\; 1)$. Quelle machine choisit UCB ? Quel est le rôle de chacun des termes $c$, $1/N_t$ et $\ln t$ ?

### Partie B — Exécution de Q-Learning à la main (style TD)
On considère un graphe à 4 états $S = \{A, B, C, D\}$ avec les transitions dirigées possibles suivantes (et leurs récompenses) :
- $A \to B$ ($r = 0$)
- $B \to C$ ($r = 10$) et $B \to D$ ($r = 0$)
- $C \to D$ ($r = 0$)
- $D \to A$ ($r = 50$)

On exécute **Q-Learning** avec $\alpha = 1$, $\gamma = 0{,}9$, et toutes les valeurs $Q(s, a)$ initialisées à $0$.
1. L'agent observe la séquence d'états : $A \to B \to C \to D \to A \to B \to C \to D$. Construire le tableau d'évolution des valeurs $Q$ après chaque transition.
2. Si l'action depuis $D$ devenait **stochastique** (menant tantôt vers $A$ avec $r = 50$, tantôt vers $B$ avec $r = 0$), quel problème poserait le choix $\alpha = 1$ ? Comment y remédier ?

---

## Exercice 7 — Questions de cours (type annale)

1. Qu'est-ce qui caractérise un **MDP déterministe** ?
2. Citer **trois différences** entre les algorithmes **Value Iteration** et **Policy Iteration**.
3. Quelle est la différence principale entre **Q-Learning** (*off-policy*) et **SARSA** (*on-policy*) ?
4. Quelle est la différence entre un **MDP** et un **POMDP** ?

---

# Corrections

## Correction — Exercice 1 — Modélisation d'un MDP et espace d'états

### Partie A — Drone de livraison
1. **Formalisme :**
   - $S = \{H, M, V\}$ ; $A = \{L, R\}$ ; $\gamma \in [0, 1[$ (par ex. $\gamma = 0{,}9$).
   - **Matrices de transition** (lignes = état de départ $s$, colonnes = état d'arrivée $s'$) :

   $$T_L = \begin{pmatrix} 0{,}2 & 0{,}7 & 0{,}1 \\ 0 & 0{,}3 & 0{,}7 \\ 0 & 0 & 1 \end{pmatrix} \qquad T_R = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \\ 1 & 0 & 0 \end{pmatrix}$$
   *(Vérification : $0{,}2+0{,}7+0{,}1=1$, $0+0{,}3+0{,}7=1$, $0+0+1=1$ ; chaque ligne de $T_R$ vaut $1$.)*

   - **Table des récompenses $r(s, a)$ :**
     - $r(H, L) = +10$, $r(M, L) = +10$, $r(V, L) = -20$.
     - $r(H, R) = r(M, R) = r(V, R) = -2$.

2. **Politique plausible :** $\pi(H) = L$, $\pi(M) = L$ (ou $R$ si $\gamma$ est très proche de $1$ pour éviter la pénalité en $V$), et impérativement $\pi(V) = R$ (pour sortir de l'état Vide pénalisant à $-20$).

### Partie B — Cardinalité d'états (Entrepôt $4 \times 4$)
Pour respecter l'hypothèse de Markov, l'état doit contenir :
- la position du robot sur la grille : **$16$** positions possibles,
- la situation du colis : sur l'un des $3$ quais de chargement **ou** transporté par le robot $\implies 3 + 1 = \mathbf{4}$ positions possibles,
- le quai d'expédition de destination : **$2$** destinations possibles.
Nombre minimal d'états : **$16 \times 4 \times 2 = 128$ états**. *(Si on ajoute un état absorbant « livré », on obtient $129$ états.)*

---

## Correction — Exercice 2 — Récompenses à long terme, cycles et décalage constant

1. **Cycle $A \xrightarrow{4} B \xrightarrow{-1} C \xrightarrow{2} A$ avec $\gamma = 0{,}8$ :**
   - $U(A) = 4 + 0{,}8\, U(B)$
   - $U(B) = -1 + 0{,}8\, U(C)$
   - $U(C) = 2 + 0{,}8\, U(A)$

   En substituant :
   $$U(A) = 4 + 0{,}8\big(-1 + 0{,}8(2 + 0{,}8\, U(A))\big) = 4 - 0{,}8 + 1{,}28 + 0{,}512\, U(A)$$
   $$0{,}488\, U(A) = 4{,}48 \implies U(A) = \frac{4{,}48}{0{,}488} = \frac{560}{61} \approx \mathbf{9{,}18}$$
   $$U(C) = 2 + 0{,}8 \times \frac{560}{61} = \frac{570}{61} \approx \mathbf{9{,}34}, \qquad U(B) = -1 + 0{,}8 \times \frac{570}{61} = \frac{395}{61} \approx \mathbf{6{,}48}$$

2. **Grille avec cible et boucle infinie ($\gamma = 0{,}9$) :**
   - **6 déplacements ($5$ pas à $-1$ aux temps $t=0,\dots,4$, puis $+100$ à $t=5$) :**
     $$R = -\sum_{i=0}^{4} \gamma^i + 100\,\gamma^5 = -\frac{1 - \gamma^5}{1 - \gamma} + 100\,\gamma^5$$
     Pour $\gamma = 0{,}9$ ($\gamma^5 = 0{,}59049$) :
     $$R = -\frac{1 - 0{,}59049}{0{,}1} + 59{,}049 = -4{,}0951 + 59{,}049 = \mathbf{54{,}9539}$$
   - **Boucle infinie à $-1$ :**
     $$R_{\text{boucle}} = -\sum_{i=0}^{+\infty} \gamma^i = -\frac{1}{1 - \gamma} = -\frac{1}{0{,}1} = \mathbf{-10}$$

3. **Décalage constant $+C$ :**
   Pour toute trajectoire $\tau$ générée par une politique $\pi$ :
   $$R'(\tau) = \sum_{t=0}^{+\infty} \gamma^t (r_{t+1} + C) = \sum_{t=0}^{+\infty} \gamma^t r_{t+1} + C \sum_{t=0}^{+\infty} \gamma^t = R(\tau) + \frac{C}{1 - \gamma}$$
   Par linéarité de l'espérance, pour toute politique $\pi$ et tout état $s$, $U'^{\pi}(s) = U^{\pi}(s) + \frac{C}{1 - \gamma}$. Comme toutes les politiques subissent la **même translation constante**, $\arg\max_\pi U'^\pi(s) = \arg\max_\pi U^\pi(s)$ : **la politique optimale est inchangée**.

---

## Correction — Exercice 3 — MDP à horizon fini

Formule : $U_k(s) = \max_{a \in \{N, R\}} \left( r(s, a) + \sum_{s'} P(s' \mid s, a)\, U_{k-1}(s') \right)$.

1. **Étape $k = 1$ (avec $U_0(P) = 10,\; U_0(S) = 0$) :**
   - En $P$ : $Q_1(P, N) = -2 + 1(10) = 8$ ; $Q_1(P, R) = 0 + 0{,}7(10) + 0{,}3(0) = 7 \implies \mathbf{U_1(P) = 8,\; \pi_1(P) = N}$.
   - En $S$ : $Q_1(S, N) = -2 + 0{,}8(10) + 0{,}2(0) = 6$ ; $Q_1(S, R) = 0 + 1(0) = 0 \implies \mathbf{U_1(S) = 6,\; \pi_1(S) = N}$.

2. **Étape $k = 2$ (avec $U_1(P) = 8,\; U_1(S) = 6$) :**
   - En $P$ : $Q_2(P, N) = -2 + 1(8) = 6$ ; $Q_2(P, R) = 0 + 0{,}7(8) + 0{,}3(6) = 5{,}6 + 1{,}8 = 7{,}4 \implies \mathbf{U_2(P) = 7{,}4,\; \pi_2(P) = R}$.
   - En $S$ : $Q_2(S, N) = -2 + 0{,}8(8) + 0{,}2(6) = -2 + 6{,}4 + 1{,}2 = 5{,}6$ ; $Q_2(S, R) = 0 + 1(6) = 6 \implies \mathbf{U_2(S) = 6,\; \pi_2(S) = R}$.

3. **Non-stationnarité :** En horizon fini, l'action optimale dépend du nombre d'étapes restantes $k$ : à $k=2$, le robot préfère économiser le coût de nettoyage en se reposant car il lui restera encore un coup pour nettoyer juste avant l'évaluation terminale ($k=1$).

---

## Correction — Exercice 4 — Équations de Bellman et Policy Iteration complet

1. **Itération 0 — Évaluation de $\pi_0 = (C, C)$ :**
   - $U^{\pi_0}(D) = 0 + 0{,}5\, U^{\pi_0}(D) \implies \mathbf{U^{\pi_0}(D) = 0}$.
   - $U^{\pi_0}(B) = 4 + 0{,}5\big(0{,}5\, U^{\pi_0}(B) + 0{,}5\, U^{\pi_0}(D)\big) = 4 + 0{,}25\, U^{\pi_0}(B) \implies 0{,}75\, U^{\pi_0}(B) = 4 \implies \mathbf{U^{\pi_0}(B) = \frac{16}{3} \approx 5{,}33}$.

   **Amélioration ($\pi_1$) :**
   - En $B$ :
     - $Q^{\pi_0}(B, C) = \frac{16}{3} \approx 5{,}33$.
     - $Q^{\pi_0}(B, M) = 2 + 0{,}5\left(\frac{16}{3}\right) = \frac{14}{3} \approx 4{,}67$.
     - $\implies \mathbf{\pi_1(B) = C}$.
   - En $D$ :
     - $Q^{\pi_0}(D, C) = 0$.
     - $Q^{\pi_0}(D, M) = -1 + 0{,}5\left(0{,}8 \cdot \frac{16}{3} + 0{,}2 \cdot 0\right) = -1 + \frac{6{,}4}{3} = \frac{17}{15} \approx 1{,}13 > 0$.
     - $\implies \mathbf{\pi_1(D) = M}$.

   Comme $\pi_1 = (C, M) \neq \pi_0$, on continue !

2. **Itération 1 — Évaluation de $\pi_1 = (C, M)$ :**
   Système de Bellman :
   $$\begin{cases} U(B) = 4 + 0{,}25\, U(B) + 0{,}25\, U(D) \\ U(D) = -1 + 0{,}4\, U(B) + 0{,}1\, U(D) \end{cases} \iff \begin{cases} 3\, U(B) - U(D) = 16 \\ 9\, U(D) - 4\, U(B) = -10 \end{cases}$$
   De la première équation, $U(D) = 3\, U(B) - 16$. En substituant dans la seconde :
   $$9(3\, U(B) - 16) - 4\, U(B) = -10 \implies 23\, U(B) = 134 \implies \mathbf{U^{\pi_1}(B) = \frac{134}{23} \approx 5{,}83}$$
   $$\mathbf{U^{\pi_1}(D) = 3\left(\frac{134}{23}\right) - 16 = \frac{34}{23} \approx 1{,}48}$$

   **Amélioration ($\pi_2$) :**
   - En $B$ :
     - $Q^{\pi_1}(B, C) = \frac{134}{23} \approx 5{,}83$.
     - $Q^{\pi_1}(B, M) = 2 + 0{,}5\left(\frac{134}{23}\right) = \frac{113}{23} \approx 4{,}91$.
     - $\implies \mathbf{\pi_2(B) = C}$.
   - En $D$ :
     - $Q^{\pi_1}(D, C) = 0 + 0{,}5\left(\frac{34}{23}\right) = \frac{17}{23} \approx 0{,}74$.
     - $Q^{\pi_1}(D, M) = \frac{34}{23} \approx 1{,}48$.
     - $\implies \mathbf{\pi_2(D) = M}$.

3. **Conclusion :** $\pi_2 = \pi_1 = (C, M)$ : l'algorithme converge ! La politique optimale est **$\pi^*(B) = C,\; \pi^*(D) = M$** avec **$U^*(B) = \frac{134}{23} \approx 5{,}83$** et **$U^*(D) = \frac{34}{23} \approx 1{,}48$**.

---

## Correction — Exercice 5 — Value Iteration à la main

Formules de mise à jour ($\gamma = 0{,}5$) :
- $Q_k(B, C) = 4 + 0{,}25\, U_{k-1}(B) + 0{,}25\, U_{k-1}(D)$
- $Q_k(B, M) = 2 + 0{,}5\, U_{k-1}(B)$
- $Q_k(D, C) = 0{,}5\, U_{k-1}(D)$
- $Q_k(D, M) = -1 + 0{,}4\, U_{k-1}(B) + 0{,}1\, U_{k-1}(D)$

1. **Itérations :**
   - **$k = 1$** ($U_0 = (0, 0)$) :
     - $B$ : $Q_1(B, C) = 4$, $Q_1(B, M) = 2 \implies \mathbf{U_1(B) = 4}$.
     - $D$ : $Q_1(D, C) = 0$, $Q_1(D, M) = -1 \implies \mathbf{U_1(D) = 0}$.
     - $\mathbf{\Delta_1 = \max(|4-0|, |0-0|) = 4}$.

   - **$k = 2$** ($U_1 = (4, 0)$) :
     - $B$ : $Q_2(B, C) = 4 + 0{,}25(4) + 0 = 5$ ; $Q_2(B, M) = 2 + 0{,}5(4) = 4 \implies \mathbf{U_2(B) = 5}$.
     - $D$ : $Q_2(D, C) = 0$ ; $Q_2(D, M) = -1 + 0{,}4(4) + 0 = 0{,}6 \implies \mathbf{U_2(D) = 0{,}6}$.
     - $\mathbf{\Delta_2 = \max(|5-4|, |0{,}6-0|) = 1}$.

   - **$k = 3$** ($U_2 = (5,\; 0{,}6)$) :
     - $B$ : $Q_3(B, C) = 4 + 0{,}25(5) + 0{,}25(0{,}6) = 5{,}40$ ; $Q_3(B, M) = 2 + 0{,}5(5) = 4{,}50 \implies \mathbf{U_3(B) = 5{,}40}$.
     - $D$ : $Q_3(D, C) = 0{,}5(0{,}6) = 0{,}30$ ; $Q_3(D, M) = -1 + 0{,}4(5) + 0{,}1(0{,}6) = 1{,}06 \implies \mathbf{U_3(D) = 1{,}06}$.
     - $\mathbf{\Delta_3 = \max(|5{,}40 - 5|,\; |1{,}06 - 0{,}6|) = \max(0{,}40,\; 0{,}46) = 0{,}46}$.

2. **Politique extraite $\pi_3$ :** $\pi_3(B) = C$ ($5{,}40 > 4{,}50$) et $\pi_3(D) = M$ ($1{,}06 > 0{,}30$). **Oui**, $\pi_3 = \pi^*$ dès la 2ème/3ème itération, même si les valeurs $U_3$ convergent encore asymptotiquement.

3. **Borne d'erreur :** Pour $\gamma = 0{,}5$, $\frac{\gamma}{1 - \gamma} = 1$, donc $\|U_3 - U^*\|_\infty \le 1 \times \Delta_3 = \mathbf{0{,}46}$.
   *Vérification avec Ex 4 :* $|5{,}826 - 5{,}40| = 0{,}426 \le 0{,}46$ et $|1{,}478 - 1{,}06| = 0{,}418 \le 0{,}46$. La borne est bien respectée !

---

## Correction — Exercice 6 — Apprentissage par renforcement : Bandits & Q-Learning

### Partie A — Bandits manchots
1. **$\varepsilon$-gourmand ($\varepsilon = 0{,}15$, $K = 3$) :**
   La meilleure machine est la machine $1$ ($E_1 = 1{,}2$). Elle est choisie avec prob. $(1 - \varepsilon) + \varepsilon/3 = 0{,}85 + 0{,}05 = 0{,}90$, et chacune des deux autres avec prob. $\varepsilon/3 = 0{,}05$ :
   $$E_{\text{moy}} = 1{,}2(0{,}90) + 0{,}3(0{,}05) + (-0{,}6)(0{,}05) = 1{,}08 + 0{,}015 - 0{,}03 = \mathbf{1{,}065}$$

2. **Démonstration de la mise à jour incrémentale :**
   En notant $S_t$ la somme des gains observés sur la machine $k$ jusqu'à $t$, on a $S_t = N_t(k)\, Q_t(k)$, $S_{t+1} = S_t + R_{t+1}$ et $N_{t+1}(k) = N_t(k) + 1$. Donc :
   $$Q_{t+1}(k) = \frac{S_t + R_{t+1}}{N_{t+1}(k)} = \frac{N_t(k)}{N_{t+1}(k)}\, Q_t(k) + \frac{1}{N_{t+1}(k)}\, R_{t+1}$$
   Or $\frac{N_t(k)}{N_{t+1}(k)} = \frac{N_{t+1}(k) - 1}{N_{t+1}(k)} = 1 - \frac{1}{N_{t+1}(k)}$. En posant $\alpha = \frac{1}{N_{t+1}(k)}$, on obtient bien :
   $$Q_{t+1}(k) = (1 - \alpha)\, Q_t(k) + \alpha\, R_{t+1}$$

3. **UCB à $t = 20$ ($2\ln 20 \approx 6$, $c = 1$) :**
   - Machine 1 : $1{,}1 + \sqrt{6/15} = 1{,}1 + \sqrt{0{,}4} \approx 1{,}1 + 0{,}63 = \mathbf{1{,}73}$.
   - Machine 2 : $0{,}4 + \sqrt{6/4} = 0{,}4 + \sqrt{1{,}5} \approx 0{,}4 + 1{,}22 = \mathbf{1{,}62}$.
   - Machine 3 : $0{,}8 + \sqrt{6/1} = 0{,}8 + \sqrt{6} \approx 0{,}8 + 2{,}45 = \mathbf{3{,}25}$.
   $\implies$ **UCB choisit la machine 3** (peu essayée donc fort bonus d'exploration).
   - *Rôle des termes :* $c = 0$ redonne l'algorithme purement glouton ; $1/N_t(k)$ favorise les machines peu jouées ; $\ln t$ ralentit la décroissance du bonus pour éviter d'arrêter trop tôt l'exploration, tout en laissant $\frac{\ln t}{N_t(k)} \to 0$ afin d'exploiter de plus en plus au fil du temps.

### Partie B — Q-Learning à la main ($\alpha = 1,\; \gamma = 0{,}9$)
1. **Règle de mise à jour ($\alpha = 1$) :** $Q(s, a) \leftarrow r + 0{,}9 \max_{a'} Q(s', a')$.

| Étape | Transition ($r$) | Calcul | $Q(A,B)$ | $Q(B,C)$ | $Q(B,D)$ | $Q(C,D)$ | $Q(D,A)$ |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Init | — | — | $0$ | $0$ | $0$ | $0$ | $0$ |
| 1 | $A \to B$ ($0$) | $0 + 0{,}9\max(0, 0) = 0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| 2 | $B \to C$ ($10$) | $10 + 0{,}9(0) = 10$ | $0$ | **$10$** | $0$ | $0$ | $0$ |
| 3 | $C \to D$ ($0$) | $0 + 0{,}9(0) = 0$ | $0$ | $10$ | $0$ | $0$ | $0$ |
| 4 | $D \to A$ ($50$) | $50 + 0{,}9(0) = 50$ | $0$ | $10$ | $0$ | $0$ | **$50$** |
| 5 | $A \to B$ ($0$) | $0 + 0{,}9\max(10, 0) = 9$ | **$9$** | $10$ | $0$ | $0$ | $50$ |
| 6 | $B \to C$ ($10$) | $10 + 0{,}9(0) = 10$ | $9$ | $10$ | $0$ | $0$ | $50$ |
| 7 | $C \to D$ ($0$) | $0 + 0{,}9(50) = 45$ | $9$ | $10$ | $0$ | **$45$** | $50$ |

   Valeurs finales : **$Q(A,B) = 9,\; Q(B,C) = 10,\; Q(B,D) = 0,\; Q(C,D) = 45,\; Q(D,A) = 50$**. *(On observe la rétropropagation progressive de la récompense $+50$ le long du cycle à chaque nouveau passage.)*

2. **Problème de $\alpha = 1$ en environnement stochastique :**
   Avec $\alpha = 1$, la nouvelle observation **remplace intégralement** l'ancienne estimation $Q(D, a)$ : les valeurs apprises lors des passages précédents sont « oubliées » et $Q(D, a)$ oscille sans jamais converger vers l'espérance. Pour y remédier, il faut utiliser un taux d'apprentissage **$\alpha \in ]0, 1[$** (idéalement décroissant au fil des visites, ex. $\alpha_n = 1/n$), ce qui permet de moyenner les différentes issues stochastiques.

---

## Correction — Exercice 7 — Questions de cours

1. **MDP déterministe :** Une action $a$ exécutée dans un état $s$ conduit toujours à un **unique** état suivant $s'$. Formellement, pour tout $(s, a)$, la distribution $P(\cdot \mid s, a)$ attribue la probabilité $1$ à un seul état et $0$ à tous les autres.
2. **Trois différences entre Value Iteration et Policy Iteration :**
   - *Initialisation / politique :* Policy Iteration commence par une politique initiale $\pi_0$ explicite ; Value Iteration commence par des valeurs $U_0(s)$ sans jamais expliciter de politique pendant les itérations (elle n'est extraite qu'à la fin).
   - *Évaluation de politique :* Policy Iteration appelle *Policy Evaluation* à chaque itération ; Value Iteration n'appelle jamais *Policy Evaluation* et applique directement l'opérateur $\max_a$ de Bellman.
   - *Condition d'arrêt :* Policy Iteration s'arrête quand la politique $\pi$ ne change plus (convergence exacte en nombre fini d'itérations) ; Value Iteration s'arrête quand les valeurs $U(s)$ varient de moins d'un seuil $\Delta$ (convergence asymptotique).
3. **Q-Learning vs SARSA :** Q-Learning est *off-policy* (il met à jour $Q(s_t, a_t)$ avec $\max_{a'} Q(s_{t+1}, a')$, donc il apprend $Q^*$ indépendamment de la politique d'exploration suivie). SARSA est *on-policy* (il met à jour avec $Q(s_{t+1}, a_{t+1})$ où $a_{t+1}$ est l'action réellement choisie par la politique courante, apprenant ainsi la valeur de cette politique incluant l'exploration).
4. **MDP vs POMDP :** Dans un MDP, l'état courant $s_t$ est **entièrement observable** par l'agent. Dans un POMDP (*Partially Observable MDP*), l'agent n'observe pas directement $s_t$ mais reçoit seulement une observation bruitée/partielle $o_t$ selon $O(o_t \mid s_t, a_{t-1})$, et doit raisonner sur une distribution de croyance (*belief state*) sur $S$.
