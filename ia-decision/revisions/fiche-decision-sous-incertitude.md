# Fiche de cours — Décision sous incertitude

> **Références du cours :** `iadec26_1-dec-incert_diapos.pdf` (N. Ben Amor) & `iadec25_2-dec-incert_TDs.pdf` (H. Fargier).

---

## 1. Cadre formel et notions de base

Un problème de **décision sous incertitude** (à un pas de temps) est modélisé par :
- **$S = \{s_1, \dots, s_n\}$** : ensemble fini des **états du monde** (ou de la nature), mutuellement exclusifs et exhaustifs. L'agent ne contrôle pas l'état qui va se réaliser.
- **$A = \{a_1, \dots, a_m\}$** : ensemble des **décisions / actes / actions** disponibles.
- **$X$** : ensemble des **conséquences** (résultats monétaires ou qualitatifs). Chaque couple $(a, s) \in A \times S$ produit une conséquence $c(a, s) \in X$.
- **$u : X \to \mathbb{R}$** (ou vers une échelle ordinale $L$) : **fonction d'utilité** traduisant la satisfaction du décideur. On note souvent $u(a, s) = u(c(a, s))$.

On représente un problème par une **matrice de décision** : lignes = actions $a_i$, colonnes = états $s_j$, cases = $u(a_i, s_j)$.

### Dominance
- **Dominance stricte :** $a$ domine strictement $a'$ si $\forall s \in S,\; u(a, s) > u(a', s)$.
- **Dominance faible (Pareto) :** $a$ domine faiblement $a'$ si $\forall s \in S,\; u(a, s) \ge u(a', s)$ avec au moins une inégalité stricte.
- *Propriété :* Une action strictement dominée ne devrait jamais être choisie par un critère rationnel.

---

## 2. Décision sous ignorance totale

Aucune information (ni probabilité, ni plausibilité) n'est disponible sur la réalisation des états $s \in S$.

### 2.1 Les 6 critères à maîtriser

| Critère | Formule | Décision optimale | Nature de $u$ | Attitude |
| :--- | :--- | :--- | :--- | :--- |
| **Wald (Maximin)** | $W(a) = \min_{s \in S} u(a, s)$ | $\arg\max_a W(a)$ | **Ordinale** | Pessimiste / prudent |
| **Maximax** | $M(a) = \max_{s \in S} u(a, s)$ | $\arg\max_a M(a)$ | **Ordinale** | Optimiste / aventurier |
| **Hurwicz ($\alpha \in [0, 1]$)** | $H_\alpha(a) = \alpha \max_s u(a,s) + (1-\alpha)\min_s u(a,s)$ | $\arg\max_a H_\alpha(a)$ | **Cardinale** | Compromis ($\alpha=0 \Rightarrow$ Wald, $\alpha=1 \Rightarrow$ Maximax) |
| **Laplace / Utilité moyenne** | $L(a) = \frac{1}{|S|} \sum_{s \in S} u(a, s)$ | $\arg\max_a L(a)$ | **Cardinale** | Équiprobabilité (*raison insuffisante*) |
| **Savage (Minimax Regret)** | $S(a) = \max_{s \in S} R(a, s)$ avec $R(a, s) = \max_{a' \in A} u(a', s) - u(a, s)$ | $\arg\min_a S(a)$ | **Cardinale** | Minimise le pire manque à gagner |
| **Leximin** | Trier les utilités de $a$ par ordre croissant : $u_{(1)}(a) \le \dots \le u_{(n)}(a)$, puis ordre lexicographique | Maximum lexicographique | **Ordinale** | Raffinement strict de Wald |

### 2.2 Méthodes et pièges d'examen
- **Piège Savage (Minimax Regret) :**
  1. Calculer le maximum **par colonne** $M_j = \max_{a' \in A} u(a', s_j)$.
  2. Construire la matrice des regrets $R(a_i, s_j) = M_j - u(a_i, s_j) \ge 0$.
  3. Calculer le maximum **par ligne** $S(a_i) = \max_j R(a_i, s_j)$.
  4. Choisir le **minimum** des $S(a_i)$.
- **Limites théoriques des critères (questions de cours classiques) :**
  - **Wald :** très peu discriminant (beaucoup d'ex-æquo) $\implies$ corrigé par **Leximin** (qui respecte la dominance de Pareto stricte).
  - **Laplace :** **sensible au découpage des états** (si on subdivise un état en deux sous-états, on double son poids !).
  - **Savage :** **viole l'indépendance vis-à-vis des alternatives non pertinentes (IIA)** : ajouter une action non choisie peut modifier $\max_{a'} u(a', s_j)$ dans une colonne et inverser le classement entre deux anciennes actions.
  - **Hurwicz :** ignore toutes les valeurs intermédiaires entre le min et le max ; dépend de l'échelle cardinale de $u$.

---

## 3. Information incomplète graduelle : Théorie des possibilités

Lorsque l'information est qualitative ou imprécise (ex : « le marché va très probablement rester stable, une baisse est plausible, une forte hausse est peu plausible »), on utilise la **théorie des possibilités**.

### 3.1 Distribution, possibilité et nécessité
- **Distribution de possibilité** $\pi : S \to [0, 1]$, **normalisée** : $\max_{s \in S} \pi(s) = 1$ (au moins un état est totalement plausible).
  - $\pi(s) = 1$ : $s$ est totalement possible / normal.
  - $\pi(s) = 0$ : $s$ est impossible.
- Pour tout événement $E \subseteq S$ :
  - **Mesure de possibilité :** $\Pi(E) = \max_{s \in E} \pi(s)$ (avec $\Pi(\emptyset) = 0$).
  - **Mesure de nécessité (certitude) :** $N(E) = 1 - \Pi(\overline{E}) = \min_{s \notin E} (1 - \pi(s))$ (avec $N(S) = 1$).

### 3.2 Propriétés fondamentales (à savoir démontrer !)
1. $\Pi(A \cup B) = \max(\Pi(A), \Pi(B))$ et $\Pi(A \cap B) \le \min(\Pi(A), \Pi(B))$.
2. $N(A \cap B) = \min(N(A), N(B))$ et $N(A \cup B) \ge \max(N(A), N(B))$.
3. **Dualité :** $N(A) = 1 - \Pi(\overline{A})$ et $\max(\Pi(A), \Pi(\overline{A})) = 1$.
4. **Théorème clé :** $\forall A \subseteq S,\; N(A) > 0 \implies \Pi(A) = 1$ (et contraposée : $\Pi(A) < 1 \implies N(A) = 0$).
   - *Démonstration rapide :* $N(A) > 0 \iff 1 - \Pi(\overline{A}) > 0 \iff \Pi(\overline{A}) < 1$. Or $\max(\Pi(A), \Pi(\overline{A})) = \Pi(S) = 1$ (normalisation). Donc nécessairement $\Pi(A) = 1$.
5. **Cas continu (intervalle flou triangulaire ou trapézoïdal) :**
   - **Noyau** = ensemble des valeurs où $\pi(x) = 1$.
   - **Support** = ensemble des valeurs où $\pi(x) > 0$.
   - Sur un intervalle $E$, $\Pi(E) = \sup_{x \in E} \pi(x)$ et $N(E) = 1 - \sup_{x \notin E} \pi(x)$. Si la pente est linéaire sur $[a, b]$, on lit la valeur par simple interpolation linéaire !

### 3.3 Utilités possibilistes qualitatives
On suppose les utilités $u(a, s)$ exprimées sur la même échelle $[0, 1]$ que $\pi$ (par ex. $u(x) = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$).

- **Utilité possibiliste optimiste :**
  $$U_{\text{opt}}(a) = \max_{s \in S} \min\big(\pi(s),\; u(a, s)\big)$$
  *Intuition :* $U_{\text{opt}}(a)$ est élevé s'il **existe au moins un état** à la fois plausible et offrant une bonne utilité. (Correspond à l'**intégrale de Sugeno** par rapport à $\Pi$.)

- **Utilité possibiliste pessimiste :**
  $$U_{\text{pess}}(a) = \min_{s \in S} \max\big(1 - \pi(s),\; u(a, s)\big)$$
  *Intuition :* $U_{\text{pess}}(a)$ est élevé si **tous les états plausibles** offrent une bonne utilité (pour un état très plausible où $\pi(s) \approx 1$, $1-\pi(s) \approx 0$ donc $u(a,s)$ doit être grand ; un état quasi impossible où $\pi(s) \approx 0$ donne $1-\pi(s) \approx 1$ et ne pénalise pas le $\min$). (Correspond à l'**intégrale de Sugeno** par rapport à $N$.)

- **Cas limites de vérification :**
  - Ignorance totale ($\forall s, \pi(s) = 1$) $\implies$ $U_{\text{opt}} = \text{Maximax}$ et $U_{\text{pess}} = \text{Wald}$.
  - Certitude ($\pi(s_0) = 1$, $0$ ailleurs) $\implies$ $U_{\text{opt}}(a) = U_{\text{pess}}(a) = u(a, s_0)$.
  - On a toujours $U_{\text{pess}}(a) \le U_{\text{opt}}(a)$.

---

## 4. Décision dans le risque : Utilité espérée (VNM / Savage)

On connaît une **distribution de probabilité** $P$ sur $S$ ($\forall s, P(s) \ge 0$ et $\sum_{s \in S} P(s) = 1$). Chaque action $a$ induit une **loterie** $L_a = \langle (x_1, p_1), \dots, (x_k, p_k) \rangle$.

### 4.1 Critère de l'utilité espérée (EU)
$$EU(a) = \sum_{s \in S} P(s) \cdot u(c(a, s)) \qquad a^* \in \arg\max_{a \in A} EU(a)$$

**Théorème de von Neumann-Morgenstern (VNM) :** Si la relation de préférence $\succeq$ sur les loteries satisfait :
1. **Préordre total** (complétude + transitivité),
2. **Continuité** (axiome archimédien),
3. **Indépendance :** $L_1 \succeq L_2 \iff \forall p \in ]0,1],\; \forall L_3,\quad p L_1 + (1-p) L_3 \succeq p L_2 + (1-p) L_3$,

alors il existe une fonction d'utilité $u : X \to \mathbb{R}$ telle que $L_1 \succeq L_2 \iff EU(L_1) \ge EU(L_2)$, et $u$ est **unique à une transformation affine positive près** ($u' = \alpha u + \beta$ avec $\alpha > 0$).
*(Conséquence pratique : on peut toujours fixer librement deux points de $u$, par ex. $u(x_{\min}) = 0$ et $u(x_{\max}) = 1$.)*

### 4.2 Attitude face au risque
Pour une loterie monétaire $X$ d'espérance mathématique $\mathbb{E}[X]$ :
- **Équivalent certain ($EC$) :** somme certaine telle que $u(EC) = EU(X) \implies EC = u^{-1}(EU(X))$.
- **Prime de risque ($\rho$) :** $\rho = \mathbb{E}[X] - EC$ (montant maximal qu'on accepte de perdre pour éviter l'aléa).

| Attitude face au risque | Inégalité de Jensen | Forme de $u$ | $EC$ vs $\mathbb{E}[X]$ | Prime $\rho$ | Exemple de $u$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Averse (pessimiste)** | $EU(X) < u(\mathbb{E}[X])$ | **Strictement concave** ($u'' < 0$) | $EC < \mathbb{E}[X]$ | $\rho > 0$ | $\sqrt{x}$, $\ln(1+x)$ |
| **Neutre** | $EU(X) = u(\mathbb{E}[X])$ | **Linéaire** ($u'' = 0$) | $EC = \mathbb{E}[X]$ | $\rho = 0$ | $u(x) = a x + b$ ($a>0$) |
| **Favorable (optimiste)** | $EU(X) > u(\mathbb{E}[X])$ | **Strictement convexe** ($u'' > 0$) | $EC > \mathbb{E}[X]$ | $\rho < 0$ | $x^2$, $e^x$ |

### 4.3 Élicitation des probabilités subjectives et des utilités
- **Élicitation de $u(x)$ :** on fixe $u(x_{\min}) = 0$ et $u(x_{\max}) = 1$. On demande la probabilité $p \in [0, 1]$ telle que le décideur soit **indifférent** entre recevoir $x$ à coup sûr et la loterie $\langle (x_{\max}, p),\; (x_{\min}, 1-p) \rangle$. Alors $u(x) = p \cdot 1 + (1-p) \cdot 0 = p$.
- **Élicitation d'une probabilité subjective $P(E)$ (méthode des paris / Savage) :** on cherche la probabilité $p$ pour laquelle le décideur est indifférent entre parier sur $E$ (gagner $G$ si $E$, $0$ sinon) et une loterie calibrée de probabilité $p$ (ex : tirer une boule rouge dans une urne avec proportion $p$). Alors $P(E) = p$.
- **Seuil de décision (assurance / loto) :** on pose $EU(\text{agir}) = EU(\text{ne pas agir})$ pour trouver le seuil critique sur $p$, sur le prix $y$, ou sur le rapport d'utilités $u(\cdot)/u(\cdot)$.

---

## 5. Modèles non espérés / non additifs

### 5.1 Les deux grands paradoxes (limites de EU)
1. **Paradoxe d'Allais (1953) — Violation de l'axiome d'indépendance (effet de certitude) :**
   - Choix 1 : $A_1 = \langle (100\text{M}, 1) \rangle$ vs $A_2 = \langle (500\text{M}, 0{,}10);\; (100\text{M}, 0{,}89);\; (0, 0{,}01) \rangle$. La majorité préfère **$A_1 \succ A_2$**.
   - Choix 2 : $B_1 = \langle (100\text{M}, 0{,}11);\; (0, 0{,}89) \rangle$ vs $B_2 = \langle (500\text{M}, 0{,}10);\; (0, 0{,}90) \rangle$. La majorité préfère **$B_2 \succ B_1$**.
   - *Contradiction avec EU :* en soustrayant la partie commune $0{,}89\, u(100\text{M})$ dans Choix 1, $A_1 \succ A_2 \iff 0{,}11\, u(100\text{M}) > 0{,}10\, u(500\text{M}) + 0{,}01\, u(0)$, ce qui donne exactement $EU(B_1) > EU(B_2)$ !
2. **Paradoxe d'Ellsberg (1961) — Aversion à l'ambiguïté (violation de l'additivité / chose sûre) :**
   - Urne à 90 boules : **30 Rouges ($R$)** et **60 (Noires $N$ ou Jaunes $J$ en proportion inconnue)**.
   - Pari $f_1$ (gagner 100 si $R$) vs $f_2$ (gagner 100 si $N$) $\implies$ la majorité préfère **$f_1 \succ f_2$** (car $P(R) = 1/3$ connu).
   - Pari $f_3$ (gagner 100 si $R$ ou $J$) vs $f_4$ (gagner 100 si $N$ ou $J$) $\implies$ la majorité préfère **$f_4 \succ f_3$** (car $P(N \cup J) = 2/3$ connu).
   - *Contradiction avec une probabilité additive :* $f_1 \succ f_2 \implies P(R) > P(N)$, donc en ajoutant $P(J)$ des deux côtés on devrait avoir $P(R \cup J) > P(N \cup J)$, soit $f_3 \succ f_4$ !

### 5.2 Capacités et Intégrale de Choquet
Une **capacité** (mesure floue / non additive) $\mu : 2^S \to [0, 1]$ vérifie :
1. $\mu(\emptyset) = 0$ et $\mu(S) = 1$,
2. **Monotonie :** $E \subseteq F \implies \mu(E) \le \mu(F)$.

**Algorithme de calcul de l'intégrale de Choquet $C_\mu(a)$ :**
1. **Trier les états** $s_{(1)}, s_{(2)}, \dots, s_{(n)}$ par **ordre croissant d'utilité** (propre à l'action $a$ !) :
   $$u(a, s_{(1)}) \le u(a, s_{(2)}) \le \dots \le u(a, s_{(n)})$$
2. Construire les ensembles de niveau (de « au moins l'utilité $i$ ») :
   $$A_{(i)} = \{s_{(i)}, s_{(i+1)}, \dots, s_{(n)}\}, \qquad A_{(1)} = S,\quad A_{(n+1)} = \emptyset$$
3. Appliquer l'une des deux formules équivalentes (avec $u(a, s_{(0)}) = 0$) :
   $$C_\mu(a) = \sum_{i=1}^{n} \Big(u(a, s_{(i)}) - u(a, s_{(i-1)})\Big)\,\mu(A_{(i)}) = \sum_{i=1}^{n} u(a, s_{(i)})\,\Big(\mu(A_{(i)}) - \mu(A_{(i+1)})\Big)$$

> **Cas particuliers clés :**
> - Si $\mu = P$ (probabilité additive) : $\mu(A_{(i)}) - \mu(A_{(i+1)}) = P(s_{(i)})$, donc **$C_P(a) = EU(a)$** !
> - **RDU (Rank-Dependent Utility / Quiggin) :** $\mu(E) = \varphi(P(E))$ avec $\varphi : [0,1] \to [0,1]$ croissante ($\varphi(0)=0, \varphi(1)=1$). Si $\varphi$ est **convexe** ($\varphi(p) \le p$), le décideur sous-pondère les grands gains $\implies$ **pessimiste** (explique Allais !). Si $\varphi$ est **concave**, il est **optimiste**.

### 5.3 Probabilités imprécises ($\mathcal{P}$)
L'incertitude est décrite par un ensemble convexe de distributions $\mathcal{P}$ (ex : $P(s_i) \in [\underline{p}_i, \overline{p}_i]$).
- **Probabilité inférieure :** $\underline{P}(E) = \inf_{P \in \mathcal{P}} P(E)$.
- **Probabilité supérieure :** $\overline{P}(E) = \sup_{P \in \mathcal{P}} P(E) = 1 - \underline{P}(\overline{E})$.
- **Formule pratique à partir d'intervalles $[\underline{p}_i, \overline{p}_i]$ :**
  $$\underline{P}(E) = \max\!\left(\sum_{s_i \in E} \underline{p}_i,\; 1 - \sum_{s_j \notin E} \overline{p}_j\right), \qquad \overline{P}(E) = \min\!\left(\sum_{s_i \in E} \overline{p}_i,\; 1 - \sum_{s_j \notin E} \underline{p}_j\right)$$
- **Critères de décision :**
  - **$\Gamma$-maximin (utilité espérée pessimiste) :** $U_{\Gamma\text{-min}}(a) = \min_{P \in \mathcal{P}} \mathbb{E}_P[u(a, \cdot)]$. Lorsque $\underline{P}$ est 2-monotone (toujours vrai sur 2 ou 3 états pour un jeu d'intervalles cohérent), **$U_{\Gamma\text{-min}}(a) = C_{\underline{P}}(a)$** !
  - **$\Gamma$-maximax (utilité espérée optimiste) :** $U_{\Gamma\text{-max}}(a) = \max_{P \in \mathcal{P}} \mathbb{E}_P[u(a, \cdot)] = C_{\overline{P}}(a)$.

### 5.4 Fonctions de croyance (Théorie de Dempster-Shafer)
Une **fonction de masse** $m : 2^S \to [0, 1]$ vérifie $m(\emptyset) = 0$ (sauf cas non normalisé après fusion) et $\sum_{E \subseteq S} m(E) = 1$. Les ensembles $E$ tels que $m(E) > 0$ sont les **éléments focaux**.

- **Degré de croyance / certitude ($Bel$) :** $Bel(A) = \sum_{\emptyset \neq E \subseteq A} m(E)$ (masse soutenant *nécessairement* $A$).
- **Degré de plausibilité ($Pl$) :** $Pl(A) = \sum_{E \cap A \neq \emptyset} m(E) = 1 - Bel(\overline{A})$ (masse *compatible* avec $A$).
- **Encadrement probabiliste :** $\mathcal{F}(m) = \{P \mid \forall A \subseteq S,\; Bel(A) \le P(A) \le Pl(A)\}$. Ici $Bel = \underline{P}$ et $Pl = \overline{P}$.

#### Fusion de deux fonctions de masse $m_1$ et $m_2$ (sources indépendantes)
- **Combinaison conjonctive (non normalisée, utilisée en TD/annale) :**
  $$\forall A \subseteq S,\qquad m_{1,2}(A) = \sum_{B \cap C = A} m_1(B) \cdot m_2(C)$$
  Le poids $K = m_{1,2}(\emptyset) = \sum_{B \cap C = \emptyset} m_1(B) \cdot m_2(C)$ mesure le **degré de contradiction (conflit)** entre les deux sources.
- *(Note : la règle de **Dempster normalisée** divise ensuite chaque $m_{1,2}(A)$ pour $A \neq \emptyset$ par $(1 - K)$ et pose $m_{1\oplus 2}(\emptyset) = 0$.)*

#### Critères de décision sous fonction de masse $m$
1. **Utilité pessimiste (Choquet par rapport à $Bel$) :**
   $$C_{Bel}(a) = \sum_{E \subseteq S} m(E) \min_{s \in E} u(a, s)$$
2. **Utilité optimiste (Choquet par rapport à $Pl$) :**
   $$C_{Pl}(a) = \sum_{E \subseteq S} m(E) \max_{s \in E} u(a, s)$$
3. **Transformation pignistique ($q$ ou $BetP$, principe de Laplace sur chaque élément focal) :**
   $$\forall s \in S,\qquad q(s) = \sum_{E \subseteq S,\; s \in E} \frac{m(E)}{|E|}, \qquad EU_q(a) = \sum_{s \in S} q(s)\, u(a, s)$$
   *Propriétés fondamentales (à savoir montrer !) :*
   - $q \in \mathcal{F}(m)$ (car $\forall A, Bel(A) \le q(A) \le Pl(A)$),
   - Pour toute action $a$, **$C_{Bel}(a) \le EU_q(a) \le C_{Pl}(a)$**.
   - *Type de décideur :* $C_{Bel}$ est utilisé par un décideur **prudent / averse à l'ambiguïté** ; $EU_q$ est utilisé par un décideur **neutre face à l'ambiguïté** (qui répartit équitablement chaque masse indéterminée).

---

## 6. Méthodes d'examen : construire les matrices et tableaux sans erreur

### 6.1 Matrice de décision $(A \times S)$
1. **Identifier qui contrôle quoi :**
   - **Lignes = actions $a_i$** (ce que le décideur choisit librement).
   - **Colonnes = états de la nature $s_j$** (ce qui ne dépend pas du décideur : météo, accident, marché...).
2. **Remplir les conséquences $c(a_i, s_j)$ :** bien vérifier si un coût fixe (ex. prix d'assurance ou ticket de loto) est payé **dans toutes les colonnes** de la ligne concernée !
3. **Passer aux utilités $u(a_i, s_j)$ :** si une fonction d'utilité $u$ est donnée (ex. $\sqrt{x}$, $\ln(x)$ ou normalisation dans $[0, 1]$), appliquer $u$ à **chaque case** *avant* de calculer les critères (sauf Wald / Maximax / Leximin qui sont ordinaux).
4. **Vérifier la dominance :** éliminer mentalement toute ligne strictement inférieure à une autre dans chaque colonne.

### 6.2 Matrice des regrets (Savage)
1. Pour chaque **colonne $s_j$**, entourer la plus grande valeur $M_j = \max_{a'} u(a', s_j)$.
2. Remplacer chaque case de la colonne $s_j$ par $R(a_i, s_j) = M_j - u(a_i, s_j)$.
   - *Vérification rapide :* chaque case est $\ge 0$ et il y a au moins un **$0$** dans chaque colonne.
3. Calculer le **maximum de chaque ligne**, puis choisir l'action qui donne le **minimum** de ces maxima.

### 6.3 Tableau de fusion de deux fonctions de masse $m_1$ et $m_2$
1. Mettre les éléments focaux de $m_1$ (avec leurs poids) en **lignes**, et ceux de $m_2$ (avec leurs poids) en **colonnes**.
2. Dans chaque case $(B, C)$ : écrire l'**intersection $B \cap C$** et le **produit $m_1(B) \times m_2(C)$**.
3. **Regrouper** les cases donnant le même ensemble $A$ en **additionnant** leurs produits (les cases où $B \cap C = \emptyset$ s'additionnent dans $K = m_{1,2}(\emptyset)$).
4. **Vérification obligatoire :** la somme de toutes les masses obtenues (en incluant $m_{1,2}(\emptyset)$) doit valoir exactement **$1$**.
