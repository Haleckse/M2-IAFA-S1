# Fiche d'Exercices Corrigés — Apprentissage par Renforcement (RL)

**Matière** : Apprentissage Automatique 2 (`KINX9AB1`) — M2 IAFA / IMA  
**Contenu** : L'intégralité du **TD 2**, les **exercices RL des 3 annales (2022–2025)** et un exercice complémentaire du cours (avec variante stochastique $\alpha$). Tous les calculs ont été vérifiés.

> **Conseil d'entraînement** : essaie chaque exercice sur papier en traçant ta table $Q$ (ou $R$) **avant** de déplier le corrigé. Vérifie bien à chaque question si on te demande **avec ou sans rétropropagation**, et quelle est la valeur de $\gamma$ !

---

## Exercice 1 — Value Iteration (amélioration itérative de valeurs) *(TD 2 Ex 1)*

On considère le MDP déterministe suivant (chaque flèche indique l'état d'arrivée et sa récompense immédiate) :
- Depuis $E$ : boucle $E \xrightarrow{0} E$
- Depuis $A$ : $A \xrightarrow{70} E$ ou $A \xrightarrow{0} B$
- Depuis $B$ : $B \xrightarrow{100} D$ ou $B \xrightarrow{0} C$
- Depuis $C$ : $C \xrightarrow{120} D$
- Depuis $D$ : boucle $D \xrightarrow{0} D$

On initialise $R(s) = 0$ pour tous les états $s \in \{E, A, B, C, D\}$, puis on répète de manière synchrone :
1. Pour tout $s$ et tout $a \in A(s)$ : $Q(s, a) \leftarrow r(s, a) + \gamma\, R(\delta(s, a))$
2. Pour tout $s$ : $R(s) \leftarrow \max_{a \in A(s)} Q(s, a)$

### Questions
1. Exécuter l'algorithme jusqu'à convergence pour **$\gamma = 0.8$** et en déduire la politique optimale $\pi^*$.
2. Recommencer pour **$\gamma = 0.9$** et en déduire la nouvelle politique optimale $\pi^*$. Commenter le changement.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 1)</strong></summary>

#### 1. Cas $\gamma = 0.8$
- **Initialisation ($k=0$)** : $R^{(0)} = (E:0,\; A:0,\; B:0,\; C:0,\; D:0)$.
- **Itération 1** (avec $R^{(0)}$) :
  - $Q(E \to E) = 0 + 0.8\times 0 = 0 \implies R^{(1)}(E) = 0$
  - $Q(A \to E) = 70$, $Q(A \to B) = 0 \implies R^{(1)}(A) = 70$
  - $Q(B \to D) = 100$, $Q(B \to C) = 0 \implies R^{(1)}(B) = 100$
  - $Q(C \to D) = 120 \implies R^{(1)}(C) = 120$
  - $Q(D \to D) = 0 \implies R^{(1)}(D) = 0$
- **Itération 2** (avec $R^{(1)}$) :
  - $Q(A \to E) = 70 + 0.8\times 0 = 70$, $Q(A \to B) = 0 + 0.8\times 100 = \mathbf{80} \implies R^{(2)}(A) = 80$
  - $Q(B \to D) = 100 + 0.8\times 0 = \mathbf{100}$, $Q(B \to C) = 0 + 0.8\times 120 = 96 \implies R^{(2)}(B) = 100$
  - $R^{(2)}(E) = 0$, $R^{(2)}(C) = 120$, $R^{(2)}(D) = 0$.
- **Itération 3** (avec $R^{(2)}$) : aucune valeur ne change ($R^{(3)} = R^{(2)}$) $\implies$ **convergence** !

| Itération | $R(E)$ | $Q(A\to E)$ / $Q(A\to B)$ $\to R(A)$ | $Q(B\to D)$ / $Q(B\to C)$ $\to R(B)$ | $R(C)$ | $R(D)$ |
| :-: | :-: | :-: | :-: | :-: | :-: |
| $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $1$ | $0$ | $70$ / $0 \to 70$ | $100$ / $0 \to 100$ | $120$ | $0$ |
| $2$ | $0$ | $70$ / **$80$** $\to 80$ | **$100$** / $96 \to 100$ | $120$ | $0$ |

- **Politique optimale ($\gamma = 0.8$)** :
  $$\pi^*(A) = \to B, \qquad \pi^*(B) = \to D, \qquad \pi^*(C) = \to D, \qquad \pi^*(E) = \to E, \qquad \pi^*(D) = \to D$$

#### 2. Cas $\gamma = 0.9$
- **Itération 1** : identique ($R^{(1)} = (0,\; 70,\; 100,\; 120,\; 0)$).
- **Itération 2** (avec $R^{(1)}$) :
  - $Q(A \to E) = 70$, $Q(A \to B) = 0 + 0.9\times 100 = \mathbf{90} \implies R^{(2)}(A) = 90$
  - $Q(B \to D) = 100$, $Q(B \to C) = 0 + 0.9\times 120 = \mathbf{108} \implies R^{(2)}(B) = 108$
  - $R^{(2)} = (0,\; 90,\; 108,\; 120,\; 0)$.
- **Itération 3** (avec $R^{(2)}$) :
  - $Q(A \to E) = 70$, $Q(A \to B) = 0 + 0.9\times 108 = \mathbf{97.2} \implies R^{(3)}(A) = 97.2$
  - $Q(B \to D) = 100$, $Q(B \to C) = 108 \implies R^{(3)}(B) = 108$
  - $R^{(3)} = (0,\; 97.2,\; 108,\; 120,\; 0)$.
- **Itération 4** : stabilisé !
- **Politique optimale ($\gamma = 0.9$)** :
  $$\pi^*(A) = \to B, \qquad \pi^*(B) = \mathbf{\to C}, \qquad \pi^*(C) = \to D$$
- **Commentaire** : avec un $\gamma$ plus proche de $1$ ($0.9$), l'agent est plus « patient » et préfère faire le détour $B \to C \to D$ pour toucher $120$ un pas plus tard ($0.9 \times 120 = 108 > 100$), alors qu'avec $\gamma = 0.8$ il préférait $100$ tout de suite ($0.8 \times 120 = 96 < 100$).

</details>

---

## Exercice 2 — Équations de Bellman sur un cycle & décalage de constante *(TD 2 Ex 2)*

On considère un cycle déterministe à 4 états (une seule action possible par état) avec $\gamma = 0.9$ :
$$A \xrightarrow{0} B \xrightarrow{5} C \xrightarrow{-2} D \xrightarrow{1} A$$

### Questions
1. Calculer les valeurs des récompenses à long terme $R(A), R(B), R(C), R(D)$.
2. Si on augmente toutes les récompenses immédiates d'un MDP quelconque d'une constante $K$, de combien sont augmentées les récompenses à long terme ? Cela change-t-il la politique optimale ?

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 2)</strong></summary>

#### 1. Résolution par les équations de Bellman
On écrit le système linéaire pour $\gamma = 0.9$ :
$$\begin{cases}
R(A) = 0 + 0.9\,R(B) \\
R(B) = 5 + 0.9\,R(C) \\
R(C) = -2 + 0.9\,R(D) \\
R(D) = 1 + 0.9\,R(A)
\end{cases}$$
Par substitutions successives dans la 1re équation :
$$\begin{aligned}
R(A) &= \gamma\Big(5 + \gamma\big(-2 + \gamma(1 + \gamma R(A))\big)\Big) \\
&= 5\gamma - 2\gamma^2 + \gamma^3 + \gamma^4 R(A)
\end{aligned}$$
Donc :
$$R(A)\,(1 - \gamma^4) = 5\gamma - 2\gamma^2 + \gamma^3$$
Avec $\gamma = 0.9$ ($\gamma^2 = 0.81$, $\gamma^3 = 0.729$, $\gamma^4 = 0.6561$, $1 - \gamma^4 = 0.3439$) :
$$5(0.9) - 2(0.81) + 0.729 = 4.5 - 1.62 + 0.729 = 3.609$$
- $R(A) = \dfrac{3.609}{0.3439} \approx \mathbf{10.494}$
- $R(D) = 1 + 0.9 \times 10.4943 \approx \mathbf{10.445}$
- $R(C) = -2 + 0.9 \times 10.4449 \approx \mathbf{7.400}$
- $R(B) = 5 + 0.9 \times 7.4004 \approx \mathbf{11.660}$
*(Vérification : $0.9 \times 11.6604 \approx 10.494 = R(A)$ ✔️)*

#### 2. Ajout d'une constante $K$ à toutes les récompenses immédiates
Pour n'importe quelle trajectoire et $0 \le \gamma < 1$ :
$$R'(s_0) = \sum_{i=0}^{+\infty} \gamma^i \big(r_i + K\big) = \sum_{i=0}^{+\infty} \gamma^i r_i + K \sum_{i=0}^{+\infty} \gamma^i = R(s_0) + \mathbf{\frac{K}{1 - \gamma}}$$
Toutes les valeurs à long terme augmentent de la **même constante $\dfrac{K}{1 - \gamma}$** (quel que soit l'état ou la politique).  
Dans un MDP à horizon infini, cela **ne change donc pas la politique optimale** *(attention : dans un problème épisodique à horizon variable avec états terminaux, ajouter une constante $K$ modifie bien le compromis longueur du trajet vs bonus final !)*.

</details>

---

## Exercice 3 — Modélisation MDP : le chauffeur de taxi 5×5 *(TD 2 Ex 3)*

Un taxi circule sur une grille $5 \times 5$ (lignes $A$ à $E$, colonnes $1$ à $5$) comportant 4 points de prise/dépose : $W = A1$, $X = E1$, $Y = A4$, $Z = E5$, et 3 murs verticaux bloquants :
- entre les colonnes 1 et 2 sur les lignes $A$ et $B$ ;
- entre les colonnes 2 et 3 sur les lignes $D$ et $E$ ;
- entre les colonnes 3 et 4 sur les lignes $A$ et $B$.

Actions : `Nord, Sud, Est, Ouest, Charger, Déposer`.  
Récompenses : $-1$ par déplacement, $-10$ pour un chargement/déchargement au mauvais endroit, $+20$ quand on dépose le passager à sa destination.

### Questions
1. Combien y a-t-il d'états possibles ?
2. Donner un chemin de transitions depuis « taxi en $A3$, client en $W$, destination $Y$ » jusqu'à la dépose du client en $Y$.
3. Pour $\gamma = 1$, donner la table $5 \times 5$ des valeurs optimales $R^*(s)$ pour chaque case lorsque :
   - **(b)** le client est **déjà dans le taxi**, à déposer en $Y$ ;
   - **(a)** le client **attend en $W$**, à prendre puis déposer en $Y$.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 3)</strong></summary>

#### 1. Nombre d'états possibles
Un état doit contenir toute l'information nécessaire à la propriété de Markov :
- **Position du taxi** : $5 \times 5 = 25$ cases ;
- **Position du passager** : $5$ possibilités (en $W, X, Y, Z$ ou *dans le taxi*) ;
- **Destination** : $4$ possibilités ($W, X, Y, Z$).

Total : $25 \times 5 \times 4 = \mathbf{500}$ états au sens de Gymnasium `Taxi-v3` *(dont $25 \times 4 = 100$ états où le passager est déjà à sa destination, soit **$400$ états actifs non terminaux** si l'on impose point de départ $\neq$ destination, auxquels s'ajoute l'état terminal « livré »)*.

#### 2. Chemin optimal de $(A3, \text{client}=W, \text{dest}=Y)$ jusqu'à la livraison
À cause des murs entre col 1–2 (lignes $A, B$) et col 3–4 (lignes $A, B$), il faut obligatoirement descendre par la ligne $C$ :
- **Aller chercher le client en $W$ ($A1$)** : $A3 \xrightarrow{S} B3 \xrightarrow{S} C3 \xrightarrow{O} C2 \xrightarrow{O} C1 \xrightarrow{N} B1 \xrightarrow{N} A1$ ($6$ déplacements) $\xrightarrow{\text{Charger}}$ client dans le taxi !
- **Aller déposer le client en $Y$ ($A4$)** : $A1 \xrightarrow{S} B1 \xrightarrow{S} C1 \xrightarrow{E} C2 \xrightarrow{E} C3 \xrightarrow{E} C4 \xrightarrow{N} B4 \xrightarrow{N} A4$ ($7$ déplacements) $\xrightarrow{\text{Déposer}}$ livré ($+20$) !

#### 3. Valeurs optimales $R^*$ pour $\gamma = 1$
*(Note : si l'action `Charger` au bon endroit ne coûte pas $-1$ — lecture littérale de « $-1$ pour chaque déplacement » — on a les valeurs ci-dessous ; si `Charger` coûte aussi $-1$ comme dans `Taxi-v3`, il suffit de retrancher $1$ à toutes les cases du tableau (a).)*

- **(b) Client dans le taxi, destination $Y = A4$** :  
  Depuis une case $s$ à distance minimale $d(s, Y)$ de $Y$, $R^*(s) = 20 - d(s, Y)$ :

  | | **1** | **2** | **3** | **4** | **5** |
  | :-: | :-: | :-: | :-: | :-: | :-: |
  | **A** | $13$ | $14$ | $15$ | **$20$** *(Y)* | $19$ |
  | **B** | $14$ | $15$ | $16$ | $19$ | $18$ |
  | **C** | $15$ | $16$ | $17$ | $18$ | $17$ |
  | **D** | $14$ | $15$ | $16$ | $17$ | $16$ |
  | **E** | $13$ | $14$ | $15$ | $16$ | $15$ |

- **(a) Client attend en $W = A1$, destination $Y = A4$** :  
  Une fois en $W$, il reste $d(W, Y) = 7$ déplacements pour atteindre $Y$, donc en $W$ la valeur est $20 - 7 = \mathbf{13}$ (ou $12$ si `Charger` coûte $-1$). Pour toute case $s$ à distance $d(s, W)$ de $W$, $R^*(s) = 13 - d(s, W)$ :

  | | **1** | **2** | **3** | **4** | **5** |
  | :-: | :-: | :-: | :-: | :-: | :-: |
  | **A** | **$13$** *(W)* | $8$ | $7$ | $6$ | $5$ |
  | **B** | $12$ | $9$ | $8$ | $7$ | $6$ |
  | **C** | $11$ | $10$ | $9$ | $8$ | $7$ |
  | **D** | $10$ | $9$ | $8$ | $7$ | $6$ |
  | **E** | $9$ | $8$ | $7$ | $6$ | $5$ |

</details>

---

## Exercice 4 — Q-learning sur graphe et Policy Iteration *(Annale 2022–2023 Ex 2)*

On considère un MDP déterministe à 5 états $\{1, 2, 3, 4, 5\}$ et 2 actions $\{a, b\}$ dont les transitions `(état, action) → (état suivant, récompense)` sont :
- État `1` : `a → (2, 30)`
- État `2` : `a → (5, 40)` , `b → (3, 50)`
- État `3` : `a → (4, 20)` , `b → (2, 10)`
- État `4` : `a → (3, 80)` , `b → (1, 30)`
- État `5` : `a → (3, 10)` , `b → (4, 20)`

On dispose de l'estimation initiale suivante de la table $Q$ :

| $Q(s, a)$ | **1** | **2** | **3** | **4** | **5** |
| :--- | :-: | :-: | :-: | :-: | :-: |
| **a** | $30$ | $40$ | $10$ | $0$ | $20$ |
| **b** | $0$ | $50$ | $0$ | $30$ | $0$ |

### Questions
1. Donner la politique optimale $\pi^*$ définie par la fonction $Q$ actuelle.
2. En appliquant Q-learning avec $\gamma = 0.9$ (cas déterministe, règle simple $Q(s, a) \leftarrow r + \gamma \max_{a' \in A(s')} Q(s', a')$) pour la séquence d'actions $\langle a, a, b, a \rangle$ en partant de l'état `4`, donner les nouvelles valeurs de $Q$ obtenues.
3. Donner la nouvelle politique optimale.
4. Sans rien savoir d'autre que la table $Q$ mise à jour, quelle serait une bonne idée de démarrage `(état initial, action initiale)` pour le prochain épisode ? Pourquoi ?
5. Si on faisait de l'optimisation itérative de politique (*Policy Iteration*) à partir de la politique obtenue en [3], quelle serait la nouvelle politique après une étape d'amélioration ? *(Pour quel état changerait-elle ?)*

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 4)</strong></summary>

#### 1. Politique optimale initiale $\pi^*$
On choisit dans chaque colonne l'action qui maximise $Q(s, a)$ :
$$\pi^*(1) = a, \qquad \pi^*(2) = b, \qquad \pi^*(3) = a, \qquad \pi^*(4) = b, \qquad \pi^*(5) = a$$

#### 2. Mises à jour Q-learning pour $\langle a, a, b, a \rangle$ depuis l'état `4` ($\gamma = 0.9$)
Attention : chaque mise à jour modifie la table immédiatement pour le pas suivant !
1. **Pas 1** : $(4, a) \xrightarrow{80} 3$. Dans l'état $3$, $\max(Q(3,a), Q(3,b)) = \max(10, 0) = 10$ :
   $$Q(4, a) \leftarrow 80 + 0.9 \times 10 = \mathbf{89}$$
2. **Pas 2** : $(3, a) \xrightarrow{20} 4$. Dans l'état $4$, $Q(4, a)$ vaut maintenant **$89$** ! Donc $\max(89, 30) = 89$ :
   $$Q(3, a) \leftarrow 20 + 0.9 \times 89 = 20 + 80.1 = \mathbf{100.1}$$
3. **Pas 3** : $(4, b) \xrightarrow{30} 1$. Dans l'état $1$, $\max(30, 0) = 30$ :
   $$Q(4, b) \leftarrow 30 + 0.9 \times 30 = 30 + 27 = \mathbf{57}$$
4. **Pas 4** : $(1, a) \xrightarrow{30} 2$. Dans l'état $2$, $\max(40, 50) = 50$ :
   $$Q(1, a) \leftarrow 30 + 0.9 \times 50 = 30 + 45 = \mathbf{75}$$

Nouvelle table $Q$ :

| $Q(s, a)$ | **1** | **2** | **3** | **4** | **5** |
| :--- | :-: | :-: | :-: | :-: | :-: |
| **a** | **$75$** | $40$ | **$100.1$** | **$89$** | $20$ |
| **b** | $0$ | $50$ | $0$ | **$57$** | $0$ |

#### 3. Nouvelle politique optimale
L'état `4` bascule de `b` ($57$) vers `a` ($89$) :
$$\pi^{(3)}(1) = a, \qquad \pi^{(3)}(2) = b, \qquad \pi^{(3)}(3) = a, \qquad \pi^{(3)}(4) = \mathbf{a}, \qquad \pi^{(3)}(5) = a$$

#### 4. Bon démarrage pour l'épisode suivant
D'après la table $Q$ seule, les paires encore à **$0$** — **`(3, b)`** ou **`(5, b)`** *(ou `(1, b)` si l'on ne sait pas qu'elle n'existe pas)* — n'ont probablement jamais été explorées. Il est donc judicieux de démarrer par `(3, b)` ou `(5, b)` pour favoriser l'**exploration** et vérifier si elles ne mènent pas à de meilleures récompenses.

#### 5. Une étape de Policy Iteration à partir de $\pi^{(3)}$
Sous $\pi^{(3)}$, les états $3$ et $4$ bouclent ensemble : $3 \xrightarrow{a, 20} 4 \xrightarrow{a, 80} 3$. Calculons les valeurs exactes $R(\pi^{(3)}, s)$ :
- $R(3) = 20 + 0.9\,R(4)$ et $R(4) = 80 + 0.9\,R(3) \implies R(3) = 20 + 0.9(80 + 0.9\,R(3)) = 92 + 0.81\,R(3) \implies 0.19\,R(3) = 92$ :
  - $R(3) = \frac{92}{0.19} \approx \mathbf{484.21}$
  - $R(4) = 80 + 0.9 \times 484.21 \approx \mathbf{515.79}$
  - $R(2) = 50 + 0.9 \times 484.21 \approx \mathbf{485.79}$
  - $R(1) = 30 + 0.9 \times 485.79 \approx \mathbf{467.21}$
  - $R(5) = 10 + 0.9 \times 484.21 \approx \mathbf{445.79}$

On compare maintenant $Q(\pi^{(3)}, s, a) = r + 0.9\,R(s')$ pour chaque action possible :
- État `1` : seule action `a` ($467.21$) $\to$ reste `a`.
- État `2` : `a` $\to 40 + 0.9(445.79) = 441.21$ vs `b` $\to 50 + 0.9(484.21) = 485.79$ $\to$ reste `b`.
- État `3` : `a` $\to 20 + 0.9(515.79) = 484.21$ vs `b` $\to 10 + 0.9(485.79) = 447.21$ $\to$ reste `a`.
- État `4` : `a` $\to 80 + 0.9(484.21) = 515.79$ vs `b` $\to 30 + 0.9(467.21) = 450.49$ $\to$ reste `a`.
- **État `5`** : `a` $\to 10 + 0.9(484.21) = 445.79$ vs **`b` $\to 20 + 0.9(515.79) = \mathbf{484.21}$** $\to$ **change pour `b` !**

La politique change uniquement pour l'**état `5`** (qui passe de `a` à **`b`**) : $(1\to a,\; 2\to b,\; 3\to a,\; 4\to a,\; 5\to \mathbf{b})$.

</details>

---

## Exercice 5 — Labyrinthe des salles au trésor *(Annale 2023–2024 Ex 2)*

Un agent explore des salles reliées par des portes (au max 4 portes : `N, S, E, O`) depuis une salle $S_0$ pour trouver la **salle au trésor** le plus vite possible. Chaque transition prend un temps fixe qui ne dépend que de la salle de départ et de la porte choisie.

On observe les 3 essais suivants (chaque triplet est `(salle, porte, temps)`) :
- **Essai 1** : $(S_0, N, 10)\; (S_1, N, 20)\; (S_2, E, 10)\; (S_3, S, 50) \to \text{Trésor trouvé}$
- **Essai 2** : $(S_0, E, 10)\; (S_4, N, 50)\; (S_5, E, 10) \to \text{Trésor trouvé}$
- **Essai 3** : $(S_0, N, 10)\; (S_1, E, 20) \to S_5$, arrêt aléatoire

### Questions
1. Poser le problème comme un problème de renforcement (états, actions, récompenses). Est-il déterministe ? Faut-il donner une récompense à la découverte du trésor ? Expliquer.
2. Dessiner le graphe de transition des états rencontrés.
3. Calculer la table $Q$ après les 3 essais avec la mise à jour simple $Q(s, a) \leftarrow r + \gamma \max_{a'} Q(s', a')$ et $\gamma = 0.8$ (préciser l'initialisation choisie).
4. Quelle est la politique optimale sur la base de cette table ?
5. Refaire le calcul avec **rétropropagation** (mise à jour à la fin de chaque essai en partant de la dernière transition, en gardant les parties entières). La politique optimale change-t-elle ?

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 5)</strong></summary>

#### 1. Modélisation en MDP
- **États** : la salle courante $S_i$ (dont un état terminal `Trésor`).
- **Actions** : les portes disponibles dans chaque salle, sous-ensemble de $\{N, S, E, O\}$.
- **Récompenses** : comme on veut **minimiser le temps**, chaque déplacement de durée $t$ donne une récompense négative **$r = -t$**.
- **Déterministe ?** **Oui**, car le temps et la salle d'arrivée ne dépendent que de la salle de départ et de la porte choisie.
- **Récompense pour le trésor ?** **Oui, c'est fortement recommandé** (par ex. **$+100$** ou **$+200$** à l'arrivée au trésor) ! Pourquoi ? Si toutes les récompenses sont strictement négatives et que la table $Q$ est initialisée à $0$, l'agent qui maximise $Q$ préférera toujours une porte inconnue (à $0$) plutôt qu'un chemin connu vers le trésor (négatif), ou risquera de tourner en rond si $\gamma < 1$ ! *(On traite ci-dessous le cas avec bonus Trésor = $+100$, puis on indique aussi les résultats si Trésor = $0$.)*

#### 2. Graphe de transitions
- $S_0 \xrightarrow{N,\,-10} S_1$, $S_0 \xrightarrow{E,\,-10} S_4$
- $S_1 \xrightarrow{N,\,-20} S_2$, $S_1 \xrightarrow{E,\,-20} S_5$
- $S_2 \xrightarrow{E,\,-10} S_3 \xrightarrow{S,\,-50\,(+100)} \text{Trésor}$
- $S_4 \xrightarrow{N,\,-50} S_5 \xrightarrow{E,\,-10\,(+100)} \text{Trésor}$

#### 3 & 4. Table $Q$ sans rétropropagation ($\gamma = 0.8$, initialisation $Q = 0$, bonus Trésor = $+100$)
*(Les transitions vers `Trésor` ont $r = -\text{temps} + 100$ et $\max Q(\text{Trésor}) = 0$.)*
- **Essai 1** :
  - $Q(S_0, N) = -10 + 0.8(0) = -10$
  - $Q(S_1, N) = -20 + 0.8(0) = -20$
  - $Q(S_2, E) = -10 + 0.8(0) = -10$
  - $Q(S_3, S) = (-50 + 100) + 0 = \mathbf{50}$
- **Essai 2** :
  - $Q(S_0, E) = -10$
  - $Q(S_4, N) = -50$
  - $Q(S_5, E) = (-10 + 100) + 0 = \mathbf{90}$
- **Essai 3** :
  - $Q(S_0, N) = -10 + 0.8 \max(-20, 0) = -10$ *(ou $-10$ avec les portes connues ; $Q(S_1, E)$ vaut encore $0$ avant le pas suivant)*
  - $Q(S_1, E) = -20 + 0.8 \times Q(S_5, E) = -20 + 0.8 \times 90 = \mathbf{52}$

**Politique optimale (sans rétroprop)** : en $S_0$, égalité entre $N$ ($-10$) et $E$ ($-10$) ; en $S_1 \to E$ ($52 > -20$) ; en $S_2 \to E$ ; $S_3 \to S$ ; $S_4 \to N$ ; $S_5 \to E$.

#### 5. Avec rétropropagation (parties entières, bonus Trésor = $+100$)
- **Fin Essai 1** (de la fin au début) :
  - $Q(S_3, S) = -50 + 100 = \mathbf{50}$
  - $Q(S_2, E) = -10 + 0.8(50) = \mathbf{30}$
  - $Q(S_1, N) = -20 + 0.8(30) = \mathbf{4}$
  - $Q(S_0, N) = -10 + 0.8(4) = -6.8 \to \mathbf{-6}$
- **Fin Essai 2** :
  - $Q(S_5, E) = -10 + 100 = \mathbf{90}$
  - $Q(S_4, N) = -50 + 0.8(90) = \mathbf{22}$
  - $Q(S_0, E) = -10 + 0.8(22) = 7.6 \to \mathbf{7}$
- **Fin Essai 3** :
  - $Q(S_1, E) = -20 + 0.8(90) = \mathbf{52}$
  - $Q(S_0, N) = -10 + 0.8 \max(4, 52) = -10 + 0.8(52) = 31.6 \to \mathbf{31}$

**Nouvelle politique optimale** : **OUI, elle change en $S_0$ !** Maintenant $Q(S_0, N) = 31 > Q(S_0, E) = 7$, donc l'agent a découvert le raccourci optimal $S_0 \xrightarrow{N} S_1 \xrightarrow{E} S_5 \xrightarrow{E} \text{Trésor}$ (temps total $= 10 + 20 + 10 = 40$, bien meilleur que $90$ ou $70$ !).

*(Remarque : si on prend Trésor $= 0$ et qu'on ne considère que les portes observées dans le graphe, avec rétropropagation on trouve $Q(S_5, E) = -10$, $Q(S_1, E) = -28$, $Q(S_0, N) = -32$ vs $Q(S_4, N) = -58$, $Q(S_0, E) = -56$ : la même politique optimale $S_0 \to N \to S_1 \to E \to S_5 \to E$ ressort quand même !)*

</details>

---

## Exercice 6 — Modélisation RL : le bâton sur chariot (CartPole) *(Annale 2023–2024 Ex 3)*

On veut maintenir en équilibre le plus longtemps possible un bâton articulé sur un petit chariot qui peut être poussé à gauche ou à droite avec toujours la même force. Le chariot démarre immobile avec un angle de $0^\circ$, entre deux butées en $\pm P$. Le bâton est considéré « tombé » si $|\theta| > 30^\circ$.

### Questions
Définir le problème en tant que problème de renforcement :
1. Qu'est-ce qu'un état et quelles sont ses valeurs possibles ?
2. Quelles sont les actions ?
3. Proposer une fonction de récompense (justifier).
4. Poser les conditions de fin d'un essai (épisode) pour échantillonner le modèle.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 6)</strong></summary>

1. **États $S$** *(variables continues — attention à la propriété de Markov !)* :  
   Un état doit être un quadruplet $(x, \dot{x}, \theta, \dot{\theta})$ :
   - $x \in [-P, P]$ : position horizontale du chariot ;
   - $\dot{x} \in \mathbb{R}$ : vitesse horizontale du chariot ;
   - $\theta \in [-30^\circ, +30^\circ]$ (ou $[-\frac{\pi}{6}, +\frac{\pi}{6}]$ rad) : angle du bâton par rapport à la verticale ;
   - $\dot{\theta} \in \mathbb{R}$ : vitesse angulaire du bâton.  
   *(Pourquoi inclure les vitesses $\dot{x}, \dot{\theta}$ ? Sans elles, deux situations ayant le même angle $\theta = 10^\circ$ — l'une où le bâton est en train de tomber et l'autre où il se redresse — seraient indiscernables, ce qui violerait l'hypothèse de Markov ! Si l'on veut utiliser du Q-learning tabulaire, il faudra discrétiser ces variables.)*

2. **Actions $A$** :  
   Deux actions discrètes : `{Pousser à gauche, Pousser à droite}` *(éventuellement une 3e action `Ne rien faire`, mais l'énoncé indique « poussé vers la droite ou la gauche avec la même force » $\implies 2$ actions)*.

3. **Fonction de récompense $r$** *(plusieurs choix valides, à justifier)* :
   - **Choix standard (simple et efficace)** : **$+1$** à chaque pas de temps où le bâton reste en équilibre ($|\theta| \le 30^\circ$ et $|x| < P$), et **$0$** (ou une pénalité négative comme **$-100$**) en cas d'échec (chute ou butée).  
   - *Justification* : maximiser la somme des récompenses revient directement à maintenir le bâton en équilibre le plus longtemps possible.

4. **Conditions de fin d'un épisode** :
   - **Échec (chute)** : $|\theta| > 30^\circ$ ;
   - **Échec (sortie de piste)** : $|x| \ge P$ (le chariot atteint une butée) ;
   - **Limite de temps $T_{\max}$** *(très important !)* : si l'agent réussit parfaitement à tenir l'équilibre, l'épisode ne s'arrêterait jamais sans une borne maximale de pas de temps $T_{\max}$ (ex. $500$ pas).

</details>

---

## Exercice 7 — Frozen Lake : Q-learning, rétropropagation et design des récompenses *(Annale 2024–2025 Ex 2)*

On considère la grille `Frozen Lake` $4 \times 4$ numérotée de `1` (haut-gauche) à `16` (bas-droite = **trésor**, état terminal). Les trous (états terminaux) sont en cases `6`, `8`, `12`, `13`. Actions : `H, B, G, D` (sans possibilité de sortir de la grille). Table $Q$ initialisée à `0`. Mise à jour simple : $Q(s, a) \leftarrow r + \gamma \max_{a'} Q(s', a')$.

On observe les 3 essais suivants :
- **Essai 1** : $(1, B, 5, B, 9, D, 10, B, 14, D, 15, D, 16)$
- **Essai 2** : $(1, D, 2, B, 6)$
- **Essai 3** : $(1, B, 5, B, 9, B, 13)$

### Questions
1. Récompenses = `0` partout sauf arrivée en `16` qui vaut `1` :
   - Quelles sont les valeurs de $Q$ non nulles après l'Essai 1 (sans rétropropagation) ? Et après l'Essai 2 seul ?
   - Avec **rétropropagation** après l'Essai 1 et $\gamma = 1$, quelles sont les valeurs non nulles ?
   - Même question avec **rétropropagation** et $\gamma = 0.8$ (donner seulement les transitions depuis les états `10`, `14` et `15`).
2. Sans rétropropagation, combien de fois faudrait-il répéter exactement l'Essai 1 pour obtenir une valeur non nulle à partir de l'état `1` ? Pour quelle action et quelle valeur ?
3. On change les récompenses : **`-1`** pour toute action n'amenant pas en `16`, et **`+1`** pour l'arrivée en `16`, avec $\gamma = 1$.
   - Donner les entrées mises à jour pendant l'Essai 1 (sans rétropropagation, puis avec rétropropagation).
   - Si on fait ensuite l'Essai 3, quelles valeurs changent ?
   - Quelle serait alors l'action optimale depuis l'état `1` si on redémarrait un nouvel essai ?
4. Faudrait-il changer les récompenses des transitions amenant dans `16` ? Et celles amenant dans les trous ? Pourquoi ?

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 7)</strong></summary>

#### 1. Récompenses `0` partout et `+1` en `16`
- **Essai 1 sans rétropropagation** : une seule valeur non nulle : **$Q(15, D) = 1$** (toutes les transitions précédentes arrivent sur un état où $Q = 0$).
- **Essai 2 seul** : **aucune** valeur non nulle (l'agent tombe dans le trou `6` avec récompense `0`).
- **Essai 1 avec rétropropagation ($\gamma = 1$)** : on remonte depuis `(15, D)` jusqu'à `(1, B)` — les **6 transitions** de l'Essai 1 valent toutes **`1`** :
  $$Q(15,D) = Q(14,D) = Q(10,B) = Q(9,D) = Q(5,B) = Q(1,B) = \mathbf{1}$$
- **Essai 1 avec rétropropagation ($\gamma = 0.8$)** :
  - $Q(15, D) = 1$
  - $Q(14, D) = 0 + 0.8 \times 1 = \mathbf{0.8}$
  - $Q(10, B) = 0 + 0.8 \times 0.8 = \mathbf{0.64}$

#### 2. Répétitions sans rétropropagation
L'Essai 1 comporte **6 transitions** (`1→5→9→10→14→15→16`). À chaque répétition sans rétropropagation, l'information recule d'exactement **1 transition** :
- Essai 1 : $Q(15,D) = 1$ ; Essai 2 : $Q(14,D) = \gamma$ ; $\dots$ ; **Essai 6** : **$Q(1, B)$** devient non nul !
- Il faut donc **6 répétitions**, pour l'action **`B` (Bas)**, qui prend la valeur **$\gamma^5$** (soit $1$ si $\gamma = 1$, ou $0.8^5 = 0.32768$ si $\gamma = 0.8$).

#### 3. Récompenses `-1` (hors 16) et `+1` (en 16), $\gamma = 1$ *(ATTENTION AU PIÈGE DU MAX AVEC LES 0 !)*
Dans chaque case non terminale, les actions non encore explorées valent toujours **$0$** dans la table $Q$ !
- **Essai 1 sans rétropropagation** :
  - $Q(1,B) = -1$, $Q(5,B) = -1$, $Q(9,D) = -1$, $Q(10,B) = -1$, $Q(14,D) = -1$, et **$Q(15,D) = +1$**.
- **Essai 1 avec rétropropagation** :
  - $(15, D) \to 16$ : $Q(15, D) = \mathbf{+1}$
  - $(14, D) \to 15$ : $Q(14, D) = -1 + 1 \times \max Q(15, \cdot) = -1 + 1 = \mathbf{0}$ *(reste donc à `0` !)*
  - $(10, B) \to 14$ : en $14$, toutes les actions valent $0 \implies \max = 0 \implies Q(10, B) = -1 + 0 = \mathbf{-1}$
  - $(9, D) \to 10$ : en $10$, les actions $H, G, D$ valent encore $0$ (et $B$ vaut $-1$), donc **$\max Q(10, \cdot) = 0$** $\implies Q(9, D) = -1 + 0 = \mathbf{-1}$
  - De même : $Q(5, B) = \mathbf{-1}$ et $Q(1, B) = \mathbf{-1}$.
- **Puis Essai 3** $(1, B, 5, B, 9, B, 13)$ :
  - Dans les deux cas (avec ou sans rétroprop), **seule la valeur $Q(9, B)$ change** : elle passe de $0$ à **$-1$** ! (`(5, B)` et `(1, B)` restent à $-1$ car en `9` et `5` il reste des actions non explorées à $0$, donc le $\max$ vaut toujours $0$.)
- **Action optimale depuis `1`** : on a $Q(1, B) = -1$ et $Q(1, D) = 0$ (non explorée). L'action optimale est donc **`D` (Droite)** !

#### 4. Faut-il changer les récompenses de `16` et des trous ?
- **Pour le trésor (`16`) : OUI !** Avec $+1$ seulement contre $-1$ par pas, un chemin de 6 pas rapporte $-5 + 1 = -4 < 0$ : l'agent perd des points en allant au trésor ! Il faut une récompense **nettement plus grande** que le nombre de pas nécessaires (ex. **`+10` ou `+100`**).
- **Pour les trous : OUI !** Si tomber dans un trou ne coûte que `-1` et **termine immédiatement l'épisode**, l'agent peut apprendre à **se jeter volontairement dans le trou le plus proche** pour arrêter d'accumuler les `-1` à chaque pas ! Il faut donc donner aux trous une **grosse pénalité négative** (ex. **`-10` ou `-100`**).

</details>

---

## Exercice 8 — Bonus : Q-learning déterministe vs stochastique ($\alpha$) *(Cours Slide 79 + variante)*

On considère un MDP à 4 états $\{A, B, C, D\}$ et 2 actions $\{a, b\}$ :
- $A$ : `a → (B, 10)`, `b → (C, 20)`
- $B$ : `a → (C, 20)`, `b → (D, 50)`
- $C$ : `a → (B, 60)`, `b → (D, 30)`
- $D$ : `a → (A, 70)`, `b → (B, 50)`

Estimation initiale de $Q$ :

| $Q(s, a)$ | **A** | **B** | **C** | **D** |
| :--- | :-: | :-: | :-: | :-: |
| **a** | $10$ | $20$ | $60$ | $70$ |
| **b** | $0$ | $50$ | $30$ | $50$ |

### Questions
1. Donner la politique optimale $\pi^*$ définie par cette table $Q$.
2. Appliquer Q-learning **déterministe** ($\gamma = 0.9$) pour la séquence d'actions `{b, a}` en partant de $D$. Donner la nouvelle table $Q$ et la nouvelle politique optimale.
3. *(Variante stochastique)* Refaire la question 2 en supposant l'environnement **non déterministe**, avec un taux d'apprentissage **$\alpha = 0.5$** et la règle $Q(s, a) \leftarrow (1-\alpha)Q(s, a) + \alpha(r + \gamma \max_{a'} Q(s', a'))$.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 8)</strong></summary>

#### 1. Politique initiale
$$\pi^*(A) = a, \qquad \pi^*(B) = b, \qquad \pi^*(C) = a, \qquad \pi^*(D) = a$$

#### 2. Q-learning déterministe ($\gamma = 0.9$, depuis $D$, séquence `{b, a}`)
- **Pas 1** : $(D, b) \xrightarrow{50} B$, $\max Q(B, \cdot) = \max(20, 50) = 50$ :
  $$Q(D, b) \leftarrow 50 + 0.9 \times 50 = \mathbf{95}$$
- **Pas 2** : $(B, a) \xrightarrow{20} C$, $\max Q(C, \cdot) = \max(60, 30) = 60$ :
  $$Q(B, a) \leftarrow 20 + 0.9 \times 60 = \mathbf{74}$$
- **Nouvelle politique optimale** : $B$ passe à `a` ($74 > 50$) et $D$ passe à `b` ($95 > 70$) :
  $$\pi^*(A) = a, \qquad \pi^*(B) = \mathbf{a}, \qquad \pi^*(C) = a, \qquad \pi^*(D) = \mathbf{b}$$

#### 3. Variante stochastique ($\alpha = 0.5$, $\gamma = 0.9$)
- **Pas 1** : $(D, b) \xrightarrow{50} B$ :
  - Cible $= 50 + 0.9 \times 50 = 95$, ancienne valeur $Q(D, b) = 50$ :
  $$Q(D, b) \leftarrow 0.5 \times 50 + 0.5 \times 95 = \mathbf{72.5}$$
- **Pas 2** : $(B, a) \xrightarrow{20} C$ :
  - Cible $= 20 + 0.9 \times 60 = 74$, ancienne valeur $Q(B, a) = 20$ :
  $$Q(B, a) \leftarrow 0.5 \times 20 + 0.5 \times 74 = \mathbf{47}$$
- **Nouvelle politique** : $D$ bascule bien vers `b` ($72.5 > 70$), mais $B$ **reste à `b`** ($47 < 50$) car le taux d'apprentissage $\alpha = 0.5$ amortit la mise à jour !

</details>
