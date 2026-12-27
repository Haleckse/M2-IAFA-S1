# Fiche Méthode Opérationnelle — Apprentissage par Renforcement « Mode d'Emploi »

**Objectif** : Savoir **faire à la main** chaque exercice RL qui tombe à l'examen (Q-learning, rétropropagation, Bellman, Value/Policy Iteration, modélisation), étape par étape, avec des images simples et des exemples chiffrés complets.

---

## Méthode 1 — Lire la politique optimale $\pi^*$ dans une table $Q$ *(points cadeaux !)*

> 💡 **L'image** : la table $Q$ te donne la note de chaque flèche. Pour chaque état (chaque colonne), la politique optimale $\pi^*(s)$ consiste simplement à **choisir la ligne qui a le plus grand nombre** !

### La recette
Pour chaque colonne (état $s$), regarde les valeurs de toutes les actions possibles et prends le **`argmax`** :
$$\pi^*(s) = \arg\max_{a \in A(s)} Q(s, a)$$

### Exemple express
| $Q(s, a)$ | **1** | **2** | **3** | **4** | **5** |
| :--- | :-: | :-: | :-: | :-: | :-: |
| **a** | **$30$** | $40$ | **$10$** | $0$ | **$20$** |
| **b** | $0$ | **$50$** | $0$ | **$30$** | $0$ |

On lit colonne par colonne le plus grand nombre :
$$\pi^*(1) = a, \qquad \pi^*(2) = b, \qquad \pi^*(3) = a, \qquad \pi^*(4) = b, \qquad \pi^*(5) = a$$

---

## Méthode 2 — Appliquer Q-learning déterministe SANS rétropropagation

> 💡 **L'image** : tu avances dans le labyrinthe pas à pas avec ton carnet $Q$ dans la main. À chaque flèche que tu prends, tu mets tout de suite à jour sa note en additionnant : **ce que je viens de gagner ($r$) + $\gamma \times$ (la meilleure note possible depuis ma nouvelle case $s'$)**.

### La recette pas à pas (formule : $Q(s, a) \leftarrow r + \gamma \max_{a' \in A(s')} Q(s', a')$)
Pour chaque pas $(s, a) \xrightarrow{r} s'$ de la séquence, **dans l'ordre chronologique** :
1. Repère l'état d'arrivée **$s'$** et la récompense **$r$** sur le graphe.
2. Regarde la colonne de **$s'$** dans ta table $Q$ **actuelle** *(⚠️ déjà modifiée par les pas d'avant !)* et prends son **`max`** :
   - Si $s'$ est un **état terminal** *(trésor ou trou)* $\implies$ ce `max` vaut **`0`** !
   - ⚠️ **Piège Frozen Lake** : si ta table est initialisée à `0` et que les récompenses sont négatives (`-1`), tant qu'il reste une action non explorée (à `0`) dans $s'$, le `max` vaut **`0`** (et pas `-1`) !
3. Calcule $r + \gamma \times \text{max}$.
4. Remplace immédiatement la case **$Q(s, a)$** dans ta table, puis passe au pas suivant !

### Exemple complet *(Annale 2022–2023 — $\gamma = 0.9$, départ en `4`, séquence $\langle a, a, b, a \rangle$)*
Avec la table $Q$ de la Méthode 1 et les transitions :
`(4,a)→(3, r=80)`, `(3,a)→(4, r=20)`, `(4,b)→(1, r=30)`, `(1,a)→(2, r=30)`.

1. **Pas 1** : $(4, a) \xrightarrow{80} 3$. En `3`, $\max(10, 0) = 10$ :
   $$Q(4, a) \leftarrow 80 + 0.9 \times 10 = \mathbf{89}$$
2. **Pas 2** : $(3, a) \xrightarrow{20} 4$. En `4`, **$Q(4,a)$ vaut maintenant `89` !** Donc $\max(89, 30) = 89$ :
   $$Q(3, a) \leftarrow 20 + 0.9 \times 89 = \mathbf{100.1}$$
3. **Pas 3** : $(4, b) \xrightarrow{30} 1$. En `1`, $\max(30, 0) = 30$ :
   $$Q(4, b) \leftarrow 30 + 0.9 \times 30 = \mathbf{57}$$
4. **Pas 4** : $(1, a) \xrightarrow{30} 2$. En `2`, $\max(40, 50) = 50$ :
   $$Q(1, a) \leftarrow 30 + 0.9 \times 50 = \mathbf{75}$$

- **Nouvelle politique** : l'état `4` passe de `b` ($57$) à **`a`** ($89$) !

---

## Méthode 3 — Appliquer Q-learning AVEC rétropropagation *(Annales 2024 & 2025)*

> 💡 **L'image du téléphone arabe à l'envers** :
> - **Sans rétropropagation**, la récompense du trésor ne recule que d'**1 case par essai** *(sur un chemin de 6 transitions, il faut donc répéter **6 fois** l'essai pour que l'état de départ passe au-dessus de 0 !)*.
> - **Avec rétropropagation**, on garde en mémoire toutes les transitions de l'essai, et à la fin on fait la mise à jour **à l'envers** (de la dernière flèche vers la première) : la récompense du trésor remonte **tout le chemin dès le 1er essai** !

### La recette pas à pas
1. Découpe l'épisode en liste de transitions : $T_1, T_2, \dots, T_k$.
2. Applique la **même formule** $Q(s, a) \leftarrow r + \gamma \max_{a'} Q(s', a')$, mais en commençant par **$T_k$**, puis **$T_{k-1}$**, $\dots$, jusqu'à **$T_1$** !

### Exemple complet *(Annale 2025 Frozen Lake — $\gamma = 0.8$, $r=0$ partout et $+1$ en `16`)*
Épisode : $(1, B, 5, B, 9, D, 10, B, 14, D, 15, D, 16)$ *(table initialisée à `0`)*.  
On part de la **toute dernière** transition et on remonte :
1. $(15, D) \xrightarrow{+1} 16$ (terminal) : $Q(15, D) = 1 + 0 = \mathbf{1}$
2. $(14, D) \xrightarrow{0} 15$ : en `15`, $\max = 1 \implies Q(14, D) = 0 + 0.8 \times 1 = \mathbf{0.8}$
3. $(10, B) \xrightarrow{0} 14$ : en `14`, $\max = 0.8 \implies Q(10, B) = 0 + 0.8 \times 0.8 = \mathbf{0.64}$
4. $(9, D) \xrightarrow{0} 10$ : $Q(9, D) = 0.8 \times 0.64 = \mathbf{0.512}$
5. $(5, B) \xrightarrow{0} 9$ : $Q(5, B) = 0.8 \times 0.512 = \mathbf{0.4096}$
6. $(1, B) \xrightarrow{0} 5$ : $Q(1, B) = 0.8 \times 0.4096 = \mathbf{0.32768}$ ($= 0.8^5$)

*(Sans rétropropagation, après 1 essai seule $Q(15, D) = 1$ aurait bougé, et il aurait fallu **6 répétitions** pour que $Q(1, B)$ atteigne $0.8^5$ !)*

---

## Méthode 4 — Q-learning non déterministe (avec $\alpha$) & différence avec SARSA

> 💡 **L'image** : quand le sol glisse (transitions aléatoires), on ne veut pas effacer brutalement notre ancienne note. On fait une **moyenne pondérée** entre l'ancienne note (poids $1-\alpha$) et la nouvelle cible (poids $\alpha$).

### La recette en 2 calculs
Pour une transition $(s, a) \xrightarrow{r} s'$ :
1. Calcule d'abord la **cible** exactement comme en Méthode 2 : $\text{cible} = r + \gamma \max_{a'} Q(s', a')$.
2. Fais le mélange avec l'ancienne valeur $Q_{\text{ancien}}(s, a)$ :
   $$Q(s, a) \leftarrow (1 - \alpha)\, Q_{\text{ancien}}(s, a) + \alpha \times \text{cible}$$

### Exemple express ($\alpha = 0.5$, $\gamma = 0.9$)
On a $Q_{\text{ancien}}(D, b) = 50$. On observe $(D, b) \xrightarrow{50} B$ où $\max Q(B, \cdot) = 50$ :
1. $\text{cible} = 50 + 0.9 \times 50 = 95$.
2. $Q(D, b) \leftarrow 0.5 \times 50 + 0.5 \times 95 = \mathbf{72.5}$.

*(Et si on te demande **SARSA** à la place de Q-learning ? Une seule chose change dans la cible : au lieu de $\max_{a'} Q(s', a')$, tu prends la valeur de l'action réellement jouée par ta politique courante $Q(s', \pi(s'))$ — c'est pour ça que SARSA est **on-policy** et Q-learning est **off-policy** !)*

---

## Méthode 5 — Évaluer une politique par Bellman & faire 1 étape de Policy Iteration

> 💡 **L'image** : « le score total d'une case = le bonbon immédiat + $\gamma \times$ le score total de la case où mène son panneau $\pi$ ».  
> Sur un petit graphe avec un **cycle**, ça donne juste un mini-système de 2 équations (exactement comme la distribution stationnaire des HMM !).

### La recette en 3 étapes (Évaluation + 1 amélioration de politique)
1. **Écris l'équation de Bellman** pour chaque état $s$ suivant la politique $\pi$ :
   $$R(s) = r(s, \pi(s)) + \gamma\, R\big(\delta(s, \pi(s))\big)$$
2. **Résous d'abord le cycle** (par substitution) pour obtenir les $R(s)$ exacts, puis remonte vers les autres états.
3. **Amélioration (*Policy Iteration*)** : pour chaque état $s$, calcule $Q(\pi, s, a) = r(s, a) + \gamma\,R(s')$ pour **toutes** ses actions $a$, et remplace $\pi(s)$ par l'action qui donne le plus grand score !

### Exemple complet *(Annale 2022–2023 Q5 — $\gamma = 0.9$)*
Dans notre graphe à 5 états, la politique courante fait boucler `3` et `4` : $3 \xrightarrow{a, 20} 4 \xrightarrow{a, 80} 3$, et depuis `5` elle fait `a → (3, 10)` alors qu'il existe aussi `b → (4, 20)`.
1. **Bellman sur le cycle `3 ↔ 4`** :
   - $R(3) = 20 + 0.9\,R(4)$ et $R(4) = 80 + 0.9\,R(3)$
   - On substitue : $R(3) = 20 + 0.9(80 + 0.9\,R(3)) = 92 + 0.81\,R(3) \implies 0.19\,R(3) = 92 \implies R(3) \approx \mathbf{484.21}$
   - Donc $R(4) = 80 + 0.9(484.21) \approx \mathbf{515.79}$.
2. **Amélioration pour l'état `5`** :
   - Action `a` ($\to 3$, $r=10$) : $10 + 0.9 \times 484.21 = 445.79$
   - Action `b` ($\to 4$, $r=20$) : $20 + 0.9 \times 515.79 = \mathbf{484.21}$
   - $\implies$ L'état `5` change sa politique de `a` vers **`b`** !

*(Bonus TD 2 Ex 2 : si on ajoute une constante **$K$** à toutes les récompenses immédiates d'un MDP à horizon infini, toutes les valeurs $R(s)$ augmentent exactement de **$\dfrac{K}{1-\gamma}$** !)*

---

## Méthode 6 — Appliquer Value Iteration à la main *(TD 2 Ex 1)*

> 💡 **L'image** : tu pars de `0` partout, et tour après tour tu recopies les meilleures valeurs possibles. **Règle d'or** : pour calculer tous les scores du tour $k$, n'utilise **que** les valeurs $R$ du tour d'avant ($k-1$) !

### La recette pas à pas
1. **Tour 0** : $R^{(0)}(s) = 0$ pour tous les états.
2. **Tour $k$** : pour chaque état $s$, calcule $Q^{(k)}(s, a) = r(s, a) + \gamma\, R^{(k-1)}(s')$ pour chaque action $a$, puis prends $R^{(k)}(s) = \max_a Q^{(k)}(s, a)$.
3. **Arrêt** : dès qu'un tour donne exactement le même tableau que le précédent, c'est fini ! Tu lis $\pi^*(s)$ sur le dernier tour.

### Exemple express ($\gamma = 0.8$ — TD 2 Ex 1)
Graphe : $A \xrightarrow{70} E$, $A \xrightarrow{0} B$, $B \xrightarrow{100} D$, $B \xrightarrow{0} C$, $C \xrightarrow{120} D$, boucles $0$ en $E$ et $D$.

| Tour | $R(E)$ | $Q(A\to E)$ / $Q(A\to B)$ $\implies R(A)$ | $Q(B\to D)$ / $Q(B\to C)$ $\implies R(B)$ | $R(C)$ | $R(D)$ |
| :-: | :-: | :-: | :-: | :-: | :-: |
| $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $1$ | $0$ | $70$ / $0 \implies 70$ | $100$ / $0 \implies 100$ | $120$ | $0$ |
| $2$ | $0$ | $70$ / **$0 + 0.8(100) = 80$** $\implies 80$ | **$100$** / $0 + 0.8(120) = 96 \implies 100$ | $120$ | $0$ |
| $3$ | $0$ | identique $\implies$ **STOP !** | identique | $120$ | $0$ |

- **Politique optimale** : $\pi^*(A) = \to B$, $\pi^*(B) = \to D$, $\pi^*(C) = \to D$.

---

## Méthode 7 — Les 3 questions « réflexion » qui reviennent à tous les coups

### 1. « Poser ce problème comme un problème de renforcement » *(CartPole, Labyrinthe, Taxi)*
Réponds toujours avec ces **5 tirets** dans l'ordre :
- **États $S$** : quelles infos décrivent la situation pour qu'elle soit **markovienne** ? *(⚠️ Si c'est de la physique comme CartPole, pense aux **vitesses** $\dot{x}, \dot{\theta}$ en plus de la position $x$ et l'angle $\theta$ ! Si c'est un taxi, pense à : position taxi + position client + destination !)* Précise **discret** ou **continu**.
- **Actions $A$** : liste exacte des coups possibles.
- **Récompenses $r$** : ce qui encourage le but (ex. $+1$ par pas en équilibre ; ou $-t$ par déplacement si on veut aller vite + gros bonus au trésor).
- **Déterministe ?** : oui si une action depuis un état mène toujours au même résultat, sinon non (glace glissante, adversaire…).
- **Conditions de fin d'épisode** : succès (trésor), échec (trou, chute $|\theta|>30^\circ$, butée $|x|\ge P$), **et une limite de temps $T_{\max}$** pour ne pas tourner à l'infini !

### 2. « Par quel `(état, action)` démarrer le prochain épisode ? » *(Annale 2022–2023 Q4)*
👉 **Réponse réflexe** : choisis une paire **`(s, a)` dont $Q(s, a) = 0$** (jamais encore testée !) pour favoriser l'**exploration** et vérifier qu'elle ne cache pas une grosse récompense.

### 3. « Faut-il changer les récompenses du trésor / des trous ? » *(Annale 2025 Q2.4)*
👉 **Deux réflexes en or** :
- **Trésor trop petit** *(ex. $+1$ alors que chaque pas coûte $-1$)* $\implies$ un trajet de 6 pas rapporte $-5 + 1 = -4 < 0$ : l'agent est **découragé d'y aller** ! Il faut un bonus **nettement plus grand** que le coût du trajet (ex. $+20$ ou $+100$).
- **Trous à $0$ ou $-1$** $\implies$ comme un trou arrête l'épisode, l'agent risque de **se jeter volontairement dans le trou le plus proche** pour arrêter de payer $-1$ à chaque pas ! Il faut une **grosse pénalité** sur les trous (ex. $-10$ ou $-100$).

---

## 📝 Modèles de rédaction type examen *(à recopier et remplir sur ta copie)*

Remplace simplement les `[...]` par les états, actions et valeurs de ton nouvel exercice !

### Modèle A — Lire la politique optimale $\pi^*$ dans une table $Q$
> Dans chaque état $s$, on choisit l'action qui maximise $Q(s, a)$, soit $\pi^*(s) = \arg\max_{a \in A(s)} Q(s, a)$ :
> $$\pi^*(s_1) = [\dots], \qquad \pi^*(s_2) = [\dots], \qquad \dots$$

### Modèle B — Q-learning déterministe SANS rétropropagation
> On applique séquentiellement $Q(s, a) \leftarrow r + \gamma \max_{a' \in A(s')} Q(s', a')$ avec $\gamma = [\dots]$, en partant de $s = [\dots]$ *(et en utilisant à chaque étape la table $Q$ déjà mise à jour)* :
> - **Étape 1** : $(s_0, a_0) \xrightarrow{r = [\dots]} s_1 \implies Q(s_0, a_0) \leftarrow [\dots] + [\dots] \times \max([\dots]) = \mathbf{[\dots]}$
> - **Étape 2** : $(s_1, a_1) \xrightarrow{r = [\dots]} s_2 \implies Q(s_1, a_1) \leftarrow [\dots] + [\dots] \times \max([\dots]) = \mathbf{[\dots]}$
> - *(Continuer pour toute la séquence ; si $s'$ est terminal, préciser « $s'$ est terminal donc $\max Q(s', \cdot) = 0$ » ; si variante stochastique avec $\alpha$, ajouter « puis $Q(s,a) \leftarrow (1-\alpha)Q_{\text{ancien}} + \alpha \times \text{cible}$ ».)*
>
> **Table $Q$ mise à jour** *(recopier le tableau entier en soulignant/encadrant les cases modifiées)* :
>
> | $Q(s, a)$ | $s_1$ | $s_2$ | $\dots$ |
> | :--- | :-: | :-: | :-: |
> | **a** | $[\dots]$ | $[\dots]$ | $\dots$ |
> | **b** | $[\dots]$ | $[\dots]$ | $\dots$ |

### Modèle C — Q-learning AVEC rétropropagation
> Les transitions de l'épisode sont : $T_1 = (s_0, a_0, r_0, s_1)$, $\dots$, $T_k = (s_{k-1}, a_{k-1}, r_{k-1}, s_k)$.  
> On met à jour la table $Q$ **à la fin de l'épisode, en sens inverse** (de $T_k$ jusqu'à $T_1$) avec $\gamma = [\dots]$ :
> - **Depuis $T_k$** : $(s_{k-1}, a_{k-1}) \xrightarrow{r_{k-1}} s_k \implies Q(s_{k-1}, a_{k-1}) \leftarrow [\dots] + [\dots] \times [\dots] = \mathbf{[\dots]}$
> - **Depuis $T_{k-1}$** : $(s_{k-2}, a_{k-2}) \xrightarrow{r_{k-2}} s_{k-1} \implies Q(s_{k-2}, a_{k-2}) \leftarrow [\dots] + [\dots] \times \max([\dots]) = \mathbf{[\dots]}$
> - *(Remonter ainsi jusqu'à $T_1$, puis conclure avec les nouvelles valeurs de $Q$ et la politique optimale.)*

### Modèle D — Value Iteration synchrone *(TD 2 Ex 1)*
> On initialise $R^{(0)}(s) = 0$ pour tout $s$, puis à chaque itération $k$ on calcule $Q^{(k)}(s, a) = r(s, a) + \gamma\,R^{(k-1)}(\delta(s, a))$ (à partir de la ligne $R^{(k-1)}$ juste au-dessus) et $R^{(k)}(s) = \max_a Q^{(k)}(s, a)$ :
>
> | Étape | $s_1$ | $s_2 : a_1$ \| $a_2$ | $\dots$ |
> | :--- | :-: | :-: | :-: |
> | **$R^{(0)}$** | $0$ | $0$ | $\dots$ |
> | **$Q^{(1)}$** | $[\dots]$ | $[\dots]$ \| $[\dots]$ | $\dots$ |
> | **$R^{(1)}$** | $[\dots]$ | $[\dots]$ | $\dots$ |
> | **$Q^{(2)}$** | $[\dots]$ | $[\dots]$ \| $[\dots]$ | $\dots$ |
> | **$R^{(2)}$** | $[\dots]$ | $[\dots]$ | $\dots$ |
>
> *(Détailler 2–3 calculs clés sous le tableau.)*  
> **Conclusion** : comme $R^{(k)} = R^{(k-1)}$, l'algorithme a convergé. En lisant l'action maximale de chaque état sur la **dernière ligne $Q$**, la politique optimale est $\pi^*(s_1) = [\dots]$, $\pi^*(s_2) = [\dots]$, $\dots$

### Modèle E — Évaluation par Bellman + 1 étape de Policy Iteration
> **1. Évaluation de la politique courante $\pi$ (équations de Bellman)** :  
> Pour chaque état $s$, on écrit $R(\pi, s) = r(s, \pi(s)) + \gamma\,R(\pi, \delta(s, \pi(s)))$ :
> $$\begin{cases} R(s_1) = [\dots] + \gamma\,R([\dots]) \\ R(s_2) = [\dots] + \gamma\,R([\dots]) \\ \dots \end{cases}$$
> On résout d'abord le cycle par substitution, puis on en déduit tous les $R(\pi, s)$.
>
> **2. Amélioration (calcul de $Q(\pi, s, a)$ pour toutes les actions)** :  
> Pour chaque état $s$ et chaque action $a \in A(s)$, on calcule $Q(\pi, s, a) = r(s, a) + \gamma\,R(\pi, s')$ :
> - État $s_1$ : action $a \to [\dots]$, action $b \to [\dots]$ $\implies \pi'(s_1) = [\dots]$.
> - *(Faire de même pour chaque état.)*
>
> **Conclusion** : la politique change pour le(s) état(s) $[\dots]$ et devient $\pi' = ([\dots])$.

### Modèle F — Poser un problème en RL *(CartPole, Labyrinthe, Taxi…)*
> - **États $S$** : un état est défini par $[\dots]$ *(préciser les valeurs possibles, discret/continu, et justifier que c'est markovien — ex. inclure les vitesses si physique)*.
> - **Actions $A(s)$** : les actions possibles sont $\{[\dots]\}$.
> - **Récompenses $r(s, a)$** : $[\dots]$ *(justifier en 1 phrase comment cela pousse l'agent vers l'objectif)*.
> - **Environnement déterministe ?** : Oui/Non, car $[\dots]$.
> - **Conditions de fin d'épisode** : succès ($[\dots]$), échec ($[\dots]$), ou limite maximale de temps $T_{\max}$.
