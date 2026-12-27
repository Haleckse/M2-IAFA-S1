# Fiche Méthode Opérationnelle — Les HMM « Mode d'Emploi »

**Objectif** : Savoir **faire à la main** chaque calcul et chaque schéma qui tombe à l'examen sur les HMM, étape par étape, avec des images simples et des exemples chiffrés complets. *(Pas de blabla théorique : uniquement des recettes prêtes à l'emploi !)*

---

## Méthode 1 — Transformer un énoncé en Graphe + Matrices $A, B, \boldsymbol{\pi}$

> 💡 **L'image** : tu traduis une histoire en français en un plan de jeu :
> - Ce qu'on **ne voit pas** (derrière le rideau) $\to$ **états cachés $y_0, y_1, \dots$**
> - Ce qu'on **voit** (les indices) $\to$ **observations $x_0, x_1, \dots$**

### La recette en 4 étapes
1. **Lister et numéroter** exactement comme demandé dans l'énoncé :
   - États cachés : $y_0, y_1, \dots$ (ex. $y_0 = \text{Normal}$, $y_1 = \text{Biaisé}$).
   - Observations : $x_0, x_1, \dots$ (ex. faces $1 \dots 6$).
2. **Compléter les probabilités manquantes** :
   - Si on te dit « reste dans $y_0$ à $70\,\%$ », alors quitter $y_0$ vaut automatiquement $1 - 0.7 = 0.3$.
   - Si on te dit « le `6` est $k$ fois plus probable que chacune des 5 autres faces », pose $p$ pour chaque autre face : $5p + kp = 1 \implies p = \frac{1}{5+k}$.
3. **Dessiner le graphe** :
   - **En haut** : un **cercle** par état caché. Relie-les avec les flèches de transition (**n'oublie pas les boucles** sur soi-même !). *Somme des flèches sortant de chaque cercle = 1.*
   - **En bas** : un **rectangle** par observation (*aucune flèche entre observations*).
   - **Du haut vers le bas** : flèches d'émission (en pointillés ou autre couleur) de chaque cercle vers les observations. *Somme des flèches d'émission sortant de chaque cercle = 1.*
4. **Remplir $A$ et $B$ SANS te tromper de sens (⚠️ PIÈGE CLASSIQUE)** :
   - Regarde toujours la définition dans l'énoncé : la barre « $\mid$ » dans $P(\text{Quoi} \mid \text{Depuis qui})$ se lit **« en partant de »**.
   - **Dans les annales** : $a_{ij} = P(y_i \mid y_j)$ et $b_{ij} = P(x_i \mid y_j)$ $\implies$ **chaque COLONNE somme à 1** (colonne = état de départ).
   - **Dans le TD** : $a_{ij} = P(y_j \mid y_i)$ et $b_{ij} = P(x_j \mid y_i)$ $\implies$ **chaque LIGNE somme à 1** (ligne = état de départ).

### Exemple express : Le Casino *(Annale 2023–2024)*
- **Énoncé** : Dé normal ($y_0$) conservé à $70\,\%$ ; dé biaisé ($y_1$) conservé à $60\,\%$. Départ : $60\,\%$ dé normal. Dé normal : $1/6$ par face. Dé biaisé : `6` est $5\times$ plus probable que les autres faces.
- **Calcul dé biaisé** : $5p + 5p = 1 \implies p = 0.1$ pour $\{1,2,3,4,5\}$ et $P(6\mid y_1) = 0.5$.
- **Résultat (convention annales : colonnes = départ)** :
  $$\boldsymbol{\pi} = [0.6,\; 0.4], \qquad A = \begin{pmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}, \qquad B = \begin{pmatrix} 1/6 & 0.1 \\ \vdots & \vdots \\ 1/6 & 0.1 \\ 1/6 & 0.5 \end{pmatrix}$$
  *(Vérif : colonne 1 de $A$ : $0.7+0.3=1$ ✔️ ; colonne 2 de $A$ : $0.4+0.6=1$ ✔️ ; colonne 2 de $B$ : $5\times 0.1 + 0.5 = 1$ ✔️.)*

---

## Méthode 2 — Calculer la Distribution Stationnaire $\boldsymbol{\pi}$ (et la limite de $p_n$)

> 💡 **L'image** : deux salles ($y_0$ et $y_1$) où des enfants circulent. À l'équilibre (sur le très long terme), le nombre d'enfants dans chaque salle ne bouge plus : **ce qui arrive dans $y_0$ = ce qui est dans $y_0$**.

### La recette en 3 étapes (pour 2 états $y_0, y_1$)
1. Écris le système avec **une seule** équation de probabilité totale (pour $y_0$) + la somme qui vaut $1$ :
   $$\begin{cases}
   P(y_0) = P(y_0 \mid y_0)\,P(y_0) + P(y_0 \mid y_1)\,P(y_1) & (L_1) \\
   P(y_0) + P(y_1) = 1 & (L_2)
   \end{cases}$$
   *(⚠️ Ne jamais additionner l'équation de $y_0$ et celle de $y_1$ ensemble, sinon tu tournes en rond !)*
2. Dans $(L_1)$, regroupe tous les $P(y_0)$ à gauche pour obtenir $P(y_0) = k \cdot P(y_1)$.
3. Remplace dans $(L_2)$ pour trouver $P(y_1)$, puis $P(y_0)$, et conclus avec $\boldsymbol{\pi} = [P(y_0), P(y_1)]$.

*(Variante « suite $p_n$ et sa limite $\pi$ » de l'Annale 2022–2023 : écris $p_n = P(y_1\mid y_1)\,p_{n-1} + P(y_1\mid y_0)\,(1-p_{n-1})$, puis pour trouver la limite quand $n\to+\infty$, remplace simplement $p_n$ et $p_{n-1}$ par $\pi$ et résous !)*

### Exemple express : Soleil ($S$) / Nuage ($N$)
On a $P(S\mid S) = 0.7$, $P(S\mid N) = 0.6$ :
1. $\begin{cases} P(S) = 0.7\,P(S) + 0.6\,P(N) \\ P(S) + P(N) = 1 \end{cases}$
2. $0.3\,P(S) = 0.6\,P(N) \iff P(S) = \frac{0.6}{0.3} P(N) = 2\,P(N)$
3. $2\,P(N) + P(N) = 1 \implies 3\,P(N) = 1 \implies P(N) = \frac{1}{3}$, donc $P(S) = \frac{2}{3}$.
4. Conclusion : **$\boldsymbol{\pi} = \left[\frac{2}{3},\; \frac{1}{3}\right]$**.

---

## Méthode 3 — Estimer $\boldsymbol{\pi}, A, B$ sur un corpus étiqueté (Supervisé / MLE)

> 💡 **L'image** : ici le rideau est ouvert, tu vois à la fois les mots **et** leurs états cachés. Il suffit de **compter sur tes doigts** !

### La recette (3 divisions toutes simples)
- **$\hat{\pi}_i$** = $\dfrac{\text{nb de séquences qui COMMENCENT par } y_i}{\text{nb total de séquences}}$
- **Transition $\hat{P}(y_j \mid y_i)$** = $\dfrac{\text{nb de fois où } y_i \text{ est suivi juste après par } y_j}{\text{nb de fois où } y_i \text{ a un état suivant}}$  
  *(⚠️ Un état tout au bout d'une phrase n'a pas de suivant : on ne le compte pas au dénominateur !)*
- **Émission $\hat{P}(x_k \mid y_i)$** = $\dfrac{\text{nb de fois où } y_i \text{ affiche le mot } x_k}{\text{nb total de fois où } y_i \text{ apparaît}}$

### Exemple express sur 2 mini-phrases
- Phrase 1 : `Le/DET chat/NOM dort/VERBE`
- Phrase 2 : `Un/DET chien/NOM court/VERBE`
- **États** : $N = 3$ (`DET, NOM, VERBE`) ; **Observations** : $M = 6$ mots distincts.
- **Départ $\boldsymbol{\pi}$** : les 2 phrases commencent par `DET` $\implies \pi_{\text{DET}} = \frac{2}{2} = 1$, $\pi_{\text{NOM}} = 0$, $\pi_{\text{VERBE}} = 0$.
- **Transition** $P(\text{NOM}\mid\text{DET})$ : `DET` est suivi 2 fois sur 2 par `NOM` $\implies \frac{2}{2} = 1$.
- **Émission** $P(\text{"chat"}\mid\text{NOM})$ : `NOM` apparaît 2 fois (`chat`, `chien`), dont 1 fois avec `"chat"` $\implies \frac{1}{2} = 0.5$.

---

## Méthode 4 — Compter les séquences et Écrire $P(O \mid S)$ vs $P(O, S)$

### 1. « Combien de séquences d'états pourraient générer cette observation de longueur $T$ ? »
- **Formule** : **$N^T$** (avec $N$ = nombre d'états cachés, $T$ = longueur de la séquence observée).
- *Exemple* : $N = 2$ états et $T = 3$ observations $\implies 2^3 = \mathbf{8}$ séquences possibles.

### 2. « Donner l'expression de $P(O \mid S)$ » vs « Calculer la probabilité jointe $P(O, S)$ »
> 💡 **Astuce mémo** :
> - **« sachant les états »** $P(O \mid S)$ $\implies$ on ne multiplie **QUE les émissions** ($T$ facteurs).
> - **« probabilité jointe »** $P(O, S)$ $\implies$ on multiplie **TOUT le chemin** : $\pi$ (départ) $\times$ émissions $\times$ transitions ($2T$ facteurs).

### Exemple express (Tennis/Canapé)
Calculer $P(y_1, x_1, y_0, x_1, y_0, x_0)$ *(chemin caché $N \to S \to S$, observations $T, T, C$)* :
$$\underbrace{\frac{1}{3}}_{\pi_N} \times \underbrace{0.3}_{P(T\mid N)} \times \underbrace{0.6}_{P(S\mid N)} \times \underbrace{0.6}_{P(T\mid S)} \times \underbrace{0.7}_{P(S\mid S)} \times \underbrace{0.4}_{P(C\mid S)} = \mathbf{0.01008}$$

---

## Méthode 5 — Appliquer l'algorithme FORWARD à la main (Calculer $P(O)$)

> 💡 **À quoi ça sert ?** Calculer la probabilité d'une séquence d'observations **toute seule** $P(O)$, en additionnant d'un coup les $N^T$ chemins cachés possibles !  
> **Le réflexe mental** : tu remplis un tableau colonne par colonne (de gauche à droite). À chaque nouvelle case, toujours **2 gestes** :
> 1. **Avancer d'un pas (transitions)** : multiplie chaque case d'hier par sa flèche vers ta case, et **ADDITIONNE**.
> 2. **Payer l'indice du jour (émission)** : multiplie cette somme par $P(\text{obs du jour} \mid \text{ta ligne})$.

### La recette pas à pas
1. **Colonne $t = 0$** : pour chaque état $y_i$, calcule $\alpha^0(y_i) = \pi_i \times P(O^0 \mid y_i)$.
2. **Colonnes $t = 1, \dots, T-1$** : pour chaque état $y_i$ :
   $$\alpha^t(y_i) = P(O^t \mid y_i) \times \Big(\alpha^{t-1}(y_0)\,P(y_i \mid y_0) + \alpha^{t-1}(y_1)\,P(y_i \mid y_1)\Big)$$
3. **Fin** : **additionne toutes les cases de la dernière colonne** $\implies$ tu as $P(O)$ !  
   *(Bonus : additionner n'importe quelle colonne $t$ donne directement $P(O^0, \dots, O^t)$ !)*

### Exemple complet : Serveur Normal ($N$) / Surchargé ($S$) sur $O = (R, L, E)$
- **Données** : $\boldsymbol{\pi} = [0.75, 0.25]$ ; transitions : $N\to N=0.8$, $N\to S=0.2$, $S\to N=0.6$, $S\to S=0.4$ ; émissions :
  - Normal ($N$) : $R=0.7$, $L=0.2$, $E=0.1$
  - Surchargé ($S$) : $R=0.1$, $L=0.5$, $E=0.4$

- **Colonne $t = 0$ ($R$)** :
  - $\alpha^0(N) = 0.75 \times 0.7 = \mathbf{0.525}$
  - $\alpha^0(S) = 0.25 \times 0.1 = \mathbf{0.025}$
- **Colonne $t = 1$ ($L$)** *(depuis `0.525` et `0.025`)* :
  - $\alpha^1(N) = 0.2 \times (0.525\times 0.8 + 0.025\times 0.6) = 0.2 \times (0.42 + 0.015) = 0.2 \times 0.435 = \mathbf{0.087}$
  - $\alpha^1(S) = 0.5 \times (0.525\times 0.2 + 0.025\times 0.4) = 0.5 \times (0.105 + 0.01) = 0.5 \times 0.115 = \mathbf{0.0575}$
- **Colonne $t = 2$ ($E$)** *(depuis `0.087` et `0.0575`)* :
  - $\alpha^2(N) = 0.1 \times (0.087\times 0.8 + 0.0575\times 0.6) = 0.1 \times (0.0696 + 0.0345) = \mathbf{0.01041}$
  - $\alpha^2(S) = 0.4 \times (0.087\times 0.2 + 0.0575\times 0.4) = 0.4 \times (0.0174 + 0.023) = \mathbf{0.01616}$

| État | $t=0$ ($R$) | $t=1$ ($L$) | $t=2$ ($E$) |
| :--- | :-: | :-: | :-: |
| $N$ (Normal) | $0.525$ | $0.087$ | $0.01041$ |
| $S$ (Surchargé) | $0.025$ | $0.0575$ | $0.01616$ |

- **Terminaison** : $P(R, L, E) = 0.01041 + 0.01616 = \mathbf{0.02657}$.

---

## Méthode 6 — Appliquer l'algorithme de VITERBI à la main (Meilleur chemin + Score)

> 💡 **À quoi ça sert ?** Trouver **la meilleure histoire cachée** (et sa probabilité jointe = le **score Viterbi**).  
> **Le réflexe mental** : c'est **EXACTEMENT Forward**, sauf qu'au lieu d'**additionner** les chemins entrants, tu gardes juste **le plus grand (`max`)** et tu écris un petit caillou (**`bp`** = l'état d'hier qui a gagné) !

### La recette pas à pas
1. **Colonne $t = 0$** : **identique à Forward** : $\delta^0(y_i) = \pi_i \times P(O^0 \mid y_i)$.
2. **Colonnes $t = 1, \dots, T-1$** : pour chaque état $y_i$ :
   - Calcule chaque chemin entrant $\delta^{t-1}(y_j) \times P(y_i \mid y_j)$.
   - Prends le **`max`**, et **note dans la case quel $y_j$ a gagné** : c'est $\text{bp}^t(y_i)$.
   - Multiplie ce `max` par l'émission du jour $P(O^t \mid y_i)$ : tu obtiens $\delta^t(y_i)$.
3. **Score Viterbi $P^*(O)$** : prends le **`max` de la dernière colonne**.
4. **Backtracing (retrouver le chemin)** :
   - Pars de la ligne qui a gagné dans la **dernière colonne** ($t = T-1$).
   - **Lis son `bp` pour remonter d'une colonne vers la gauche**, puis lis le `bp` de cette case, etc., jusqu'à $t = 0$ ! *(⚠️ Ne prends JAMAIS le max de chaque colonne séparément !)*
5. **Vérification magique en 10 secondes** : recalcule directement la proba jointe du chemin trouvé (Méthode 4) $\implies$ tu **dois** retomber exactement sur $P^*(O)$ !

### Exemple complet : même Serveur sur $O = (R, L, E)$
- **Colonne $t = 0$ ($R$)** : $\delta^0(N) = 0.525$, $\delta^0(S) = 0.025$.
- **Colonne $t = 1$ ($L$)** :
  - Pour $N$ : $\max(\underbrace{0.525\times 0.8}_{0.42\text{ (de }N)},\; \underbrace{0.025\times 0.6}_{0.015\text{ (de }S)}) = 0.42$ (gagnant : **$N$**) $\implies \delta^1(N) = 0.2 \times 0.42 = \mathbf{0.084}$, $\text{bp}^1(N) = N$.
  - Pour $S$ : $\max(\underbrace{0.525\times 0.2}_{0.105\text{ (de }N)},\; \underbrace{0.025\times 0.4}_{0.01\text{ (de }S)}) = 0.105$ (gagnant : **$N$**) $\implies \delta^1(S) = 0.5 \times 0.105 = \mathbf{0.0525}$, $\text{bp}^1(S) = N$.
- **Colonne $t = 2$ ($E$)** :
  - Pour $N$ : $\max(\underbrace{0.084\times 0.8}_{0.0672\text{ (de }N)},\; \underbrace{0.0525\times 0.6}_{0.0315\text{ (de }S)}) = 0.0672$ (gagnant : **$N$**) $\implies \delta^2(N) = 0.1 \times 0.0672 = \mathbf{0.00672}$, $\text{bp}^2(N) = N$.
  - Pour $S$ : $\max(\underbrace{0.084\times 0.2}_{0.0168\text{ (de }N)},\; \underbrace{0.0525\times 0.4}_{0.021\text{ (de }S)}) = 0.021$ (gagnant : **$S$**) $\implies \delta^2(S) = 0.4 \times 0.021 = \mathbf{0.0084}$, $\text{bp}^2(S) = S$.

| État | $t=0$ ($R$) | $t=1$ ($L$) | $t=2$ ($E$) |
| :--- | :-: | :-: | :-: |
| $N$ (Normal) | $0.525$ | $0.084$ *(bp: $N$)* | $0.00672$ *(bp: $N$)* |
| $S$ (Surchargé) | $0.025$ | $0.0525$ *(bp: $N$)* | **$0.0084$** *(bp: $S$)* |

- **Score Viterbi** : $P^*(O) = \max(0.00672, 0.0084) = \mathbf{0.0084}$.
- **Backtracing** :
  - $t=2$ : gagnant = **$S$** (score $0.0084$)
  - $t=1$ : on lit $\text{bp}^2(S) =$ **$S$** *(remarque : à $t=1$, $N$ avait un plus gros $\delta^1$, mais c'est bien $S$ qu'on prend en suivant le backpointer !)*
  - $t=0$ : on lit $\text{bp}^1(S) =$ **$N$**
  - **Meilleur chemin** : **$(N, S, S)$**.
- **Vérif magique** : $0.75 \times 0.7 \times 0.2 \times 0.5 \times 0.4 \times 0.4 = 0.0084$ ✔️ !

---

## Méthode 7 — BACKWARD et Décodage a posteriori (Voter jour par jour)

> 💡 **L'image** :
> - **Backward ($\beta$)** lit le film **à l'envers** (de droite à gauche) pour mesurer si le futur colle.
> - **Décodage a posteriori** colle le passé ($\alpha$) $\times$ le futur ($\beta$) dans chaque case, puis choisit l'état gagnant **colonne par colonne**.

### La recette pas à pas
1. **Tableau Backward ($\beta$)** *(rempli de droite à gauche)* :
   - **Dernière colonne ($t = T-1$)** : mets **`1`** partout ($\beta^{T-1}(y_i) = 1$).
   - **En reculant ($t = T-2 \to 0$)** : pour chaque ligne $y_i$, additionne sur tous les états suivants $y_j$ :
     $$\beta^t(y_i) = \sum_j \underbrace{P(y_j \mid y_i)}_{\text{transition } i\to j} \times \underbrace{P(O^{t+1} \mid y_j)}_{\text{émission de demain}} \times \underbrace{\beta^{t+1}(y_j)}_{\text{case de demain}}$$
   - *Contrôle* : à n'importe quelle colonne $t$, $\alpha^t(y_0)\beta^t(y_0) + \alpha^t(y_1)\beta^t(y_1)$ **doit** égaler $P(O)$ !
2. **Décodage a posteriori** :
   - Multiplie case par case $\alpha^t(y_i) \times \beta^t(y_i)$ (et divise par $P(O)$ si on te demande les pourcentages $P(S^t = y_i \mid O)$).
   - Dans **chaque colonne $t$ séparément**, choisis la ligne qui a le plus grand produit $\alpha^t\beta^t$ !

### Exemple complet : même Serveur sur $O = (R, L, E)$
- **Backward** :
  - $t = 2$ : $\beta^2(N) = 1$, $\beta^2(S) = 1$.
  - $t = 1$ *(demain $O^2 = E$)* :
    - $\beta^1(N) = 0.8\times 0.1\times 1 + 0.2\times 0.4\times 1 = 0.08 + 0.08 = \mathbf{0.16}$
    - $\beta^1(S) = 0.6\times 0.1\times 1 + 0.4\times 0.4\times 1 = 0.06 + 0.16 = \mathbf{0.22}$
  - $t = 0$ *(demain $O^1 = L$)* :
    - $\beta^0(N) = 0.8\times 0.2\times 0.16 + 0.2\times 0.5\times 0.22 = 0.0256 + 0.022 = \mathbf{0.0476}$
    - $\beta^0(S) = 0.6\times 0.2\times 0.16 + 0.4\times 0.5\times 0.22 = 0.0192 + 0.044 = \mathbf{0.0632}$
- **Produits $\alpha^t \times \beta^t$** *(la somme de chaque colonne vaut bien $P(O) = 0.02657$ ✔️)* :

| État | $t=0$ ($R$) | $t=1$ ($L$) | $t=2$ ($E$) |
| :--- | :-: | :-: | :-: |
| $N$ | **$0.525 \times 0.0476 = 0.02499$** | **$0.087 \times 0.16 = 0.01392$** | $0.01041 \times 1 = 0.01041$ |
| $S$ | $0.025 \times 0.0632 = 0.00158$ | $0.0575 \times 0.22 = 0.01265$ | **$0.01616 \times 1 = 0.01616$** |
| **Gagnant** | **$N$** | **$N$** | **$S$** |

- **Séquence a posteriori** : **$(N, N, S)$** *(différente de Viterbi $(N, S, S)$ — c'est normal !)*

---

## Méthode 8 — Passer en Domaine Logarithmique & `logsumexp`

> 💡 **L'image** : sur une longue séquence, multiplier des petits nombres écrase tout à `0` (**underflow**). Passer en `log` remplace les **$\times$ par des $+$** !

### Les 3 règles mécaniques de traduction (pour réécrire un algo en log)
1. Chaque proba $p$ devient $\log p$ (et $\alpha \to \tilde{\alpha} = \log\alpha$, $\delta \to \tilde{\delta} = \log\delta$).
2. Chaque multiplication **$\times$** devient une addition **$+$**.
3. Chaque somme **$\sum_j (\dots)$** devient **$\text{logsumexp}_j(\dots)$** *(et chaque **$\max_j$** reste simplement **$\max_j$** !)*.

**Application directe** :
- **Log-Forward** : $\tilde{\alpha}^t(S_i) = \log P(O^t\mid S_i) + \text{logsumexp}_j\big(\tilde{\alpha}^{t-1}(S_j) + \log P(S_i\mid S_j)\big)$ et $\log P(O) = \text{logsumexp}_j(\tilde{\alpha}^{T-1}(S_j))$.
- **Log-Viterbi** : $\tilde{\delta}^t(S_i) = \log P(O^t\mid S_i) + \max_j\big(\tilde{\delta}^{t-1}(S_j) + \log P(S_i\mid S_j)\big)$.

### Astuce anti-overflow (preuve en 3 lignes à connaître par cœur)
Pour éviter que $\exp(l_j)$ explose (ex. $\mathbf{l} = [7000, 8000, 9000]$), on pose $a = \max(\mathbf{l})$ et on utilise :
$$\text{logsumexp}(\mathbf{l}) = a + \text{logsumexp}(\mathbf{l} - a)$$
**Preuve** :
$$a + \log\sum_j e^{l_j - a} = \log(e^a) + \log\sum_j e^{l_j} e^{-a} = \log\left(e^a e^{-a} \sum_j e^{l_j}\right) = \log\sum_j e^{l_j}$$
*Exemple* : sur $[7000, 8000, 9000]$, avec $a = 9000$, on calcule $9000 + \log(e^{-2000} + e^{-1000} + e^0) \approx 9000 + \log(1) = \mathbf{9000}$ (sans overflow !).

---

## Méthode 9 — Comprendre & Faire 1 itération de l'algorithme EM (2 Gaussiennes)

> 💡 **L'image** : tu as des points mélangés venant de 2 groupes (Gaussiennes), sans étiquettes.
> - **Étape E** : tu calcules pour chaque point ses **pourcentages d'appartenance** (responsabilités $\gamma_{i1}$ et $\gamma_{i2} = 1 - \gamma_{i1}$).
> - **Étape M** : tu recalcules les poids, moyennes et variances par de simples **moyennes pondérées** !

### Exemple ultra-simple d'une étape M (pour voir la mécanique)
On a $N = 2$ points : $x_1 = 0$ et $x_2 = 10$.  
Supposons que l'étape E nous ait donné les responsabilités :
- Pour la Gaussienne 1 : $\gamma_{11} = 0.8$ (pour $x_1=0$) et $\gamma_{21} = 0.2$ (pour $x_2=10$) $\implies$ somme $= 1.0$.
- Pour la Gaussienne 2 : $\gamma_{12} = 0.2$ et $\gamma_{22} = 0.8$ $\implies$ somme $= 1.0$.

On applique directement les 3 formules de l'étape M :
- **Poids** : $\pi_1 = \dfrac{0.8 + 0.2}{2} = \mathbf{0.5}$, $\pi_2 = 1 - 0.5 = \mathbf{0.5}$.
- **Moyennes** :
  $$\mu_1 = \frac{0.8\times 0 + 0.2\times 10}{0.8 + 0.2} = \mathbf{2}, \qquad \mu_2 = \frac{0.2\times 0 + 0.8\times 10}{0.2 + 0.8} = \mathbf{8}$$
- **Variances** :
  $$\sigma_1^2 = \frac{0.8(0 - 2)^2 + 0.2(10 - 2)^2}{1.0} = 3.2 + 12.8 = \mathbf{16}, \qquad \sigma_2^2 = \frac{0.2(0 - 8)^2 + 0.8(10 - 8)^2}{1.0} = \mathbf{16}$$

*(Pour un HMM, c'est exactement le même principe — appelé **Baum-Welch** — où l'étape E utilise **Forward-Backward** pour calculer les pourcentages « soft » et l'étape M met à jour $\boldsymbol{\pi}, A, B$.)*

---

## 📝 Modèles de rédaction type examen *(à recopier et remplir sur ta copie)*

Remplace simplement les `[...]` par les noms et les nombres de ton nouvel énoncé !

### Modèle A — Graphe + Matrices $A, B, \boldsymbol{\pi}$
> On pose les états cachés $y_0 = [\dots]$, $y_1 = [\dots]$ et les observations $x_0 = [\dots]$, $x_1 = [\dots]$.
>
> *(Dessiner le graphe : cercles en haut avec boucles et flèches de transition ; rectangles en bas ; flèches d'émission de haut en bas.)*
>
> D'après la convention de l'énoncé ($a_{ij} = P(y_i \mid y_j)$ et $b_{ij} = P(x_i \mid y_j)$, donc **chaque colonne somme à 1** *(ou chaque ligne si $P(y_j \mid y_i)$)*) :
> $$A = \begin{pmatrix} [\dots] & [\dots] \\ [\dots] & [\dots] \end{pmatrix}, \qquad B = \begin{pmatrix} [\dots] & [\dots] \\ [\dots] & [\dots] \end{pmatrix}, \qquad \boldsymbol{\pi} = \big[[\dots],\; [\dots]\big]$$

### Modèle B — Distribution stationnaire $\boldsymbol{\pi}$
> La distribution stationnaire vérifie le système :
> $$\begin{cases} P(y_0) = P(y_0 \mid y_0)\,P(y_0) + P(y_0 \mid y_1)\,P(y_1) & (L_1) \\ P(y_0) + P(y_1) = 1 & (L_2) \end{cases}$$
> - D'après $(L_1)$ : $\big(1 - P(y_0\mid y_0)\big)\,P(y_0) = P(y_0\mid y_1)\,P(y_1) \iff P(y_0) = \dfrac{[\dots]}{[\dots]}\,P(y_1)$ *(garder la fraction exacte !)*.
> - En remplaçant dans $(L_2)$ : $\left(\dfrac{[\dots]}{[\dots]} + 1\right) P(y_1) = 1 \iff P(y_1) = [\dots]$, puis $P(y_0) = 1 - P(y_1) = [\dots]$.
> - **Conclusion** : $\boldsymbol{\pi} = \big[P(y_0),\; P(y_1)\big] = \big[[\dots],\; [\dots]\big]$ *(vérifier que la somme vaut bien $1$ !)*.

### Modèle C — Nombre de séquences & Proba $P(O \mid S)$ ou $P(O, S)$
> - **Nombre de séquences** : il y a $N = [\dots]$ états possibles à chacun des $T = [\dots]$ instants, soit $N^T = [\dots]^{[\dots]} = [\dots]$ séquences d'états possibles *(toutes les probas étant non nulles)*.
> - **Proba sachant les états** : par indépendance conditionnelle des observations, $P(O \mid S) = P(O^0 \mid S^0) \times P(O^1 \mid S^1) \times \dots \times P(O^{T-1} \mid S^{T-1})$.
> - **Proba jointe** : $P(O, S) = \pi_{S^0} \cdot P(O^0 \mid S^0) \cdot P(S^1 \mid S^0) \cdot P(O^1 \mid S^1) \cdots P(S^{T-1} \mid S^{T-2}) \cdot P(O^{T-1} \mid S^{T-1}) = [\dots]$.

### Modèle D — Algorithme Forward *(calcul de $P(O)$)*
> On applique l'algorithme Forward sur $O = (O^0, O^1, O^2)$ :
> - **Initialisation ($t = 0$, $O^0 = [\dots]$)** :
>   - $\alpha^0(y_0) = \pi_0 \cdot P(O^0 \mid y_0) = [\dots]$
>   - $\alpha^0(y_1) = \pi_1 \cdot P(O^0 \mid y_1) = [\dots]$
> - **Récurrence ($t = 1$, $O^1 = [\dots]$)** :
>   - $\alpha^1(y_0) = P(O^1 \mid y_0)\big[\alpha^0(y_0)\,P(y_0\mid y_0) + \alpha^0(y_1)\,P(y_0\mid y_1)\big] = [\dots]$
>   - $\alpha^1(y_1) = P(O^1 \mid y_1)\big[\alpha^0(y_0)\,P(y_1\mid y_0) + \alpha^0(y_1)\,P(y_1\mid y_1)\big] = [\dots]$
> - *(Même chose pour $t = 2$, $O^2 = [\dots]$.)*
> - **Tableau récapitulatif des $\alpha$** *(lignes = $y_0, y_1$ ; colonnes = $t=0, 1, 2$)* :
>
> | État | $t=0$ ($O^0$) | $t=1$ ($O^1$) | $t=2$ ($O^2$) |
> | :--- | :-: | :-: | :-: |
> | $y_0$ | $[\dots]$ | $[\dots]$ | $[\dots]$ |
> | $y_1$ | $[\dots]$ | $[\dots]$ | $[\dots]$ |
>
> - **Terminaison** : $P(O) = \alpha^2(y_0) + \alpha^2(y_1) = [\dots]$.

### Modèle E — Algorithme de Viterbi *(meilleur chemin + score)*
> On applique l'algorithme de Viterbi sur $O = (O^0, O^1, O^2)$ :
> - **Initialisation ($t = 0$, $O^0 = [\dots]$)** :
>   - $\delta^0(y_0) = \pi_0 \cdot P(O^0 \mid y_0) = [\dots]$
>   - $\delta^0(y_1) = \pi_1 \cdot P(O^0 \mid y_1) = [\dots]$
> - **Récurrence ($t = 1$, $O^1 = [\dots]$)** :
>   - $\delta^1(y_0) = P(O^1 \mid y_0)\max\big(\delta^0(y_0)\,P(y_0\mid y_0),\; \delta^0(y_1)\,P(y_0\mid y_1)\big) = [\dots]$, $\quad \text{bp}^1(y_0) = [\dots]$
>   - $\delta^1(y_1) = P(O^1 \mid y_1)\max\big(\delta^0(y_0)\,P(y_1\mid y_0),\; \delta^0(y_1)\,P(y_1\mid y_1)\big) = [\dots]$, $\quad \text{bp}^1(y_1) = [\dots]$
> - *(Même chose pour $t = 2$, $O^2 = [\dots]$.)*
> - **Tableau récapitulatif** :
>
> | État | $t=0$ ($O^0$) | $t=1$ ($O^1$) | $t=2$ ($O^2$) |
> | :--- | :-: | :-: | :-: |
> | $y_0$ | $[\dots]$ | $[\dots]$ *(bp: $[\dots]$)* | $[\dots]$ *(bp: $[\dots]$)* |
> | $y_1$ | $[\dots]$ | $[\dots]$ *(bp: $[\dots]$)* | $[\dots]$ *(bp: $[\dots]$)* |
>
> - **Terminaison & Backtracing** :
>   - **Score Viterbi** : $P^*(O) = \max\big(\delta^2(y_0),\, \delta^2(y_1)\big) = [\dots]$.
>   - Dernier état optimal : $S_*^2 = [\dots]$ ; puis $S_*^1 = \text{bp}^2(S_*^2) = [\dots]$ ; puis $S_*^0 = \text{bp}^1(S_*^1) = [\dots]$.
>   - **Conclusion** : la meilleure séquence d'états est **$(S_*^0, S_*^1, S_*^2)$** avec un score Viterbi de **$[\dots]$**.  
>   *(Au brouillon, faire la vérif magique : $\pi_{S_*^0} P(O^0\mid S_*^0) P(S_*^1\mid S_*^0) \cdots = P^*(O)$ !)*

### Modèle F — Backward + Décodage a posteriori
> - **Backward (de droite à gauche)** : $\beta^2(y_0) = \beta^2(y_1) = 1$, puis pour $t = 1$ et $t = 0$ : $\beta^t(y_i) = \sum_j P(y_j\mid y_i)\,P(O^{t+1}\mid y_j)\,\beta^{t+1}(y_j)$.
> - **Décodage a posteriori** : on remplit le tableau des produits $\alpha^t(y_i)\,\beta^t(y_i)$ *(contrôle : chaque colonne somme à $P(O)$)* et on choisit dans chaque colonne $t$ l'état $S_*^t = \arg\max_i \alpha^t(y_i)\,\beta^t(y_i)$.
> - **Conclusion** : la séquence obtenue par décodage a posteriori est $(S_*^0, S_*^1, S_*^2)$.
