# Fiche d'Exercices Corrigés — Modèles de Markov Cachés (HMM)

**Matière** : Apprentissage Automatique 2 (`KINX9AB1`) — M2 IAFA / IMA  
**Objectif** : Maîtriser 100 % des types de questions susceptibles de tomber à l'examen final (TD + Annales 2022–2025 + Sujet blanc inédit 100 % HMM).

> **Conseil d'entraînement** : faites chaque exercice sur papier (calculatrice simple) **avant** de déplier le corrigé. Portez une attention particulière à la **convention matricielle** ($a_{ij} = P(y_j \mid y_i)$ vs $a_{ij} = P(y_i \mid y_j)$) indiquée dans chaque énoncé !

---

## Exercice 1 — Apprentissage supervisé (MLE) : POS-tagging *(type TD 1)*

On dispose du corpus suivant de 3 phrases étiquetées pour entraîner un HMM de *Part-Of-Speech tagging* :

1. `Arturo/PROPN est/AUX un/DET petit/ADJ corbeau/NOUN qui/PRON s'/PRON ennuie/VERB ./PUNCT`
2. `Il/PRON décide/VERB d'/ADP aller/VERB visiter/VERB le/DET monde/NOUN ./PUNCT`
3. `Il/PRON arrive/VERB dans/ADP un/DET pays/NOUN où/ADV tout/PRON est/AUX blanc/ADJ ./PUNCT`

### Questions
1. Combien d'observations distinctes ($M$) et d'états cachés distincts ($N$) faut-il considérer ?
2. Donner les dimensions des matrices de transition $A$ et d'émission $B$ (préciser à quoi correspondent lignes et colonnes selon la convention choisie). Estimer par maximum de vraisemblance les probabilités $P(\text{VERB} \mid \text{VERB})$ et $P(\text{"Il"} \mid \text{PRON})$.
3. Estimer le vecteur de probabilités initiales $\boldsymbol{\pi}$.
4. Donner l'expression de la probabilité de la première phrase **sachant** la séquence d'états associée, puis l'expression de la **probabilité jointe** de cette phrase et de ses états.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 1)</strong></summary>

#### 1. Nombre d'observations et d'états
- **Observations (mots distincts)** : on compte 27 occurrences totales dans les 3 phrases. Les doublons sont `.` (3 fois $\to$ -2), `est` (2 fois $\to$ -1), `un` (2 fois $\to$ -1), `Il` (2 fois $\to$ -1).  
  Il y a donc **$M = 22$ observations distinctes** :  
  `{Arturo, est, un, petit, corbeau, qui, s', ennuie, ., Il, décide, d', aller, visiter, le, monde, arrive, dans, pays, où, tout, blanc}`.
- **États cachés (tags syntaxiques distincts)** : **$N = 10$ états distincts** :  
  `{PROPN, AUX, DET, ADJ, NOUN, PRON, VERB, PUNCT, ADP, ADV}`.

#### 2. Dimensions de $A$ et $B$, et estimations MLE
- **Matrice de transition $A$** : dimension **$10 \times 10$** ($N \times N$).
  - En convention TD ($a_{ij} = P(y_j \mid y_i)$) : ligne = état courant $y_i$, colonne = état suivant $y_j$.
  - En convention annales ($a_{ij} = P(y_i \mid y_j)$) : colonne = état courant $y_j$, ligne = état suivant $y_i$.
- **Matrice d'émission $B$** :
  - En convention TD ($b_{ij} = P(x_j \mid y_i)$) : dimension **$10 \times 22$** ($N \times M$, lignes = états, colonnes = mots).
  - En convention annales ($b_{ij} = P(x_i \mid y_j)$) : dimension **$22 \times 10$** ($M \times N$, lignes = mots, colonnes = états).
- **Calcul de $P(\text{VERB} \mid \text{VERB})$** :  
  On recense toutes les occurrences de `VERB` qui ont un mot suivant :
  - `ennuie` (VERB $\to$ PUNCT)
  - `décide` (VERB $\to$ ADP)
  - `aller` (VERB $\to$ **VERB**)
  - `visiter` (VERB $\to$ DET)
  - `arrive` (VERB $\to$ ADP)  
  Il y a 5 transitions sortant de `VERB`, dont 1 seule vers `VERB` (`aller` $\to$ `visiter`) :
  $$P(\text{VERB} \mid \text{VERB}) = \frac{1}{5} = 0.2$$
- **Calcul de $P(\text{"Il"} \mid \text{PRON})$** :  
  L'état `PRON` apparaît 5 fois dans le corpus : `qui`, `s'`, `Il`, `Il`, `tout`. Le mot `"Il"` est émis 2 fois :
  $$P(\text{"Il"} \mid \text{PRON}) = \frac{2}{5} = 0.4$$

#### 3. Vecteur de probabilités initiales $\boldsymbol{\pi}$
Sur les 3 phrases : 1 commence par `PROPN` (`Arturo`) et 2 commencent par `PRON` (`Il`, `Il`).  
Le vecteur $\boldsymbol{\pi}$ est de taille 10 :
$$\pi_{\text{PROPN}} = \frac{1}{3}, \qquad \pi_{\text{PRON}} = \frac{2}{3}, \qquad \pi_s = 0 \text{ pour les 8 autres états.}$$

#### 4. Probabilité de la première phrase
Notons $O = (\text{Arturo}, \text{est}, \dots, .)$ et $S = (\text{PROPN}, \text{AUX}, \dots, \text{PUNCT})$.
- **Probabilité conditionnelle** $P(O \mid S)$ (par indépendance conditionnelle des observations sachant leur état) :
  $$P(O \mid S) = P(\text{Arturo}\mid\text{PROPN}) \cdot P(\text{est}\mid\text{AUX}) \cdot P(\text{un}\mid\text{DET}) \cdot P(\text{petit}\mid\text{ADJ}) \cdot P(\text{corbeau}\mid\text{NOUN}) \cdot P(\text{qui}\mid\text{PRON}) \cdot P(\text{s'}\mid\text{PRON}) \cdot P(\text{ennuie}\mid\text{VERB}) \cdot P(\text{.}\mid\text{PUNCT})$$
- **Probabilité jointe** $P(O, S) = P(S)\,P(O \mid S)$ (bonus) :
  $$\begin{aligned}
  P(O, S) =\;& \pi_{\text{PROPN}}\, P(\text{Arturo}\mid\text{PROPN}) \cdot P(\text{AUX}\mid\text{PROPN})\, P(\text{est}\mid\text{AUX}) \cdot P(\text{DET}\mid\text{AUX})\, P(\text{un}\mid\text{DET}) \\
  &\cdot P(\text{ADJ}\mid\text{DET})\, P(\text{petit}\mid\text{ADJ}) \cdot P(\text{NOUN}\mid\text{ADJ})\, P(\text{corbeau}\mid\text{NOUN}) \cdot P(\text{PRON}\mid\text{NOUN})\, P(\text{qui}\mid\text{PRON}) \\
  &\cdot P(\text{PRON}\mid\text{PRON})\, P(\text{s'}\mid\text{PRON}) \cdot P(\text{VERB}\mid\text{PRON})\, P(\text{ennuie}\mid\text{VERB}) \cdot P(\text{PUNCT}\mid\text{VERB})\, P(\text{.}\mid\text{PUNCT})
  \end{aligned}$$

</details>

---

## Exercice 2 — Tennis ou Canapé : Forward, Viterbi, Backward et Posterior *(TD 1 Ex 2 + Cours)*

On modélise les activités d'un ami en fonction de la météo cachée :
- **États cachés** : Soleil ($y_0$) et Nuage ($y_1$).
- **Observations** : Canapé ($x_0$) et Tennis ($x_1$).
- **Transitions** : $P(y_0 \mid y_0) = 0.7$, $P(y_1 \mid y_0) = 0.3$, $P(y_0 \mid y_1) = 0.6$, $P(y_1 \mid y_1) = 0.4$.
- **Émissions** : $P(x_0 \mid y_0) = 0.4$, $P(x_1 \mid y_0) = 0.6$, $P(x_0 \mid y_1) = 0.7$, $P(x_1 \mid y_1) = 0.3$.

### Questions
1. Donner les matrices $A = [a_{ij}]$ avec $a_{ij} = P(y_j \mid y_i)$ et $B = [b_{ij}]$ avec $b_{ij} = P(x_j \mid y_i)$ *(attention : convention TD !)*.
2. Calculer la distribution stationnaire des états $\boldsymbol{\pi} = [P(y_0), P(y_1)]$.
3. On observe la séquence de longueur 3 : **Tennis, Tennis, Canapé**, soit $O = (x_1, x_1, x_0)$. Combien de séquences d'états pourraient générer cette séquence ?
4. Calculer la probabilité jointe $p(y_1, x_1, y_0, x_1, y_0, x_0)$.
5. Appliquer l'algorithme **Forward** pour calculer $P(x_1, x_1, x_0)$.
6. *(Bonus examen)* Appliquer **Viterbi** sur la même séquence $(x_1, x_1, x_0)$ pour trouver la meilleure séquence d'états et son score Viterbi.
7. *(Bonus cours)* Appliquer **Backward** puis le **décodage a posteriori** sur $(x_1, x_1, x_0)$.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 2)</strong></summary>

#### 1. Matrices $A$ et $B$ (convention TD : lignes = état de départ)
$$A = \begin{pmatrix} 0.7 & 0.3 \\ 0.6 & 0.4 \end{pmatrix}, \qquad B = \begin{pmatrix} 0.4 & 0.6 \\ 0.7 & 0.3 \end{pmatrix}$$
*(Vérification : chaque ligne de $A$ et de $B$ somme bien à $1$.)*

#### 2. Distribution stationnaire $\boldsymbol{\pi}$
$$\begin{cases} P(y_0) = 0.7\,P(y_0) + 0.6\,P(y_1) \\ P(y_0) + P(y_1) = 1 \end{cases} \iff 0.3\,P(y_0) = 0.6\,P(y_1) \iff P(y_0) = 2\,P(y_1)$$
D'où $3\,P(y_1) = 1$, donc :
$$\boldsymbol{\pi} = \left[\frac{2}{3},\; \frac{1}{3}\right]$$

#### 3. Nombre de séquences d'états possibles
Toutes les probabilités de transition et d'émission étant strictement positives, pour $N = 2$ états et $T = 3$ pas de temps, il y a $N^T = 2^3 = \mathbf{8}$ séquences d'états possibles.

#### 4. Probabilité jointe $p(y_1, x_1, y_0, x_1, y_0, x_0)$
$$\begin{aligned}
p(y_1, x_1, y_0, x_1, y_0, x_0) &= \pi_1 \cdot P(x_1\mid y_1) \cdot P(y_0\mid y_1) \cdot P(x_1\mid y_0) \cdot P(y_0\mid y_0) \cdot P(x_0\mid y_0) \\
&= \frac{1}{3} \times 0.3 \times 0.6 \times 0.6 \times 0.7 \times 0.4 \\
&= 0.1 \times 0.36 \times 0.28 = \mathbf{0.01008}
\end{aligned}$$

#### 5. Algorithme Forward sur $O = (x_1, x_1, x_0)$
- **$t = 0$ ($O^0 = x_1$)** :
  - $\alpha^0(y_0) = \frac{2}{3} \times 0.6 = 0.4$
  - $\alpha^0(y_1) = \frac{1}{3} \times 0.3 = 0.1$
- **$t = 1$ ($O^1 = x_1$)** :
  - $\alpha^1(y_0) = P(x_1\mid y_0)\big[\alpha^0(y_0)P(y_0\mid y_0) + \alpha^0(y_1)P(y_0\mid y_1)\big] = 0.6 \times (0.4\times 0.7 + 0.1\times 0.6) = 0.6 \times 0.34 = 0.204$
  - $\alpha^1(y_1) = P(x_1\mid y_1)\big[\alpha^0(y_0)P(y_1\mid y_0) + \alpha^0(y_1)P(y_1\mid y_1)\big] = 0.3 \times (0.4\times 0.3 + 0.1\times 0.4) = 0.3 \times 0.16 = 0.048$
- **$t = 2$ ($O^2 = x_0$)** :
  - $\alpha^2(y_0) = P(x_0\mid y_0)\big[\alpha^1(y_0)P(y_0\mid y_0) + \alpha^1(y_1)P(y_0\mid y_1)\big] = 0.4 \times (0.204\times 0.7 + 0.048\times 0.6) = 0.4 \times (0.1428 + 0.0288) = 0.4 \times 0.1716 = 0.06864$
  - $\alpha^2(y_1) = P(x_0\mid y_1)\big[\alpha^1(y_0)P(y_1\mid y_0) + \alpha^1(y_1)P(y_1\mid y_1)\big] = 0.7 \times (0.204\times 0.3 + 0.048\times 0.4) = 0.7 \times (0.0612 + 0.0192) = 0.7 \times 0.0804 = 0.05628$

| État | $t=0$ ($x_1$) | $t=1$ ($x_1$) | $t=2$ ($x_0$) |
| :--- | :---: | :---: | :---: |
| $y_0$ (Soleil) | $0.4$ | $0.204$ | $0.06864$ |
| $y_1$ (Nuage) | $0.1$ | $0.048$ | $0.05628$ |

- **Terminaison** :
  $$P(x_1, x_1, x_0) = \alpha^2(y_0) + \alpha^2(y_1) = 0.06864 + 0.05628 = \mathbf{0.12492}$$

#### 6. Bonus : Algorithme de Viterbi sur $O = (x_1, x_1, x_0)$
- **$t = 0$ ($x_1$)** : $\delta^0(y_0) = 0.4$, $\delta^0(y_1) = 0.1$.
- **$t = 1$ ($x_1$)** :
  - $\delta^1(y_0) = 0.6 \times \max(\underbrace{0.4\times 0.7}_{0.28},\; \underbrace{0.1\times 0.6}_{0.06}) = 0.6 \times 0.28 = 0.168$, $\text{bp}^1(y_0) = y_0$.
  - $\delta^1(y_1) = 0.3 \times \max(\underbrace{0.4\times 0.3}_{0.12},\; \underbrace{0.1\times 0.4}_{0.04}) = 0.3 \times 0.12 = 0.036$, $\text{bp}^1(y_1) = y_0$.
- **$t = 2$ ($x_0$)** :
  - $\delta^2(y_0) = 0.4 \times \max(\underbrace{0.168\times 0.7}_{0.1176},\; \underbrace{0.036\times 0.6}_{0.0216}) = 0.4 \times 0.1176 = 0.04704$, $\text{bp}^2(y_0) = y_0$.
  - $\delta^2(y_1) = 0.7 \times \max(\underbrace{0.168\times 0.3}_{0.0504},\; \underbrace{0.036\times 0.4}_{0.0144}) = 0.7 \times 0.0504 = 0.03528$, $\text{bp}^2(y_1) = y_0$.
- **Terminaison & Backtracing** :
  - Score Viterbi : $P^*(O) = \max(0.04704, 0.03528) = \mathbf{0.04704}$.
  - $S_*^2 = y_0 \to S_*^1 = \text{bp}^2(y_0) = y_0 \to S_*^0 = \text{bp}^1(y_0) = y_0$.
  - Meilleure séquence : **$(y_0, y_0, y_0)$ = (Soleil, Soleil, Soleil)**.

#### 7. Bonus : Backward et Décodage a posteriori
- **Backward** :
  - $t = 2$ : $\beta^2(y_0) = 1$, $\beta^2(y_1) = 1$.
  - $t = 1$ ($O^2 = x_0$) :
    - $\beta^1(y_0) = 0.7 \times 0.4 \times 1 + 0.3 \times 0.7 \times 1 = 0.28 + 0.21 = 0.49$
    - $\beta^1(y_1) = 0.6 \times 0.4 \times 1 + 0.4 \times 0.7 \times 1 = 0.24 + 0.28 = 0.52$
  - $t = 0$ ($O^1 = x_1$) :
    - $\beta^0(y_0) = 0.7 \times 0.6 \times 0.49 + 0.3 \times 0.3 \times 0.52 = 0.2058 + 0.0468 = 0.2526$
    - $\beta^0(y_1) = 0.6 \times 0.6 \times 0.49 + 0.4 \times 0.3 \times 0.52 = 0.1764 + 0.0624 = 0.2388$
  - *(Vérification : $P(O) = 0.4 \times 0.2526 + 0.1 \times 0.2388 = 0.10104 + 0.02388 = 0.12492$ — identique à Forward !)*
- **Posterior** ($\gamma^t(y_i) = \frac{\alpha^t(y_i)\beta^t(y_i)}{P(O)}$) :
  - $t = 0$ : $\alpha^0\beta^0 = (0.10104,\; 0.02388) \implies \gamma^0 \approx (0.809,\; 0.191) \implies S_*^0 = y_0$
  - $t = 1$ : $\alpha^1\beta^1 = (0.09996,\; 0.02496) \implies \gamma^1 \approx (0.800,\; 0.200) \implies S_*^1 = y_0$
  - $t = 2$ : $\alpha^2\beta^2 = (0.06864,\; 0.05628) \implies \gamma^2 \approx (0.549,\; 0.451) \implies S_*^2 = y_0$
  - Séquence a posteriori : **$(y_0, y_0, y_0)$** (ici identique à Viterbi).

</details>

---

## Exercice 3 — Le fumeur et son humeur *(Annale 2022–2023)*

Un fumeur décide d'arrêter de fumer. La probabilité qu'il fume le jour $j+1$ s'il n'a pas fumé le jour $j$ est $\alpha$, et la probabilité qu'il ne fume pas le jour $j+1$ s'il a fumé le jour $j$ est $\beta$ ($\alpha, \beta$ indépendants de $j$).

### Partie 1 — Chaîne de Markov
1. Commenter la modélisation de ce problème par une chaîne de Markov ; donner son graphe et sa matrice de transition $A = [a_{ij}]$ avec **$a_{ij} = P(y_i \mid y_j)$** en prenant $y_0 = \text{fume}$ et $y_1 = \text{ne fume pas}$.
2. Calculer la probabilité $p_n$ qu'il ne fume pas le jour $n$, en fonction de $p_{n-1}, \alpha, \beta$. Quelle est la limite $\pi$ de $p_n$ quand $n \to +\infty$ ?

### Partie 2 — HMM
On n'observe plus s'il a fumé, mais uniquement son humeur le soir : bonne humeur ($x_0$) ou mauvaise humeur ($x_1$).
- S'il a fumé ($y_0$), il est de bonne humeur avec proba $0.7$.
- S'il n'a pas fumé ($y_1$), il est de bonne humeur avec proba $0.4$.
- On suppose $\alpha = 0.6$ et $\beta = 0.7$.

3. Représenter le graphe du HMM. Donner $A = [a_{ij}]$ avec $a_{ij} = P(y_i \mid y_j)$ et $B = [b_{ij}]$ avec $b_{ij} = P(x_i \mid y_j)$.
4. Calculer la distribution stationnaire $\boldsymbol{\pi} = [P(y_i)]_{i=0,1}$ avec **deux chiffres significatifs seulement**.
5. On observe la séquence de longueur 3 : mauvaise humeur, bonne humeur, bonne humeur, soit $O = (x_1, x_0, x_0)$. Combien de séquences d'états pourraient générer cette séquence ?
6. Appliquer l'algorithme de **Viterbi** sur $(x_1, x_0, x_0)$ pour déterminer la meilleure séquence d'états et le score Viterbi.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 3)</strong></summary>

#### Partie 1
1. **Commentaire, graphe et matrice $A$** :
   - **Hypothèses de modélisation** :
     - *Markov 1er ordre* : le fait de fumer le jour $j+1$ ne dépend que du jour $j$ (et non des jours précédents).
     - *Stationnarité* : $\alpha$ et $\beta$ sont constants dans le temps.
     - *Critique réaliste* : c'est une simplification ; en réalité, la probabilité de rechuter diminue généralement avec le nombre consécutif de jours sans fumer (dépendance d'ordre $> 1$ ou non-stationnarité).
   - **Transitions** :
     - $P(y_1 \mid y_0) = \beta \implies P(y_0 \mid y_0) = 1 - \beta$
     - $P(y_0 \mid y_1) = \alpha \implies P(y_1 \mid y_1) = 1 - \alpha$
   - **Matrice $A$** avec $a_{ij} = P(y_i \mid y_j)$ *(colonne $j$ = départ, ligne $i$ = arrivée)* :
     $$A = \begin{pmatrix} P(y_0\mid y_0) & P(y_0\mid y_1) \\ P(y_1\mid y_0) & P(y_1\mid y_1) \end{pmatrix} = \begin{pmatrix} 1-\beta & \alpha \\ \beta & 1-\alpha \end{pmatrix}$$
     *(Chaque colonne somme bien à $1$.)*

2. **Suite $p_n$ et limite $\pi$** :  
   Soit $p_n = P(S^n = y_1)$ (ne fume pas le jour $n$), donc $P(S^n = y_0) = 1 - p_n$. Par la loi des probabilités totales :
   $$\begin{aligned}
   p_n &= P(y_1 \mid y_1)\, p_{n-1} + P(y_1 \mid y_0)\, (1 - p_{n-1}) \\
   &= (1 - \alpha)p_{n-1} + \beta(1 - p_{n-1}) \\
   &= \beta + (1 - \alpha - \beta)\, p_{n-1}
   \end{aligned}$$
   Pour $0 < \alpha + \beta < 2$, on a $|1 - \alpha - \beta| < 1$, donc la suite converge vers son point fixe $\pi$ vérifiant :
   $$\pi = \beta + (1 - \alpha - \beta)\pi \iff (\alpha + \beta)\pi = \beta \iff \pi = \frac{\beta}{\alpha + \beta}$$

#### Partie 2
3. **Matrices numériques $A$ et $B$** ($\alpha = 0.6$, $\beta = 0.7$) :
   - $P(y_0\mid y_0) = 0.3$, $P(y_1\mid y_0) = 0.7$, $P(y_0\mid y_1) = 0.6$, $P(y_1\mid y_1) = 0.4$.
   - $P(x_0\mid y_0) = 0.7$, $P(x_1\mid y_0) = 0.3$, $P(x_0\mid y_1) = 0.4$, $P(x_1\mid y_1) = 0.6$.
   $$A = \begin{pmatrix} 0.3 & 0.6 \\ 0.7 & 0.4 \end{pmatrix}, \qquad B = \begin{pmatrix} P(x_0\mid y_0) & P(x_0\mid y_1) \\ P(x_1\mid y_0) & P(x_1\mid y_1) \end{pmatrix} = \begin{pmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}$$
   *(Graphe : deux nœuds $y_0, y_1$ avec boucles $0.3$ et $0.4$, arêtes $y_0 \to y_1$ ($0.7$) et $y_1 \to y_0$ ($0.6$), et flèches d'émission vers $x_0, x_1$ selon les colonnes de $B$.)*

4. **Distribution stationnaire $\boldsymbol{\pi}$ à 2 chiffres significatifs** :
   $$P(y_1) = \frac{\beta}{\alpha+\beta} = \frac{0.7}{0.6 + 0.7} = \frac{7}{13} \approx 0.5385 \approx \mathbf{0.54}$$
   $$P(y_0) = 1 - P(y_1) = \frac{6}{13} \approx 0.4615 \approx \mathbf{0.46}$$
   Donc $\boldsymbol{\pi} = [0.46,\; 0.54]$.

5. **Nombre de séquences d'états** : $N^T = 2^3 = \mathbf{8}$ séquences possibles.

6. **Algorithme de Viterbi sur $O = (x_1, x_0, x_0)$** *(avec $\boldsymbol{\pi} = [0.46, 0.54]$)* :
   - **$t = 0$ ($O^0 = x_1$)** :
     - $\delta^0(y_0) = \pi_0\,P(x_1\mid y_0) = 0.46 \times 0.3 = 0.138$
     - $\delta^0(y_1) = \pi_1\,P(x_1\mid y_1) = 0.54 \times 0.6 = 0.324$
   - **$t = 1$ ($O^1 = x_0$)** :
     - $\delta^1(y_0) = P(x_0\mid y_0) \max\big(\underbrace{0.138\times 0.3}_{0.0414},\; \underbrace{0.324\times 0.6}_{0.1944}\big) = 0.7 \times 0.1944 = 0.13608$, $\text{bp}^1(y_0) = y_1$
     - $\delta^1(y_1) = P(x_0\mid y_1) \max\big(\underbrace{0.138\times 0.7}_{0.0966},\; \underbrace{0.324\times 0.4}_{0.1296}\big) = 0.4 \times 0.1296 = 0.05184$, $\text{bp}^1(y_1) = y_1$
   - **$t = 2$ ($O^2 = x_0$)** :
     - $\delta^2(y_0) = P(x_0\mid y_0) \max\big(\underbrace{0.13608\times 0.3}_{0.040824},\; \underbrace{0.05184\times 0.6}_{0.031104}\big) = 0.7 \times 0.040824 = 0.0285768$, $\text{bp}^2(y_0) = y_0$
     - $\delta^2(y_1) = P(x_0\mid y_1) \max\big(\underbrace{0.13608\times 0.7}_{0.095256},\; \underbrace{0.05184\times 0.4}_{0.020736}\big) = 0.4 \times 0.095256 = 0.0381024$, $\text{bp}^2(y_1) = y_0$

   | État | $t=0$ ($x_1$) | $t=1$ ($x_0$) | $t=2$ ($x_0$) |
   | :--- | :---: | :---: | :---: |
   | $y_0$ (fume) | $0.138$ | $0.13608$ (bp: $y_1$) | $0.0285768$ (bp: $y_0$) |
   | $y_1$ (ne fume pas) | $0.324$ | $0.05184$ (bp: $y_1$) | **$0.0381024$** (bp: $y_0$) |

   - **Terminaison & Backtracing** :
     - **Score Viterbi** : $P^*(O) = \max(0.0285768, 0.0381024) = \mathbf{0.0381024}$ *(avec $\boldsymbol{\pi}$ exacte $[\frac{6}{13}, \frac{7}{13}]$, on trouve le même chemin et $P^*(O) \approx 0.03799$)*.
     - $S_*^2 = y_1 \to S_*^1 = \text{bp}^2(y_1) = y_0 \to S_*^0 = \text{bp}^1(y_0) = y_1$.
     - **Meilleure séquence d'états** : **$(y_1, y_0, y_1)$** = *(ne fume pas, fume, ne fume pas)*.
     - *Vérification directe* : $0.54 \times 0.6 \times 0.6 \times 0.7 \times 0.7 \times 0.4 = 0.0381024$. Exact !

</details>

---

## Exercice 4 — Un HMM au casino *(Annale 2023–2024 + bonus Forward)*

Au casino, un croupier alterne entre un dé **normal** ($y_0$) et un dé **biaisé** ($y_1$). On observe le résultat $x \in \{1, 2, 3, 4, 5, 6\}$ :
- Pour le dé normal ($y_0$), les 6 faces sont équiprobables.
- Pour le dé biaisé ($y_1$), la probabilité d'obtenir `6` est **cinq fois plus grande** que celle d'obtenir l'un des cinq autres chiffres (qui sont équiprobables entre eux).
- Transitions : si le dé normal est utilisé, il est conservé au lancer suivant dans $70\,\%$ des cas ; pour le dé biaisé, il est conservé dans $60\,\%$ des cas.
- Initialisation : au début d'une série, le dé normal est utilisé dans $60\,\%$ des cas.

### Questions
1. Représenter le graphe du HMM. Donner $A = [a_{ij}]$ avec $a_{ij} = P(y_i \mid y_j)$, $B = [b_{ij}]$ avec $b_{ij} = P(x_i \mid y_j)$, et $\boldsymbol{\pi}$.
2. On observe la séquence de longueur 3 : $O = (2, 6, 6)$. Combien de séquences d'états pourraient générer cette séquence ?
3. Appliquer **Viterbi** sur $(2, 6, 6)$ pour trouver la meilleure séquence d'états et son score Viterbi.
4. *(Bonus)* Calculer $P(2, 6, 6)$ par l'algorithme **Forward** et comparer avec le score Viterbi.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 4)</strong></summary>

#### 1. Paramètres du HMM (convention annale : colonnes = état de départ)
- **Calcul des émissions du dé biaisé ($y_1$)** :  
  Soit $p = P(k \mid y_1)$ pour $k \in \{1, 2, 3, 4, 5\}$. Alors $P(6 \mid y_1) = 5p$.  
  Comme la somme vaut 1 : $5p + 5p = 10p = 1 \implies p = \frac{1}{10} = 0.1$ et $P(6 \mid y_1) = 0.5$.
- **Vecteur initial** : $\boldsymbol{\pi} = [0.6,\; 0.4]$.
- **Matrice de transition $A$** ($2 \times 2$, colonne $j$ = état précédent) :
  $$A = \begin{pmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}$$
- **Matrice d'observation $B$** ($6 \times 2$, lignes = faces $1 \dots 6$, colonnes = $y_0, y_1$) :
  $$B = \begin{pmatrix} 1/6 & 0.1 \\ 1/6 & 0.1 \\ 1/6 & 0.1 \\ 1/6 & 0.1 \\ 1/6 & 0.1 \\ 1/6 & 0.5 \end{pmatrix}$$

#### 2. Nombre de séquences d'états
$N^T = 2^3 = \mathbf{8}$ séquences possibles.

#### 3. Algorithme de Viterbi sur $O = (2, 6, 6)$
- **$t = 0$ ($O^0 = 2$)** :
  - $\delta^0(y_0) = 0.6 \times \frac{1}{6} = 0.1$
  - $\delta^0(y_1) = 0.4 \times 0.1 = 0.04$
- **$t = 1$ ($O^1 = 6$)** :
  - $\delta^1(y_0) = \frac{1}{6} \times \max(\underbrace{0.1\times 0.7}_{0.07},\; \underbrace{0.04\times 0.4}_{0.016}) = \frac{0.07}{6} \approx 0.011667$, $\text{bp}^1(y_0) = y_0$
  - $\delta^1(y_1) = 0.5 \times \max(\underbrace{0.1\times 0.3}_{0.03},\; \underbrace{0.04\times 0.6}_{0.024}) = 0.5 \times 0.03 = 0.015$, $\text{bp}^1(y_1) = y_0$
- **$t = 2$ ($O^2 = 6$)** :
  - $\delta^2(y_0) = \frac{1}{6} \times \max(\underbrace{\frac{0.07}{6}\times 0.7}_{0.008167},\; \underbrace{0.015\times 0.4}_{0.006}) = \frac{0.049}{36} \approx 0.001361$, $\text{bp}^2(y_0) = y_0$
  - $\delta^2(y_1) = 0.5 \times \max(\underbrace{\frac{0.07}{6}\times 0.3}_{0.0035},\; \underbrace{0.015\times 0.6}_{0.009}) = 0.5 \times 0.009 = \mathbf{0.0045}$, $\text{bp}^2(y_1) = y_1$

| État | $t=0$ ($2$) | $t=1$ ($6$) | $t=2$ ($6$) |
| :--- | :---: | :---: | :---: |
| $y_0$ (Normal) | $0.1$ | $0.01167$ (bp: $y_0$) | $0.00136$ (bp: $y_0$) |
| $y_1$ (Biaisé) | $0.04$ | $0.015$ (bp: $y_0$) | **$0.0045$** (bp: $y_1$) |

- **Terminaison & Backtracing** :
  - **Score Viterbi** : $P^*(O) = \mathbf{0.0045}$.
  - $S_*^2 = y_1 \to S_*^1 = \text{bp}^2(y_1) = y_1 \to S_*^0 = \text{bp}^1(y_1) = y_0$.
  - **Meilleure séquence** : **$(y_0, y_1, y_1)$** = *(Normal, Biaisé, Biaisé)*.
  - *Vérification directe* : $0.6 \times \frac{1}{6} \times 0.3 \times 0.5 \times 0.6 \times 0.5 = 0.0045$. Exact !

#### 4. Bonus : Algorithme Forward sur $O = (2, 6, 6)$
- $t = 0$ : $\alpha^0(y_0) = 0.1$, $\alpha^0(y_1) = 0.04$.
- $t = 1$ :
  - $\alpha^1(y_0) = \frac{1}{6}(0.1\times 0.7 + 0.04\times 0.4) = \frac{0.086}{6} \approx 0.014333$
  - $\alpha^1(y_1) = 0.5(0.1\times 0.3 + 0.04\times 0.6) = 0.5 \times 0.054 = 0.027$
- $t = 2$ :
  - $\alpha^2(y_0) = \frac{1}{6}\big(\frac{0.086}{6}\times 0.7 + 0.027\times 0.4\big) = \frac{0.010033 + 0.0108}{6} \approx 0.003472$
  - $\alpha^2(y_1) = 0.5\big(\frac{0.086}{6}\times 0.3 + 0.027\times 0.6\big) = 0.5(0.0043 + 0.0162) = 0.01025$
- **Terminaison** : $P(2, 6, 6) = 0.003472 + 0.01025 \approx \mathbf{0.013722}$.  
  On vérifie bien $P^*(O) = 0.0045 < P(O) \approx 0.013722$ (le meilleur chemin représente environ $32.8\,\%$ de la probabilité totale de la séquence).

</details>

---

## Exercice 5 — Marche aléatoire, Python et HMM asymétrique *(Annale 2024–2025)*

### Partie 1 — Marche aléatoire symétrique
Une puce se déplace sur $\mathbb{Z}$ par pas de $+1$ ou $-1$ équiprobables ($\frac{1}{2}$ chacun).

1. Écrire un code Python simulant le déplacement de la puce de la position initiale `0` à la position finale `5` (en utilisant `random.choice([-1, 1])`). Le nombre de sauts est-il le même à chaque exécution ?
2. Chaque saut est modélisé par une variable aléatoire $X_i \in \{-1, +1\}$ i.i.d. Que valent $\mathbb{E}(X_i)$ et $\text{Var}(X_i)$ ?
3. Soit $S_n$ la position après $n$ sauts depuis $0$. Exprimer $S_n$ en fonction des $X_i$, puis calculer $\mathbb{E}(S_n)$ et $\text{Var}(S_n)$.
4. Soit $Y_n$ le nombre de sauts vers l'avant ($+1$) parmi $n$ sauts. Exprimer $S_n$ en fonction de $Y_n$ et $n$.

### Partie 2 — Marche asymétrique et HMM
La marche devient asymétrique :
- Probabilité de sauter en avant ($+1$) sachant que le saut précédent était $+1$ : $0.7$.
- Probabilité de sauter en arrière ($-1$) sachant que le saut précédent était $-1$ : $0.4$.
- Chaque saut génère un symbole `'a'` ou `'b'` : un saut $+1$ génère `'a'` avec proba $0.3$ ; un saut $-1$ génère `'a'` avec proba $0.4$.
- Une nouvelle série commence par un saut en avant ($+1$) dans $60\,\%$ des cas.

5. Quels sont les états cachés (notés $y$) et les observations (notées $x$) ?
6. Représenter le graphe du HMM. Donner $A = [a_{ij}]$ avec $a_{ij} = P(y_i \mid y_j)$, $B = [b_{ij}]$ avec $b_{ij} = P(x_i \mid y_j)$ et $\boldsymbol{\pi}$.
7. On observe la séquence $O = (a, b, b)$. Combien de séquences d'états pourraient générer cette séquence ?
8. Déterminer la meilleure séquence d'états selon **Viterbi** et son score Viterbi.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 5)</strong></summary>

#### Partie 1
1. **Code Python** :
   ```python
   import random

   position = 0
   nb_sauts = 0
   while position != 5:
       position += random.choice([-1, 1])
       nb_sauts += 1
   print("Nombre de sauts :", nb_sauts)
   ```
   **Non**, le nombre de sauts n'est pas le même à chaque exécution, car la marche est **aléatoire** (stochastique).

2. **Espérance et variance de $X_i$** :
   $$\mathbb{E}(X_i) = \frac{1}{2}(+1) + \frac{1}{2}(-1) = \mathbf{0}$$
   Comme $X_i^2 = 1$ avec probabilité $1$, $\mathbb{E}(X_i^2) = 1$, d'où :
   $$\text{Var}(X_i) = \mathbb{E}(X_i^2) - \mathbb{E}(X_i)^2 = 1 - 0 = \mathbf{1}$$

3. **Position $S_n$, espérance et variance** :
   $$S_n = \sum_{i=1}^n X_i$$
   Par linéarité de l'espérance : $\mathbb{E}(S_n) = \sum_{i=1}^n \mathbb{E}(X_i) = \mathbf{0}$.  
   Les variables $X_i$ étant indépendantes : $\text{Var}(S_n) = \sum_{i=1}^n \text{Var}(X_i) = \mathbf{n}$.

4. **$S_n$ en fonction de $Y_n$ et $n$** :  
   Il y a $Y_n$ sauts de $+1$ et $(n - Y_n)$ sauts de $-1$, donc :
   $$S_n = Y_n \cdot (+1) + (n - Y_n)\cdot (-1) = \mathbf{2Y_n - n}$$

#### Partie 2
5. **États cachés et observations** :
   - **États cachés** : $y_0 = \text{saut en avant } (+1)$ et $y_1 = \text{saut en arrière } (-1)$.
   - **Observations** : $x_0 = \text{'a'}$ et $x_1 = \text{'b'}$.

6. **Matrices $A, B$ (convention annale : colonnes = état de départ) et $\boldsymbol{\pi}$** :
   - $P(y_0\mid y_0) = 0.7 \implies P(y_1\mid y_0) = 0.3$ ; $P(y_1\mid y_1) = 0.4 \implies P(y_0\mid y_1) = 0.6$.
   - $P(x_0\mid y_0) = 0.3 \implies P(x_1\mid y_0) = 0.7$ ; $P(x_0\mid y_1) = 0.4 \implies P(x_1\mid y_1) = 0.6$.
   $$A = \begin{pmatrix} 0.7 & 0.6 \\ 0.3 & 0.4 \end{pmatrix}, \qquad B = \begin{pmatrix} 0.3 & 0.4 \\ 0.7 & 0.6 \end{pmatrix}, \qquad \boldsymbol{\pi} = [0.6,\; 0.4]$$

7. **Nombre de séquences d'états** : $2^3 = \mathbf{8}$.

8. **Algorithme de Viterbi sur $O = (a, b, b) = (x_0, x_1, x_1)$** :
   - **$t = 0$ ($a$)** :
     - $\delta^0(y_0) = 0.6 \times 0.3 = 0.18$
     - $\delta^0(y_1) = 0.4 \times 0.4 = 0.16$
   - **$t = 1$ ($b$)** :
     - $\delta^1(y_0) = 0.7 \times \max(\underbrace{0.18\times 0.7}_{0.126},\; \underbrace{0.16\times 0.6}_{0.096}) = 0.7 \times 0.126 = 0.0882$, $\text{bp}^1(y_0) = y_0$
     - $\delta^1(y_1) = 0.6 \times \max(\underbrace{0.18\times 0.3}_{0.054},\; \underbrace{0.16\times 0.4}_{0.064}) = 0.6 \times 0.064 = 0.0384$, $\text{bp}^1(y_1) = y_1$
   - **$t = 2$ ($b$)** :
     - $\delta^2(y_0) = 0.7 \times \max(\underbrace{0.0882\times 0.7}_{0.06174},\; \underbrace{0.0384\times 0.6}_{0.02304}) = 0.7 \times 0.06174 = \mathbf{0.043218}$, $\text{bp}^2(y_0) = y_0$
     - $\delta^2(y_1) = 0.6 \times \max(\underbrace{0.0882\times 0.3}_{0.02646},\; \underbrace{0.0384\times 0.4}_{0.01536}) = 0.6 \times 0.02646 = 0.015876$, $\text{bp}^2(y_1) = y_0$

   | État | $t=0$ ($a$) | $t=1$ ($b$) | $t=2$ ($b$) |
   | :--- | :---: | :---: | :---: |
   | $y_0$ ($+1$) | $0.18$ | $0.0882$ (bp: $y_0$) | **$0.043218$** (bp: $y_0$) |
   | $y_1$ ($-1$) | $0.16$ | $0.0384$ (bp: $y_1$) | $0.015876$ (bp: $y_0$) |

   - **Terminaison & Backtracing** :
     - **Score Viterbi** : $P^*(O) = \mathbf{0.043218}$.
     - $S_*^2 = y_0 \to S_*^1 = \text{bp}^2(y_0) = y_0 \to S_*^0 = \text{bp}^1(y_0) = y_0$.
     - **Meilleure séquence d'états** : **$(y_0, y_0, y_0) = (+1, +1, +1)$** (trois sauts vers l'avant).
     - *Vérification directe* : $0.6 \times 0.3 \times 0.7 \times 0.7 \times 0.7 \times 0.7 = 0.043218$. Exact !

</details>

---

## Exercice 6 — Domaine logarithmique et `logsumexp` *(TD 1 Ex 3 + bonus Viterbi)*

On définit pour $\mathbf{x} = (x_1, \dots, x_n) \in \mathbb{R}^n$ :
$$\text{logsumexp}(\mathbf{x}) = \log \sum_{i=1}^n \exp(x_i)$$

### Questions
1. Soit $p_\theta(i \mid \mathbf{l}) = \text{softmax}(\mathbf{l})_i = \frac{\exp(l_i)}{\sum_{j=1}^K \exp(l_j)}$. Simplifier $-\log p_\theta(i \mid \mathbf{l})$ à l'aide de `logsumexp` et commenter l'expression obtenue.
2. Réécrire l'algorithme **Forward** dans le domaine logarithmique (en notant $\tilde{\alpha}^t(S_i) = \log \alpha^t(S_i)$ et en introduisant `logsumexp`). Faire de même pour **Viterbi** (en notant $\tilde{\delta}^t(S_i) = \log \delta^t(S_i)$) : a-t-on besoin de `logsumexp` ?
3. Démontrer que pour tout $a \in \mathbb{R}$ :
   $$\text{logsumexp}(\mathbf{l}) = a + \text{logsumexp}(\mathbf{l} - a)$$
   Expliquer l'intérêt numérique de poser $a = \max(\mathbf{l})$ sur l'exemple $\mathbf{l} = [7000, 8000, 9000]$.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 6)</strong></summary>

#### 1. Simplification de $-\log p_\theta(i \mid \mathbf{l})$
$$-\log p_\theta(i \mid \mathbf{l}) = -\log\left(\frac{\exp(l_i)}{\sum_{j=1}^K \exp(l_j)}\right) = -\left(l_i - \log\sum_{j=1}^K \exp(l_j)\right) = \mathbf{-l_i + \text{logsumexp}(\mathbf{l})}$$
**Commentaire** : comme $\text{logsumexp}(\mathbf{l}) \approx \max(\mathbf{l})$ (*smooth maximum*), cette perte mesure l'écart entre le plus grand score (lissé) et le score $l_i$ de la classe cible. Minimiser cette perte pousse $l_i$ vers le haut et les autres $l_j$ vers le bas ; si $l_i$ domine largement les autres logits, $\text{logsumexp}(\mathbf{l}) \approx l_i$ et la perte tend vers $0$.

#### 2. Log-Forward et Log-Viterbi
- **Log-Forward** :
  - *Initialisation* : $\tilde{\alpha}^0(S_i) = \log \pi_i + \log P(O^0 \mid S_i)$
  - *Récurrence* ($t = 1 \dots T-1$) :
    $$\tilde{\alpha}^t(S_i) = \log P(O^t \mid S_i) + \underset{j=0 \dots N-1}{\text{logsumexp}}\Big(\tilde{\alpha}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
  - *Terminaison* :
    $$\log P(O) = \underset{j=0 \dots N-1}{\text{logsumexp}}\Big(\tilde{\alpha}^{T-1}(S_j)\Big)$$
- **Log-Viterbi** :
  - *Initialisation* : $\tilde{\delta}^0(S_i) = \log \pi_i + \log P(O^0 \mid S_i)$
  - *Récurrence* :
    $$\tilde{\delta}^t(S_i) = \log P(O^t \mid S_i) + \max_{j=0 \dots N-1}\Big(\tilde{\delta}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
    $$\text{bp}^t(S_i) = \arg\max_{j=0 \dots N-1}\Big(\tilde{\delta}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
  - *Terminaison* : $\log P^*(O) = \max_j \tilde{\delta}^{T-1}(S_j)$.
  - **Non**, Viterbi n'a pas besoin de `logsumexp` car $\log(\max_j u_j) = \max_j \log(u_j)$ (le logarithme est strictement croissant).

#### 3. Démonstration et stabilité numérique
Pour tout $a \in \mathbb{R}$ :
$$\begin{aligned}
a + \text{logsumexp}(\mathbf{l} - a)
&= a + \log\sum_j \exp(l_j - a) = \log(\exp(a)) + \log\sum_j \exp(l_j)\exp(-a) \\
&= \log\left(\exp(a)\exp(-a)\sum_j \exp(l_j)\right) = \log\sum_j \exp(l_j) = \text{logsumexp}(\mathbf{l})
\end{aligned}$$
Sur $\mathbf{l} = [7000, 8000, 9000]$ :
- La version littérale calcule $\exp(7000) \to +\infty$ (**overflow** dès $\sim 709.78$ en `float64`) et renvoie `inf`.
- Avec $a = \max(\mathbf{l}) = 9000$, on obtient $\mathbf{l} - a = [-2000, -1000, 0]$, d'où $\exp(\mathbf{l} - a) = [0, 0, 1]$ (aucun overflow !) et le résultat exact $\approx 9000 + \log(1) = \mathbf{9000.0}$.

</details>

---

## Exercice 7 — Sujet Blanc Complet « 100 % HMM » *(Inédit — synthèse examen)*

On surveille un serveur web dont l'état réel est caché : **Normal** ($y_0$) ou **Surchargé** ($y_1$). Chaque minute, une sonde observe un statut parmi 3 symboles : **Rapide** ($x_0 = R$), **Lent** ($x_1 = L$) ou **Erreur** ($x_2 = E$).
- Si le serveur est Normal ($y_0$), il reste Normal à la minute suivante avec proba $0.8$ (et passe Surchargé avec proba $0.2$).
- Si le serveur est Surchargé ($y_1$), il redevient Normal avec proba $0.6$ (et reste Surchargé avec proba $0.4$).
- Émissions en état Normal ($y_0$) : $P(R\mid y_0) = 0.7$, $P(L\mid y_0) = 0.2$, $P(E\mid y_0) = 0.1$.
- Émissions en état Surchargé ($y_1$) : $P(R\mid y_1) = 0.1$, $P(L\mid y_1) = 0.5$, $P(E\mid y_1) = 0.4$.

### Partie A — Modélisation et distribution stationnaire
1. Donner la matrice de transition $A = [a_{ij}]$ avec **$a_{ij} = P(y_i \mid y_j)$** et la matrice d'émission $B = [b_{ij}]$ avec **$b_{ij} = P(x_i \mid y_j)$**. Préciser leurs dimensions.
2. Calculer la distribution stationnaire $\boldsymbol{\pi} = [P(y_0), P(y_1)]$. On prendra ce vecteur $\boldsymbol{\pi}$ comme distribution initiale pour la suite.

### Partie B — Évaluation et Décodage sur $O = (R, L, E)$
3. Calculer la probabilité $P(R, L, E)$ par l'algorithme **Forward**.
4. Appliquer l'algorithme **Backward** sur $(R, L, E)$ et vérifier qu'on retrouve le même $P(R, L, E)$.
5. Appliquer l'algorithme de **Viterbi** sur $(R, L, E)$ : donner le tableau des $\delta$ et $\text{bp}$, la séquence optimale et le score Viterbi.
6. Appliquer le **décodage a posteriori** (*Posterior decoding*) sur $(R, L, E)$. Comparer la séquence obtenue avec celle de Viterbi et expliquer pourquoi elles peuvent différer.

### Partie C — Questions théoriques (cours)
7. Démontrer que $P(S^t = S_i, O) = \alpha^t(S_i)\,\beta^t(S_i)$.
8. Expliquer en quoi Forward et Viterbi sont le même algorithme abstrait (notion de semi-anneau).
9. Si l'on disposait d'un grand historique de logs $(R, L, E, \dots)$ **sans** connaître les états cachés du serveur, comment apprendrait-on les paramètres $(A, B, \boldsymbol{\pi})$ ? Rappeler le principe des deux étapes de l'algorithme, ses propriétés de convergence et ses principales limites.

<details>
<summary><strong>Voir le corrigé détaillé (Exercice 7 — Sujet Blanc)</strong></summary>

#### Partie A
1. **Matrices $A$ ($2\times 2$) et $B$ ($3\times 2$)** *(convention annale : colonnes = état de départ)* :
   $$A = \begin{pmatrix} 0.8 & 0.6 \\ 0.2 & 0.4 \end{pmatrix}, \qquad B = \begin{pmatrix} 0.7 & 0.1 \\ 0.2 & 0.5 \\ 0.1 & 0.4 \end{pmatrix}$$
2. **Distribution stationnaire $\boldsymbol{\pi}$** :
   $$0.2\,P(y_0) = 0.6\,P(y_1) \iff P(y_0) = 3\,P(y_1)$$
   Avec $P(y_0) + P(y_1) = 1 \implies 4\,P(y_1) = 1$, soit :
   $$\boldsymbol{\pi} = [\mathbf{0.75},\; \mathbf{0.25}]$$

#### Partie B
3. **Algorithme Forward sur $O = (R, L, E)$** :
   - **$t = 0$ ($R$)** :
     - $\alpha^0(y_0) = 0.75 \times 0.7 = 0.525$
     - $\alpha^0(y_1) = 0.25 \times 0.1 = 0.025$
   - **$t = 1$ ($L$)** :
     - $\alpha^1(y_0) = 0.2 \times (0.525\times 0.8 + 0.025\times 0.6) = 0.2 \times (0.42 + 0.015) = 0.2 \times 0.435 = 0.087$
     - $\alpha^1(y_1) = 0.5 \times (0.525\times 0.2 + 0.025\times 0.4) = 0.5 \times (0.105 + 0.01) = 0.5 \times 0.115 = 0.0575$
   - **$t = 2$ ($E$)** :
     - $\alpha^2(y_0) = 0.1 \times (0.087\times 0.8 + 0.0575\times 0.6) = 0.1 \times (0.0696 + 0.0345) = 0.1 \times 0.1041 = 0.01041$
     - $\alpha^2(y_1) = 0.4 \times (0.087\times 0.2 + 0.0575\times 0.4) = 0.4 \times (0.0174 + 0.023) = 0.4 \times 0.0404 = 0.01616$
   - **Terminaison** :
     $$P(R, L, E) = 0.01041 + 0.01616 = \mathbf{0.02657}$$

4. **Algorithme Backward sur $O = (R, L, E)$** :
   - **$t = 2$** : $\beta^2(y_0) = 1$, $\beta^2(y_1) = 1$.
   - **$t = 1$ ($O^2 = E$)** :
     - $\beta^1(y_0) = 0.8\times 0.1\times 1 + 0.2\times 0.4\times 1 = 0.08 + 0.08 = 0.16$
     - $\beta^1(y_1) = 0.6\times 0.1\times 1 + 0.4\times 0.4\times 1 = 0.06 + 0.16 = 0.22$
   - **$t = 0$ ($O^1 = L$)** :
     - $\beta^0(y_0) = 0.8\times 0.2\times 0.16 + 0.2\times 0.5\times 0.22 = 0.0256 + 0.022 = 0.0476$
     - $\beta^0(y_1) = 0.6\times 0.2\times 0.16 + 0.4\times 0.5\times 0.22 = 0.0192 + 0.044 = 0.0632$
   - **Vérification** :
     $$P(R, L, E) = \alpha^0(y_0)\beta^0(y_0) + \alpha^0(y_1)\beta^0(y_1) = 0.525\times 0.0476 + 0.025\times 0.0632 = 0.02499 + 0.00158 = \mathbf{0.02657}$$

5. **Algorithme de Viterbi sur $O = (R, L, E)$** :
   - **$t = 0$ ($R$)** : $\delta^0(y_0) = 0.525$, $\delta^0(y_1) = 0.025$.
   - **$t = 1$ ($L$)** :
     - $\delta^1(y_0) = 0.2 \times \max(\underbrace{0.525\times 0.8}_{0.42},\; \underbrace{0.025\times 0.6}_{0.015}) = 0.084$, $\text{bp}^1(y_0) = y_0$
     - $\delta^1(y_1) = 0.5 \times \max(\underbrace{0.525\times 0.2}_{0.105},\; \underbrace{0.025\times 0.4}_{0.01}) = 0.0525$, $\text{bp}^1(y_1) = y_0$
   - **$t = 2$ ($E$)** :
     - $\delta^2(y_0) = 0.1 \times \max(\underbrace{0.084\times 0.8}_{0.0672},\; \underbrace{0.0525\times 0.6}_{0.0315}) = 0.00672$, $\text{bp}^2(y_0) = y_0$
     - $\delta^2(y_1) = 0.4 \times \max(\underbrace{0.084\times 0.2}_{0.0168},\; \underbrace{0.0525\times 0.4}_{0.021}) = \mathbf{0.0084}$, $\text{bp}^2(y_1) = y_1$

   | État | $t=0$ ($R$) | $t=1$ ($L$) | $t=2$ ($E$) |
   | :--- | :---: | :---: | :---: |
   | $y_0$ (Normal) | $0.525$ | $0.084$ (bp: $y_0$) | $0.00672$ (bp: $y_0$) |
   | $y_1$ (Surchargé) | $0.025$ | $0.0525$ (bp: $y_0$) | **$0.0084$** (bp: $y_1$) |

   - **Score Viterbi** : $P^*(O) = \mathbf{0.0084}$.
   - **Backtracing** : $S_*^2 = y_1 \to S_*^1 = \text{bp}^2(y_1) = y_1 \to S_*^0 = \text{bp}^1(y_1) = y_0$.
   - **Séquence Viterbi** : **$(y_0, y_1, y_1)$ = (Normal, Surchargé, Surchargé)**.

6. **Décodage a posteriori (*Posterior decoding*)** :  
   On calcule $\alpha^t(y_i)\,\beta^t(y_i)$ puis $\gamma^t(y_i) = \frac{\alpha^t(y_i)\beta^t(y_i)}{0.02657}$ :
   - **$t = 0$** :
     - $\alpha^0(y_0)\beta^0(y_0) = 0.525 \times 0.0476 = 0.02499$ ($\gamma^0(y_0) \approx 94.1\,\%$)
     - $\alpha^0(y_1)\beta^0(y_1) = 0.025 \times 0.0632 = 0.00158$ ($\gamma^0(y_1) \approx 5.9\,\%$)
     $\implies S_*^0 = \mathbf{y_0}$ (Normal).
   - **$t = 1$** :
     - $\alpha^1(y_0)\beta^1(y_0) = 0.087 \times 0.16 = \mathbf{0.01392}$ ($\gamma^1(y_0) \approx 52.4\,\%$)
     - $\alpha^1(y_1)\beta^1(y_1) = 0.0575 \times 0.22 = 0.01265$ ($\gamma^1(y_1) \approx 47.6\,\%$)
     $\implies S_*^1 = \mathbf{y_0}$ (Normal).
   - **$t = 2$** :
     - $\alpha^2(y_0)\beta^2(y_0) = 0.01041 \times 1 = 0.01041$ ($\gamma^2(y_0) \approx 39.2\,\%$)
     - $\alpha^2(y_1)\beta^2(y_1) = 0.01616 \times 1 = \mathbf{0.01616}$ ($\gamma^2(y_1) \approx 60.8\,\%$)
     $\implies S_*^2 = \mathbf{y_1}$ (Surchargé).
   - **Séquence a posteriori** : **$(y_0, y_0, y_1)$ = (Normal, Normal, Surchargé)**.
   - **Comparaison** : elle **diffère** de Viterbi $(y_0, y_1, y_1)$ à $t=1$ !  
     Pourquoi ? Parce que **Viterbi** cherche le **chemin unique** de probabilité maximale (ici $(N, S, S)$ vaut $0.0084$ contre $0.00672$ pour $(N, N, S)$), tandis que le **décodage a posteriori** somme les probabilités de **tous** les chemins passant par un état à $t=1$ (la somme des chemins passant par $y_0$ à $t=1$ — notamment $(N,N,N)$ et $(N,N,S)$ — dépasse la somme des chemins passant par $y_1$ à $t=1$).

#### Partie C
7. **Preuve de $P(S^t = S_i, O) = \alpha^t(S_i)\,\beta^t(S_i)$** :
   $$P(S^t = S_i, O^0,\dots,O^{T-1}) = P(O^{t+1},\dots,O^{T-1} \mid O^0,\dots,O^t, S^t=S_i)\cdot P(O^0,\dots,O^t, S^t=S_i)$$
   Par propriété de Markov et d'indépendance conditionnelle, sachant l'état $S^t = S_i$, les observations futures $(O^{t+1}, \dots, O^{T-1})$ sont indépendantes du passé $(O^0, \dots, O^t)$ :
   $$P(S^t = S_i, O) = \underbrace{P(O^{t+1},\dots,O^{T-1} \mid S^t=S_i)}_{\beta^t(S_i)} \cdot \underbrace{P(O^0,\dots,O^t, S^t=S_i)}_{\alpha^t(S_i)}$$

8. **Semi-anneaux** :  
   Forward et Viterbi effectuent exactement la même récurrence de programmation dynamique sur le treillis, mais dans deux **semi-anneaux** différents :
   - **Forward** travaille dans le semi-anneau **Réel** $(\mathbb{R}_+, +, \times, 0, 1)$ : il **somme** sur les chemins entrants.
   - **Viterbi** travaille dans le semi-anneau **Viterbi** $(\mathbb{R}_+, \max, \times, 0, 1)$ : il prend le **maximum** sur les chemins entrants.

9. **Apprentissage non-supervisé (EM / Baum-Welch)** :
   - Les états cachés étant inconnus, on utilise l'algorithme **EM** (*Expectation–Maximization*), appelé **Baum-Welch** dans le cas des HMM.
   - Après initialisation aléatoire de $\lambda^{(0)} = (A^{(0)}, B^{(0)}, \boldsymbol{\pi}^{(0)})$, on itère jusqu'à convergence :
     - **Étape E** : à paramètres fixés, calculer les probabilités a posteriori (*fréquences soft* / responsabilités) d'être dans chaque état et d'emprunter chaque transition via **Forward-Backward**.
     - **Étape M** : mettre à jour $(A, B, \boldsymbol{\pi})$ en maximisant l'espérance de la log-vraisemblance complète (rapports de comptages attendus / moyennes pondérées).
   - **Propriétés** : la vraisemblance $P(O \mid \lambda)$ augmente (ou stagne) à chaque itération.
   - **Limites** : sensible à l'initialisation, convergence garantie uniquement vers un **maximum local** (pas de garantie d'optimum global).

</details>
