# Cahier d'exercices — Décision sous incertitude

> **Mode d'emploi :** Traite chaque exercice sur papier sans regarder les solutions. Toutes les **Corrections** détaillées sont regroupées en bas de page.

---

## Exercice 1 — Ignorance totale, Leximin et limites de Savage

Une entreprise hésite entre quatre stratégies commerciales ($a_1, a_2, a_3, a_4$) face à trois états économiques ($s_1$ : récession, $s_2$ : stagnation, $s_3$ : expansion). La matrice d'utilités est :

| | $s_1$ (récession) | $s_2$ (stagnation) | $s_3$ (expansion) |
| :--- | :---: | :---: | :---: |
| **$a_1$** | $2$ | $6$ | $10$ |
| **$a_2$** | $4$ | $5$ | $7$ |
| **$a_3$** | $2$ | $8$ | $8$ |
| **$a_4$** | $1$ | $5$ | $7$ |

1. Y a-t-il une action strictement ou faiblement dominée ? Si oui, laquelle ?
2. Déterminer la ou les décisions optimales selon **Wald (Maximin)**, **Maximax**, **Laplace**, **Hurwicz** ($\alpha = 0{,}4$) et **Savage (Minimax Regret)**.
3. Donner le classement complet des actions selon **Leximin**.
4. Pour quelles valeurs de $\alpha \in [0, 1]$ le critère de **Hurwicz** choisit-il $a_2$ ?
5. On ajoute une 5ème action $a_5$ dont les utilités sont $(2, 12, 6)$. Recalculer les regrets de **Savage** pour $a_1, a_2, a_3$ : que constatez-vous sur le classement entre $a_1$ et $a_3$ ? Quelle propriété est violée ?

---

## Exercice 2 — Utilité espérée, assurance et attitude face au risque

Un automobiliste loue une voiture. En cas d'accident responsable (probabilité subjective $p$), il doit payer une franchise de $1200$ €. Le loueur lui propose une assurance rachat de franchise au prix de $30$ €. Son capital initial est noté $W_0 = 2000$ €.

1. **Décideur neutre au risque ($u(x) = x$) :** à partir de quelle probabilité subjective $p$ le client a-t-il intérêt à souscrire l'assurance ?
2. **Décideur averse au risque :** on suppose maintenant que $u(x) = \sqrt{x}$ et que $p = 0{,}02$ (soit $2\%$).
   - Vérifier que ce décideur est bien averse au risque.
   - Comparer $EU(\text{Assurance})$ et $EU(\text{Sans assurance})$. Quelle décision prend-il ?
   - Calculer l'**équivalent certain ($EC$)** et la **prime de risque ($\rho$)** de la décision « Sans assurance ».
3. **Seuil général sur $u$ (style TD Loto / Détaillant) :** Un commerçant peut soit garder $200$ k€ sûrs ($\overline{A}$), soit investir ($A$) pour obtenir $600$ k€ avec probabilité $0{,}6$ ou $0$ k€ avec probabilité $0{,}4$. En normalisant $u(0) = 0$ :
   - À quelle condition sur le rapport $\frac{u(200)}{u(600)}$ choisit-il d'investir ($A$) ?
   - À quelle condition sur ce même rapport diriez-vous que le commerçant est **averse au risque** ?

---

## Exercice 3 — Théorie des possibilités : preuve, intervalle flou et $U_{\text{opt}} / U_{\text{pess}}$

### Partie A — Propriété et intervalle flou continu
1. Démontrer que pour toute distribution de possibilité normalisée $\pi$ sur $S$ et tout événement $A \subseteq S$ :
   $$N(A) > 0 \implies \Pi(A) = 1$$
2. Un capteur mesure une température estimée à $10^\circ\text{C}$ avec une marge d'erreur maximale de $4^\circ\text{C}$. Cette information est modélisée par une distribution de possibilité **triangulaire** de noyau $\{10\}$ ($\pi(10) = 1$) et de support $[6, 14]$ ($\pi$ est linéaire sur $[6, 10]$ et sur $[10, 14]$, et nulle ailleurs).
   Calculer $\Pi$ et $N$ pour les événements :
   - $E_1$ : « la température est supérieure ou égale à $8^\circ\text{C}$ » ($T \ge 8$),
   - $E_2$ : « la température est supérieure ou égale à $12^\circ\text{C}$ » ($T \ge 12$).

### Partie B — Utilités possibilistes qualitatives
On considère 3 états de marché : $M$ (Moyen), $F$ (Faible), $H$ (Hausse) avec $\pi(M) = 1$, $\pi(F) = 0{,}6$, $\pi(H) = 0{,}2$. Les utilités normalisées dans $[0, 1]$ de trois placements sont :

| | $H$ ($\pi = 0{,}2$) | $M$ ($\pi = 1$) | $F$ ($\pi = 0{,}6$) |
| :--- | :---: | :---: | :---: |
| **$a_1$ (Résidence)** | $1{,}0$ | $0{,}4$ | $0{,}0$ |
| **$a_2$ (Immeuble)** | $0{,}8$ | $0{,}6$ | $0{,}2$ |
| **$a_3$ (Aucun)** | $0{,}5$ | $0{,}5$ | $0{,}5$ |

1. Calculer $U_{\text{opt}}$ et $U_{\text{pess}}$ pour chaque action. Quelle décision choisit un décideur optimiste ? Un décideur pessimiste ?
2. On remplace $\pi(F) = 0{,}6$ par un paramètre $\alpha \in [0, 1]$ (en gardant $\pi(M)=1$ et $\pi(H)=0{,}2$). À quelle condition sur $\alpha$ le décideur **pessimiste** préfère-t-il $a_2$ (Immeuble) à $a_3$ (Aucun) ?

---

## Exercice 4 — Probabilités imprécises ($\underline{P}$) et Intégrale de Choquet

Un épargnant doit choisir entre trois placements selon l'évolution de l'économie $S = \{C\text{ (Croissance)},\; S\text{ (Stabilité)},\; B\text{ (Baisse)}\}$.
Les économistes estiment que :
$$P(C) \in [0{,}1,\; 0{,}3] \qquad \text{et} \qquad P(S) \in [0{,}5,\; 0{,}7]$$
(et $P(C) + P(S) + P(B) = 1$). Les utilités des trois placements sont :

| | $C$ (Croissance) | $S$ (Stabilité) | $B$ (Baisse) |
| :--- | :---: | :---: | :---: |
| **$a_1$ (Actions)** | $8$ | $5$ | $1$ |
| **$a_2$ (Livret garanti)** | $4$ | $4$ | $4$ |
| **$a_3$ (Fonds défensif)** | $2$ | $6$ | $5$ |

1. Donner l'intervalle de variation de $P(B)$, puis calculer la **probabilité inférieure** $\underline{P}(E)$ pour les événements : $\{C\}$, $\{S\}$, $\{B\}$, $\{C, S\}$, $\{C, B\}$, $\{S, B\}$ et $\{C, S, B\}$.
2. Calculer l'utilité espérée pessimiste ($\Gamma$-maximin) de chaque placement en utilisant l'**intégrale de Choquet** $C_{\underline{P}}(a_i)$.
3. Quel placement choisit l'épargnant ? Vérifier pour $a_3$ qu'on retrouve bien la même valeur en cherchant directement la pire distribution $P \in \mathcal{P}$.

---

## Exercice 5 — Intégrale de Choquet générale et RDU (Rank-Dependent Utility)

On considère une loterie sur 3 états $S = \{s_1, s_2, s_3\}$ de probabilités connues $P(s_1) = 0{,}2$, $P(s_2) = 0{,}5$, $P(s_3) = 0{,}3$.
On utilise un modèle **RDU** (intégrale de Choquet avec capacité $\mu(E) = \varphi(P(E))$) où la fonction de déformation est $\varphi(p) = p^2$.

1. La fonction $\varphi(p) = p^2$ traduit-elle une attitude **pessimiste** ou **optimiste** vis-à-vis des probabilités ? Justifier.
2. Calculer l'utilité espérée classique $EU(a)$ et l'utilité de Choquet $C_\mu(a)$ pour les deux actions :
   - $a$ : $u(a, s_1) = 10$, $u(a, s_2) = 2$, $u(a, s_3) = 6$
   - $b$ : $u(b, s_1) = 4$, $u(b, s_2) = 4$, $u(b, s_3) = 4$
3. Quelle action est choisie par $EU$ ? Par $C_\mu$ (RDU) ? Commenter.

---

## Exercice 6 — Fonctions de croyance, fusion de masses et décision (type annale)

Un drone de secours cherche une balise dans une zone découpée en 3 secteurs $S = \{Z_1, Z_2, Z_3\}$.
- Le **capteur 1** (fiabilité $0{,}7$) indique que la balise est dans $\{Z_1, Z_2\}$.
- Le **capteur 2** (fiabilité $0{,}6$) indique que la balise est dans $\{Z_2, Z_3\}$.

1. Modéliser les informations des capteurs 1 et 2 par deux fonctions de masse $m_1$ et $m_2$.
2. Fusionner $m_1$ et $m_2$ par la combinaison conjonctive :
   $$m_{1,2}(A) = \sum_{B \cap C = A} m_1(B)\, m_2(C)$$
   Quel est le degré de contradiction entre ces deux capteurs ?
3. À partir de $m_{1,2}$, donner les encadrements $Bel_{1,2}(\cdot) \le P(\cdot) \le Pl_{1,2}(\cdot)$ pour $\{Z_2\}$ et pour $\{Z_1\}$.
4. On dispose de deux actions d'intervention dont les utilités selon la vraie position de la balise sont :

| | $Z_1$ | $Z_2$ | $Z_3$ |
| :--- | :---: | :---: | :---: |
| **$a_1$ (Intervention ciblée en $Z_2$)** | $-10$ | $100$ | $-10$ |
| **$a_2$ (Balayage large de $Z_1$ et $Z_2$)** | $40$ | $40$ | $-20$ |

   - Calculer pour $a_1$ et $a_2$ : l'utilité pessimiste $C_{Bel}$, l'utilité optimiste $C_{Pl}$, ainsi que la distribution pignistique $q(s) = \sum_{E : s \in E} \frac{m_{1,2}(E)}{|E|}$ et l'utilité espérée $EU_q$.
   - Vérifier numériquement que $C_{Bel}(a_i) \le EU_q(a_i) \le C_{Pl}(a_i)$.
5. Un **troisième capteur** (fiabilité $0{,}5$) signale que la balise est dans $\{Z_3\}$ ($m_3(\{Z_3\}) = 0{,}5$, $m_3(S) = 0{,}5$). Sans tout recalculer, quel est le **degré de contradiction** $m_{1,2,3}(\emptyset)$ lors de la fusion de $m_{1,2}$ avec $m_3$ ?

---

## Exercice 7 — Questions de cours (type examen)

1. Expliquer en quelques lignes ce que montre le **paradoxe d'Allais** et quel axiome de von Neumann-Morgenstern il remet en cause.
2. Expliquer ce que montre le **paradoxe d'Ellsberg** et pourquoi la théorie de l'utilité espérée ne peut pas le modéliser.
3. Pourquoi dit-on que la fonction d'utilité VNM est unique « à une transformation affine positive près » ?
4. Quelle est la différence d'attitude entre un décideur utilisant $C_{Bel}$ et un décideur utilisant $EU_q$ (distribution pignistique) face à une fonction de masse $m$ ?

---

# Corrections

## Correction — Exercice 1 — Ignorance totale, Leximin et limites de Savage

1. **Dominance :** Pour tous les états, $u(a_4, s) \le u(a_2, s)$ avec inégalité stricte en $s_1$ ($1 < 4$) : **$a_2$ domine faiblement $a_4$** (et on remarque aussi $1 < 2, 5 < 6, 7 < 10$ donc **$a_1$ domine strictement $a_4$** !). On peut donc éliminer $a_4$.

2. **Critères sous ignorance totale :**
   - **Wald (Maximin) :** $W(a_1) = 2$, $W(a_2) = 4$, $W(a_3) = 2$, $W(a_4) = 1 \implies$ **$a_2$** (valeur $4$).
   - **Maximax :** $M(a_1) = 10$, $M(a_2) = 7$, $M(a_3) = 8$, $M(a_4) = 7 \implies$ **$a_1$** (valeur $10$).
   - **Laplace :**
     - $L(a_1) = (2+6+10)/3 = 6$
     - $L(a_2) = (4+5+7)/3 = 16/3 \approx 5{,}33$
     - $L(a_3) = (2+8+8)/3 = 6$
     - $L(a_4) = (1+5+7)/3 = 13/3 \approx 4{,}33$
     - $\implies$ **$a_1$ et $a_3$ ex-æquo** (valeur $6$).
   - **Hurwicz ($\alpha = 0{,}4$) :** $H_{0{,}4}(a) = 0{,}4 \max + 0{,}6 \min$
     - $H_{0{,}4}(a_1) = 0{,}4(10) + 0{,}6(2) = 5{,}2$
     - $H_{0{,}4}(a_2) = 0{,}4(7) + 0{,}6(4) = 5{,}2$
     - $H_{0{,}4}(a_3) = 0{,}4(8) + 0{,}6(2) = 4{,}4$
     - $H_{0{,}4}(a_4) = 0{,}4(7) + 0{,}6(1) = 3{,}4$
     - $\implies$ **$a_1$ et $a_2$ ex-æquo** (valeur $5{,}2$).
   - **Savage (Minimax Regret) :**
     - Maximum par colonne : $M_1 = 4$, $M_2 = 8$, $M_3 = 10$.
     - Regrets $R(a_i, s_j)$ :
       - $a_1$ : $(2, 2, 0) \implies S(a_1) = 2$
       - $a_2$ : $(0, 3, 3) \implies S(a_2) = 3$
       - $a_3$ : $(2, 0, 2) \implies S(a_3) = 2$
       - $a_4$ : $(3, 3, 3) \implies S(a_4) = 3$
     - $\implies$ **$a_1$ et $a_3$ ex-æquo** (regret max $= 2$).

3. **Classement Leximin :**
   Vecteurs triés par ordre croissant :
   - $a_2 \to (4, 5, 7)$
   - $a_3 \to (2, 8, 8)$
   - $a_1 \to (2, 6, 10)$
   - $a_4 \to (1, 5, 7)$
   Ordre complet : **$a_2 \succ_{\text{leximin}} a_3 \succ_{\text{leximin}} a_1 \succ_{\text{leximin}} a_4$**.

4. **Condition sur $\alpha$ pour que Hurwicz choisisse $a_2$ :**
   $H_\alpha(a_1) = 2 + 8\alpha$, $H_\alpha(a_2) = 4 + 3\alpha$, $H_\alpha(a_3) = 2 + 6\alpha$ ($\le H_\alpha(a_1)$).
   Il faut $4 + 3\alpha \ge 2 + 8\alpha \iff 5\alpha \le 2 \iff \mathbf{\alpha \in [0,\; 0{,}4]}$.

5. **Ajout de $a_5 = (2, 12, 6)$ :**
   Les maxima par colonne deviennent $M_1 = 4$, $M_2 = \mathbf{12}$, $M_3 = 10$.
   - Regrets de $a_1$ : $(2, 6, 0) \implies S(a_1) = 6$.
   - Regrets de $a_2$ : $(0, 7, 3) \implies S(a_2) = 7$.
   - Regrets de $a_3$ : $(2, 4, 2) \implies S(a_3) = 4$.
   - Regrets de $a_5$ : $(2, 0, 4) \implies S(a_5) = 4$.
   Alors que $a_1$ et $a_3$ étaient ex-æquo avant l'ajout de $a_5$, on obtient maintenant $a_3 \succ a_1$ ! Cela illustre la **violation de l'indépendance vis-à-vis des alternatives non pertinentes (IIA)** par le critère de Savage.

---

## Correction — Exercice 2 — Utilité espérée, assurance et attitude face au risque

1. **Client neutre au risque ($u(x) = x$) :**
   - Avec assurance : capital certain $= W_0 - 30 = 1970$ €.
   - Sans assurance : espérance $= p(W_0 - 1200) + (1-p)W_0 = W_0 - 1200p$.
   - Il prend l'assurance si $W_0 - 30 \ge W_0 - 1200p \iff 1200p \ge 30 \iff \mathbf{p \ge \frac{30}{1200} = 0{,}025}$ (soit $2{,}5\%$).

2. **Client averse au risque ($u(x) = \sqrt{x}$, $p = 0{,}02$) :**
   - $u'(x) = \frac{1}{2\sqrt{x}} > 0$ et $u''(x) = -\frac{1}{4x^{3/2}} < 0$ : $u$ est strictement **concave**, donc le client est **averse au risque**.
   - $EU(\text{Assurance}) = \sqrt{1970} \approx 44{,}3847$.
   - $EU(\text{Sans assurance}) = 0{,}02\sqrt{800} + 0{,}98\sqrt{2000} \approx 0{,}02(28{,}2843) + 0{,}98(44{,}7214) = 0{,}5657 + 43{,}8269 = 44{,}3926$.
   - Comme $44{,}3926 > 44{,}3847$, il **ne prend pas l'assurance** (de très peu).
   - **Équivalent certain** de « Sans assurance » : $EC = (44{,}3926)^2 \approx 1970{,}70$ €.
   - **Espérance monétaire** de « Sans assurance » : $\mathbb{E}[X] = 2000 - 1200(0{,}02) = 1976$ €.
   - **Prime de risque :** $\rho = \mathbb{E}[X] - EC \approx 1976 - 1970{,}70 = \mathbf{5{,}30\text{ €}} > 0$.

3. **Seuil général sur $u$ (commerçant, $u(0) = 0$) :**
   - $EU(A) = 0{,}6\,u(600) + 0{,}4\,u(0) = 0{,}6\,u(600)$ et $EU(\overline{A}) = u(200)$.
   - Il investit ($A$) ssi $0{,}6\,u(600) \ge u(200) \iff \mathbf{\frac{u(200)}{u(600)} \le 0{,}6}$.
   - **Aversion au risque :** la concavité de $u$ impose que pour $200 = \frac{1}{3}(600) + \frac{2}{3}(0)$, on ait $u(200) > \frac{1}{3}u(600) + \frac{2}{3}u(0)$, c'est-à-dire $\mathbf{\frac{u(200)}{u(600)} > \frac{1}{3}}$.

---

## Correction — Exercice 3 — Théorie des possibilités : preuve, intervalle flou et $U_{\text{opt}} / U_{\text{pess}}$

### Partie A
1. **Démonstration :**
   Par définition, $N(A) = 1 - \Pi(\overline{A})$. Donc :
   $$N(A) > 0 \iff 1 - \Pi(\overline{A}) > 0 \iff \Pi(\overline{A}) < 1$$
   Or la distribution $\pi$ est normalisée, donc $\Pi(S) = \max_{s \in S} \pi(s) = 1$. Comme $S = A \cup \overline{A}$, on a $\max(\Pi(A), \Pi(\overline{A})) = 1$. Puisque $\Pi(\overline{A}) < 1$, on a nécessairement **$\Pi(A) = 1$**.

2. **Intervalle flou triangulaire** (noyau $\{10\}$, support $[6, 14]$) :
   Équation des pentes : $\pi(x) = \frac{x - 6}{4}$ sur $[6, 10]$ et $\pi(x) = \frac{14 - x}{4}$ sur $[10, 14]$.
   - **Pour $E_1 = [8, +\infty[$ :**
     - $10 \in E_1 \implies \mathbf{\Pi(E_1) = 1}$.
     - $\overline{E_1} = ]-\infty, 8[ \implies \Pi(\overline{E_1}) = \sup_{x < 8} \pi(x) = \pi(8) = \frac{8 - 6}{4} = 0{,}5$.
     - Donc $\mathbf{N(E_1) = 1 - 0{,}5 = 0{,}5}$.
   - **Pour $E_2 = [12, +\infty[$ :**
     - $\mathbf{\Pi(E_2) = \sup_{x \ge 12} \pi(x) = \pi(12) = \frac{14 - 12}{4} = 0{,}5}$.
     - $10 \in \overline{E_2} \implies \Pi(\overline{E_2}) = 1 \implies \mathbf{N(E_2) = 0}$ (cohérent avec la propriété 1 : $\Pi(E_2) < 1 \Rightarrow N(E_2) = 0$).

### Partie B
1. **Calcul de $U_{\text{opt}}(a) = \max_s \min(\pi(s), u(a, s))$ :**
   - $U_{\text{opt}}(a_1) = \max(\min(0{,}2, 1{,}0),\; \min(1, 0{,}4),\; \min(0{,}6, 0{,}0)) = \max(0{,}2,\; 0{,}4,\; 0) = \mathbf{0{,}4}$.
   - $U_{\text{opt}}(a_2) = \max(\min(0{,}2, 0{,}8),\; \min(1, 0{,}6),\; \min(0{,}6, 0{,}2)) = \max(0{,}2,\; 0{,}6,\; 0{,}2) = \mathbf{0{,}6}$.
   - $U_{\text{opt}}(a_3) = \max(\min(0{,}2, 0{,}5),\; \min(1, 0{,}5),\; \min(0{,}6, 0{,}5)) = \mathbf{0{,}5}$.
   $\implies$ Le décideur **optimiste** choisit **$a_2$ (Immeuble)**.

   **Calcul de $U_{\text{pess}}(a) = \min_s \max(1 - \pi(s), u(a, s))$ :**
   On a $1 - \pi(H) = 0{,}8$, $1 - \pi(M) = 0$, $1 - \pi(F) = 0{,}4$.
   - $U_{\text{pess}}(a_1) = \min(\max(0{,}8, 1{,}0),\; \max(0, 0{,}4),\; \max(0{,}4, 0{,}0)) = \min(1{,}0,\; 0{,}4,\; 0{,}4) = \mathbf{0{,}4}$.
   - $U_{\text{pess}}(a_2) = \min(\max(0{,}8, 0{,}8),\; \max(0, 0{,}6),\; \max(0{,}4, 0{,}2)) = \min(0{,}8,\; 0{,}6,\; 0{,}4) = \mathbf{0{,}4}$.
   - $U_{\text{pess}}(a_3) = \min(\max(0{,}8, 0{,}5),\; \max(0, 0{,}5),\; \max(0{,}4, 0{,}5)) = \min(0{,}8,\; 0{,}5,\; 0{,}5) = \mathbf{0{,}5}$.
   $\implies$ Le décideur **pessimiste** choisit **$a_3$ (Aucun)**.

2. **Condition sur $\alpha = \pi(F)$ pour que le décideur pessimiste préfère $a_2$ à $a_3$ :**
   - $U_{\text{pess}}(a_3) = 0{,}5$ (car $\min_s \max(1-\pi(s), 0{,}5) = 0{,}5$ dès que $\pi(M)=1$).
   - $U_{\text{pess}}(a_2) = \min\big(0{,}8,\; 0{,}6,\; \max(1 - \alpha,\; 0{,}2)\big) = \min(0{,}6,\; \max(1 - \alpha,\; 0{,}2))$.
   Pour avoir $U_{\text{pess}}(a_2) > 0{,}5$, il faut $\max(1 - \alpha, 0{,}2) > 0{,}5 \iff 1 - \alpha > 0{,}5 \iff \mathbf{\alpha < 0{,}5}$.
   *(En dessous de $0{,}5$, la baisse devient suffisamment peu plausible pour que le risque en $F$ ne fasse plus passer $a_2$ sous $0{,}5$.)*

---

## Correction — Exercice 4 — Probabilités imprécises ($\underline{P}$) et Intégrale de Choquet

1. **Intervalle de $P(B)$ et probabilité inférieure $\underline{P}$ :**
   $P(B) = 1 - P(C) - P(S) \in [1 - 0{,}3 - 0{,}7,\; 1 - 0{,}1 - 0{,}5] = \mathbf{[0,\; 0{,}4]}$.
   Avec la formule $\underline{P}(E) = \max\left(\sum_{s \in E} \underline{p}_s,\; 1 - \sum_{s \notin E} \overline{p}_s\right)$ :
   - $\underline{P}(\{C\}) = 0{,}1$, $\quad \underline{P}(\{S\}) = 0{,}5$, $\quad \underline{P}(\{B\}) = 0$.
   - $\underline{P}(\{C, S\}) = \max(0{,}1 + 0{,}5,\; 1 - 0{,}4) = \mathbf{0{,}6}$.
   - $\underline{P}(\{C, B\}) = \max(0{,}1 + 0,\; 1 - 0{,}7) = \mathbf{0{,}3}$.
   - $\underline{P}(\{S, B\}) = \max(0{,}5 + 0,\; 1 - 0{,}3) = \mathbf{0{,}7}$.
   - $\underline{P}(\{C, S, B\}) = \mathbf{1}$.

2. **Calcul des intégrales de Choquet $C_{\underline{P}}$ :**
   - **$a_1$ (Actions) :** $u(B)=1 \le u(S)=5 \le u(C)=8$.
     $$C_{\underline{P}}(a_1) = 1 \cdot \underline{P}(\{B, S, C\}) + (5 - 1)\cdot \underline{P}(\{S, C\}) + (8 - 5)\cdot \underline{P}(\{C\})$$
     $$= 1(1) + 4(0{,}6) + 3(0{,}1) = 1 + 2{,}4 + 0{,}3 = \mathbf{3{,}7}$$
   - **$a_2$ (Livret garanti) :** $u = 4$ partout $\implies C_{\underline{P}}(a_2) = \mathbf{4{,}0}$.
   - **$a_3$ (Fonds défensif) :** $u(C)=2 \le u(B)=5 \le u(S)=6$.
     $$C_{\underline{P}}(a_3) = 2 \cdot \underline{P}(\{C, B, S\}) + (5 - 2)\cdot \underline{P}(\{B, S\}) + (6 - 5)\cdot \underline{P}(\{S\})$$
     $$= 2(1) + 3(0{,}7) + 1(0{,}5) = 2 + 2{,}1 + 0{,}5 = \mathbf{4{,}6}$$

3. **Décision et vérification directe :**
   L'épargnant choisit **$a_3$ (Fonds défensif)** ($4{,}6 > 4{,}0 > 3{,}7$).
   *Vérification pour $a_3$ :* pour minimiser $2P(C) + 6P(S) + 5P(B)$, on place le maximum de masse sur le pire état $C$ ($P(C) = 0{,}3$), le minimum sur le meilleur état $S$ ($P(S) = 0{,}5$), et le reste sur $B$ ($P(B) = 0{,}2$). On obtient $2(0{,}3) + 6(0{,}5) + 5(0{,}2) = 0{,}6 + 3{,}0 + 1{,}0 = 4{,}6$. Exact !

---

## Correction — Exercice 5 — Intégrale de Choquet générale et RDU

1. **Attitude :** Pour tout $p \in ]0, 1[$, $\varphi(p) = p^2 < p$ (fonction strictement **convexe**). Comme les événements associés aux grands gains reçoivent des probabilités $\mu(A_{(i)}) = P(A_{(i)})^2$ plus faibles que $P(A_{(i)})$, les grands gains sont **sous-pondérés** : cela traduit une attitude **pessimiste**.

2. **Calculs de $EU$ et $C_\mu$ :**
   - **Pour $a$ :** $(u(s_1)=10,\; u(s_2)=2,\; u(s_3)=6)$.
     - $EU(a) = 0{,}2(10) + 0{,}5(2) + 0{,}3(6) = 2 + 1 + 1{,}8 = \mathbf{4{,}8}$.
     - Tri croissant : $s_{(1)} = s_2$ ($u=2$), $s_{(2)} = s_3$ ($u=6$), $s_{(3)} = s_1$ ($u=10$).
     - Ensembles de niveau et capacités $\mu(E) = P(E)^2$ :
       - $A_{(1)} = S \implies P = 1 \implies \mu(A_{(1)}) = 1$.
       - $A_{(2)} = \{s_3, s_1\} \implies P = 0{,}3 + 0{,}2 = 0{,}5 \implies \mu(A_{(2)}) = 0{,}5^2 = 0{,}25$.
       - $A_{(3)} = \{s_1\} \implies P = 0{,}2 \implies \mu(A_{(3)}) = 0{,}2^2 = 0{,}04$.
     - Intégrale de Choquet :
       $$C_\mu(a) = 2(1) + (6 - 2)(0{,}25) + (10 - 6)(0{,}04) = 2 + 1 + 0{,}16 = \mathbf{3{,}16}$$
   - **Pour $b$ (gain certain $4$) :** $EU(b) = \mathbf{4}$ et $C_\mu(b) = 4 \cdot \mu(S) = \mathbf{4}$.

3. **Commentaire :** $EU$ choisit **$a$** ($4{,}8 > 4$), mais le modèle RDU pessimiste choisit **$b$** ($4 > 3{,}16$), car il pénalise fortement la probabilité de réaliser les meilleurs scénarios.

---

## Correction — Exercice 6 — Fonctions de croyance, fusion de masses et décision

1. **Modélisation :**
   - $m_1(\{Z_1, Z_2\}) = 0{,}7$, $\quad m_1(S) = 0{,}3$.
   - $m_2(\{Z_2, Z_3\}) = 0{,}6$, $\quad m_2(S) = 0{,}4$.

2. **Fusion conjonctive $m_{1,2}$ :**

| $m_1 \backslash m_2$ | $\{Z_2, Z_3\}$ ($0{,}6$) | $S$ ($0{,}4$) |
| :--- | :---: | :---: |
| **$\{Z_1, Z_2\}$ ($0{,}7$)** | $\{Z_2\}$ : $0{,}42$ | $\{Z_1, Z_2\}$ : $0{,}28$ |
| **$S$ ($0{,}3$)** | $\{Z_2, Z_3\}$ : $0{,}18$ | $S$ : $0{,}12$ |

   Donc $m_{1,2}(\{Z_2\}) = 0{,}42$, $m_{1,2}(\{Z_1, Z_2\}) = 0{,}28$, $m_{1,2}(\{Z_2, Z_3\}) = 0{,}18$, $m_{1,2}(S) = 0{,}12$.
   Aucune intersection n'est vide : le **degré de contradiction est $K = m_{1,2}(\emptyset) = 0$**.

3. **Encadrements $Bel \le P \le Pl$ :**
   - Pour $\{Z_2\}$ : $Bel_{1,2}(\{Z_2\}) = m_{1,2}(\{Z_2\}) = \mathbf{0{,}42}$ ; $Pl_{1,2}(\{Z_2\}) = 0{,}42 + 0{,}28 + 0{,}18 + 0{,}12 = \mathbf{1{,}00}$.
     Donc **$0{,}42 \le P(\{Z_2\}) \le 1$**.
   - Pour $\{Z_1\}$ : $Bel_{1,2}(\{Z_1\}) = \mathbf{0}$ ; $Pl_{1,2}(\{Z_1\}) = m_{1,2}(\{Z_1, Z_2\}) + m_{1,2}(S) = 0{,}28 + 0{,}12 = \mathbf{0{,}40}$.
     Donc **$0 \le P(\{Z_1\}) \le 0{,}40$**.

4. **Décision sous $m_{1,2}$ :**
   - **Utilité pessimiste $C_{Bel}(a) = \sum_E m_{1,2}(E) \min_{s \in E} u(a, s)$ :**
     - $C_{Bel}(a_1) = 0{,}42(100) + 0{,}28(-10) + 0{,}18(-10) + 0{,}12(-10) = 42 - 5{,}8 = \mathbf{36{,}2}$.
     - $C_{Bel}(a_2) = 0{,}42(40) + 0{,}28(40) + 0{,}18(-20) + 0{,}12(-20) = 28 - 6 = \mathbf{22{,}0}$.
   - **Utilité optimiste $C_{Pl}(a) = \sum_E m_{1,2}(E) \max_{s \in E} u(a, s)$ :**
     - $C_{Pl}(a_1) = (0{,}42 + 0{,}28 + 0{,}18 + 0{,}12) \times 100 = \mathbf{100}$.
     - $C_{Pl}(a_2) = (0{,}42 + 0{,}28 + 0{,}18 + 0{,}12) \times 40 = \mathbf{40}$.
   - **Distribution pignistique $q$ :**
     - $q(Z_1) = \frac{0{,}28}{2} + \frac{0{,}12}{3} = 0{,}14 + 0{,}04 = \mathbf{0{,}18}$.
     - $q(Z_2) = 0{,}42 + \frac{0{,}28}{2} + \frac{0{,}18}{2} + \frac{0{,}12}{3} = 0{,}42 + 0{,}14 + 0{,}09 + 0{,}04 = \mathbf{0{,}69}$.
     - $q(Z_3) = \frac{0{,}18}{2} + \frac{0{,}12}{3} = 0{,}09 + 0{,}04 = \mathbf{0{,}13}$.
     *(Vérification : $0{,}18 + 0{,}69 + 0{,}13 = 1$.)*
   - **Utilités espérées $EU_q$ :**
     - $EU_q(a_1) = 0{,}18(-10) + 0{,}69(100) + 0{,}13(-10) = -1{,}8 + 69 - 1{,}3 = \mathbf{65{,}9}$.
     - $EU_q(a_2) = 0{,}18(40) + 0{,}69(40) + 0{,}13(-20) = 7{,}2 + 27{,}6 - 2{,}6 = \mathbf{32{,}2}$.
   - **Vérification de l'encadrement :** $36{,}2 \le 65{,}9 \le 100$ et $22{,}0 \le 32{,}2 \le 40$. Ici, tous les critères recommandent **$a_1$**.

5. **Degré de contradiction avec le capteur 3 :**
   L'intersection $B \cap C$ est vide uniquement lorsque $C = \{Z_3\}$ (masse $0{,}5$) et $B$ ne contient pas $Z_3$, c'est-à-dire $B = \{Z_2\}$ (masse $0{,}42$) ou $B = \{Z_1, Z_2\}$ (masse $0{,}28$).
   $$m_{1,2,3}(\emptyset) = 0{,}5 \times (0{,}42 + 0{,}28) = 0{,}5 \times 0{,}70 = \mathbf{0{,}35}$$

---

## Correction — Exercice 7 — Questions de cours

1. **Paradoxe d'Allais :** Il montre que les individus surpondèrent la certitude (*effet de certitude*), préférant un gain certain à une loterie légèrement risquée plus rémunératrice, tout en inversant leur préférence lorsqu'on divise les probabilités par un facteur commun. Cela viole directement l'**axiome d'indépendance** de von Neumann-Morgenstern.
2. **Paradoxe d'Ellsberg :** Il montre l'**aversion à l'ambiguïté** : les individus préfèrent parier sur des événements de probabilités connues plutôt que sur des événements de probabilités inconnues, d'une manière qui rend impossible l'existence d'une mesure de probabilité additive unique compatible avec leurs choix (violation de l'axiome de la chose sûre de Savage).
3. **Unicité affine positive de $u$ :** Pour tout $\alpha > 0$ et $\beta \in \mathbb{R}$, poser $u' = \alpha u + \beta$ donne $EU'(L) = \alpha\, EU(L) + \beta$, ce qui conserve strictement l'ordre de toutes les loteries. On peut donc fixer arbitrairement deux points de référence (origine et unité).
4. **$C_{Bel}$ vs $EU_q$ :** $C_{Bel}$ évalue chaque élément focal $E$ par son **pire** état ($\min_{s \in E} u(a, s)$), ce qui correspond à un décideur **prudent / averse à l'ambiguïté**. $EU_q$ répartit uniformément la masse de chaque élément focal sur ses états (principe de Laplace), ce qui correspond à un décideur **neutre face à l'ambiguïté**.
