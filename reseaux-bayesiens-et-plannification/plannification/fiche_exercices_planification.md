# Fiche d'Exercices Corrigés — Planification (M2 IAFA)

> **Conseil d'utilisation :** Fais chaque exercice sur une feuille (surtout les graphes !) **avant** d'ouvrir la correction cachée dans les blocs déroulants. Tous les exercices collent exactement au programme de l'examen d'1 h (Introduction, GRAPHPLAN, LCGP, GP-CSP/CSP, SAT).

---

## Exercice 1 — Questions flash de cours *(Échauffement — 10 min)*

Réponds en 1 ou 2 phrases précises (comme dans les encadrés de l'examen) :

1. Quelles sont les 6 hypothèses du **cadre classique** de la planification ?
2. Quelle est la différence entre un planificateur **sain** et un planificateur **complet** ?
3. Dans GRAPHPLAN, quelle est la différence entre un **mutex structurel** et un **mutex contextuel** ? Quel est l'intérêt des mutex structurels ?
4. À quelles conditions deux fluents $p$ et $q$ sont-ils mutex au niveau $i$ ?
5. À quelles conditions GRAPHPLAN s'arrête-t-il en concluant qu'il n'y a **pas de solution** ?
6. Quelle est l'heuristique d'extraction la plus efficace pour GRAPHPLAN (autre que `Noop-first`) ?
7. Écris les 4 formules reliant : autorisation ($A_1 < A_2$), indépendance ($A_1 \# A_2$), mutex structurel dans GRAPHPLAN, et mutex structurel dans LCGP.
8. Dans GP-CSP : que représentent les variables ? Que représentent les valeurs ? Quelles variables exclut-on et pourquoi ? À quelles variables ajoute-t-on $\perp$ et pourquoi ?

<details>
<summary><strong>Voir la correction de l'Exercice 1</strong></summary>

1. **Monde :** fini, statique, observabilité totale. **Actions :** discrètes, instantanées, déterministes.
2. **Sain :** tout plan qu'il produit est un plan-solution valide. **Complet :** s'il existe au moins un plan-solution au problème, il en trouve un.
3. Un **mutex structurel** (entre actions) provient d'une interaction négative (effets antagonistes ou interactions croisées) : il est **permanent** (demeure quel que soit le niveau), donc **n'a pas besoin d'être recalculé** d'un niveau au suivant. Un **mutex contextuel** provient de préconditions mutex au niveau précédent (pour les actions) ou de producteurs tous mutex (pour les fluents) : il peut **disparaître** aux niveaux suivants.
4. Ssi **il n'existe aucun couple d'actions non mutex au niveau $i$ qui les produise** (tous les couples d'actions $(a_1, a_2)$ du niveau $i$ tels que $p \in \text{Add}(a_1)$ et $q \in \text{Add}(a_2)$ sont mutex).
5. Lorsque deux niveaux successifs du graphe sont **identiques** : mêmes **actions**, mêmes **fluents**, mêmes **mutex d'actions**, mêmes **mutex de fluents** et mêmes **NoGood** (et qu'aucune extraction n'a réussi).
6. **`Noops-first, Level-based, NumberMutex`**.
7. - $A_1 < A_2 \iff \text{Prec}(A_2) \cap \text{Del}(A_1) = \emptyset \text{ et } \text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$
   - $A_1 \# A_2 \iff (A_1 < A_2) \text{ et } (A_2 < A_1)$
   - $\text{mutex}_{\text{GP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ ou } \neg(A_2 < A_1)$
   - $\text{mutex}_{\text{LCGP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ et } \neg(A_2 < A_1)$
8. - **Variables :** les **fluents** du graphe de planification.
   - **Valeurs :** les **actions** (y compris les Noops) qui produisent ces fluents.
   - **Variables exclues :** les fluents de l'**état initial**, car ils sont déjà vrais et n'ont pas besoin qu'on leur affecte une action pour les établir.
   - **Ajout de $\perp$ :** dans le domaine de **toutes les variables sauf celles du but**. Affecter $\perp$ signifie que le fluent ne fait pas partie du plan-solution ; cela permet de passer d'un **CSP dynamique** à un **CSP classique**.

</details>

---

## Exercice 2 — GRAPHPLAN & LCGP pas-à-pas *(Inédit, idéal pour débuter — 20 min)*

Soit le problème de planification suivant :
- **État initial :** $I = \{a\}$
- **But :** $B = \{c, d\}$
- **Actions :**
  - $A : a \rightarrow +b, -a$
  - $B : a \rightarrow +c$
  - $C : b \rightarrow +d$

1. Construis le graphe de planification de **GRAPHPLAN** niveau par niveau (en indiquant à chaque niveau : actions, mutex d'actions, fluents, mutex de fluents) jusqu'à obtenir un plan-solution.
2. Pourquoi GRAPHPLAN ne peut-il **pas** lancer d'extraction de plan au niveau 2, alors que `c` et `d` y sont tous les deux présents ?
3. Donne un exemple de **mutex structurel** et un exemple de **mutex contextuel de fluents** qui disparaît entre le niveau 1 et le niveau 2.
4. Extrais le plan-solution avec l'heuristique `Noop-first`, puis donne le(s) plan(s) séquentiel(s) associé(s).
5. **Question LCGP :** quel couple d'actions vérifie la relation d'autorisation ($<$) sans être indépendant ? Combien de niveaux aurait-il fallu à **LCGP** ? Donne le plan-solution LCGP.

<details>
<summary><strong>Voir la correction de l'Exercice 2</strong></summary>

### 1. Construction du graphe GRAPHPLAN

- **Niveau 0 :**
  - Fluents : `{a}` (aucun mutex).

- **Niveau 1 :**
  - **Actions applicables :** `A` (prec `a`), `N_a` (prec `a`), `B` (prec `a`). *(Note : `C` n'est pas applicable car `b` n'est pas au niveau 0.)*
  - **Mutex d'actions (tous structurels) :**
    - `Del(A) = {a}` détruit la précondition `a` de `B` et la précondition/ajout `a` de `N_a`.
    - Donc **2 mutex d'actions :** `{A, N_a}` et `{A, B}`.
    - `{N_a, B}` ne sont **pas** mutex (`Del(N_a) = Del(B) = ∅`).
  - **Fluents :** `b` (par `A`), `a` (par `N_a`), `c` (par `B`).
  - **Mutex de fluents :**
    - `{b, a}` : seuls producteurs `A` et `N_a` (mutex) $\Rightarrow$ **mutex**.
    - `{b, c}` : seuls producteurs `A` et `B` (mutex) $\Rightarrow$ **mutex**.
    - `{a, c}` : produits par `N_a` et `B` (non mutex) $\Rightarrow$ pas mutex.
  - *Test but `{c, d}` :* `d` est absent $\Rightarrow$ on passe au niveau 2.

- **Niveau 2 :**
  - **Actions applicables :** `N_b` (prec `b`), `C` (prec `b`), `A` (prec `a`), `N_a` (prec `a`), `B` (prec `a`), `N_c` (prec `c`).
  - **Mutex d'actions :**
    - *Structurels :* `{A, N_a}`, `{A, B}`.
    - *Contextuels (à cause des fluents mutex `{b, a}` et `{b, c}` du niveau 1) :*
      - `N_b` (prec `b`) avec `A, N_a, B` (prec `a`) et `N_c` (prec `c`) : `{N_b, A}`, `{N_b, N_a}`, `{N_b, B}`, `{N_b, N_c}`.
      - `C` (prec `b`) avec `A, N_a, B` (prec `a`) et `N_c` (prec `c`) : `{C, A}`, `{C, N_a}`, `{C, B}`, `{C, N_c}`.
    - *Attention !* `{A, N_c}` ne sont **PAS** mutex (`{a, c}` non mutex au niv 1, et aucune interaction négative entre `A` et `N_c`). De même `{N_b, C}`, `{N_a, N_c}`, `{B, N_c}` ne sont pas mutex.
  - **Fluents :** `d` (par `C`), `b` (par `N_b, A`), `a` (par `N_a`), `c` (par `B, N_c`).
  - **Mutex de fluents :**
    - `{b, c}` : produits par `A` et `N_c` (non mutex !) $\Rightarrow$ **le mutex `{b, c}` disparaît !**
    - `{b, a}` : `N_a` est mutex avec `N_b` et `A` $\Rightarrow$ **reste mutex**.
    - `{d, a}` : `C` est mutex avec `N_a` $\Rightarrow$ **mutex**.
    - `{d, c}` : `C` est mutex avec `B` **et** avec `N_c` $\Rightarrow$ **mutex !**
    - `{b, d}` (produits par `N_b` et `C`) et `{a, c}` (produits par `N_a` et `N_c`) : non mutex.

- **Niveau 3 :**
  - Comme `{b, c}` n'est plus mutex au niveau 2, **`C` (prec `b`) et `N_c` (prec `c`) ne sont plus mutex au niveau 3 !**
  - Les fluents du but `{c, d}` sont présents au niveau 3 et **non mutex** (produits par `N_c` et `C`) $\Rightarrow$ on démarre l'extraction !

### 2. Pourquoi pas d'extraction au niveau 2 ?
Bien que `c` et `d` soient tous deux présents au niveau 2, ils sont **mutex** à ce niveau (car l'unique producteur `C` de `d` est mutex avec les deux producteurs `B` et `N_c` de `c`). GRAPHPLAN ne tente jamais d'extraction tant qu'une paire de fluents du but est mutex.

### 3. Exemples de mutex
- **Mutex structurel :** `{A, B}` (ou `{A, N_a}`) — présent à tous les niveaux car `A` retire la précondition `a` de `B`.
- **Mutex contextuel de fluents qui disparaît :** `{b, c}` — présent au niveau 1, disparaît au niveau 2 car `A` et `N_c` ne sont pas mutex.

### 4. Extraction (`Noop-first`) & plan séquentiel
- **Niveau 3 (buts `{c, d}`) :** `c` $\leftarrow$ `N_c` (noop-first), `d` $\leftarrow$ `C`. Couple `{C, N_c}` non mutex. Nouveaux sous-buts (niv 2) : `{b, c}`.
- **Niveau 2 (buts `{b, c}`) :** `c` $\leftarrow$ `N_c` (noop-first). Pour `b`, on teste `N_b`, mais `{N_b, N_c}` sont mutex ! On prend donc `A` (`{A, N_c}` non mutex). Nouveaux sous-buts (niv 1) : `{a, c}`.
- **Niveau 1 (buts `{a, c}`) :** `a` $\leftarrow$ `N_a` (noop-first), `c` $\leftarrow$ `B`. Couple `{N_a, B}` non mutex. Nouveaux sous-buts (niv 0) : `{a} \subseteq I`. Terminé !

- **Plan-solution GRAPHPLAN :** $\langle \{N_a, B\},\ \{A, N_c\},\ \{C, N_c\} \rangle$
- **Plan séquentiel associé :** $\langle B, A, C \rangle$

### 5. Version LCGP
- Test de $B < A$ :
  - $\text{Prec}(A) \cap \text{Del}(B) = \{a\} \cap \emptyset = \emptyset$ (OK)
  - $\text{Add}(B) \cap \text{Del}(A) = \{c\} \cap \{a\} = \emptyset$ (OK)
  - Donc **$B < A$** ! *(En revanche $A \not< B$ car $a \in \text{Prec}(B) \cap \text{Del}(A)$.)*
- De même $N_a < A$ (car $\text{Del}(N_a) = \emptyset$, mais $a \in \text{Add}(N_a) \cap \text{Del}(A)$ donc **attention : NON !** Vérifions : $\text{Add}(N_a) \cap \text{Del}(A) = \{a\} \cap \{a\} = \{a\} \neq \emptyset$ ! Donc $N_a \not< A$ et $A \not< N_a$ : `{N_a, A}` reste mutex même en LCGP ! Excellent réflexe de toujours vérifier les deux égalités !).
- Comme $B < A$, `{A, B}` n'est **plus mutex dès le niveau 1** $\Rightarrow$ `{b, c}` n'est plus mutex au niveau 1 $\Rightarrow$ au niveau 2, `C` et `N_c` ne sont plus mutex $\Rightarrow$ **2 niveaux suffisent à LCGP !**
- **Plan LCGP :** $\langle \{B, A\},\ \{C, N_c\} \rangle$ avec $B < A$, ce qui donne le plan séquentiel $\langle B, A, C \rangle$.

</details>

---

## Exercice 3 — GRAPHPLAN & LCGP sur annale *(Annale 2021-22 / TD1 Ex 3 — 25 min)*

Soit le problème suivant :
- **État initial :** $I = \{a, b\}$
- **But :** $B = \{a, f\}$
- **Actions :**
  - $A : a, b \rightarrow -b, +c$
  - $B : b \rightarrow +d, +e$
  - $C : c, d, e \rightarrow +a, +f$

1. Développe soigneusement le graphe de planification de **GRAPHPLAN** jusqu'à obtenir une solution (distingue les niveaux, les mutex d'actions et les mutex de fluents).
2. Pourquoi l'action `C` n'apparaît-elle **pas** au niveau 2 ?
3. Donne un exemple de fluents mutex au niveau 2 et explique pourquoi ils sont encore mutex.
4. Extrais le plan-solution avec `Noop-first` et donne le(s) plan(s) séquentiel(s) associé(s).
5. Combien de niveaux aurait-il fallu à **LCGP** ? Justifie précisément avec la relation d'autorisation ($<$) et donne le plan extrait par LCGP.

<details>
<summary><strong>Voir la correction de l'Exercice 3</strong></summary>

### 1. Graphe de planification GRAPHPLAN

- **Niveau 0 :** `{a, b}`

- **Niveau 1 :**
  - **Actions :** `N_a`, `N_b`, `A` (`a,b -> +c,-b`), `B` (`b -> +d,+e`).
  - **Mutex d'actions (structurels) :**
    - `Del(A) = {b}` interagit avec `Prec(N_b) = {b}` et `Prec(B) = {b}`.
    - Mutex : `{A, N_b}` et `{A, B}`.
    - (`N_a` n'est mutex avec personne ; `{N_b, B}` pas mutex.)
  - **Fluents :** `a` (`N_a`), `b` (`N_b`), `c` (`A`), `d` (`B`), `e` (`B`).
  - **Mutex de fluents :**
    - `{b, c}` (producteurs `N_b` et `A` mutex),
    - `{c, d}` (producteurs `A` et `B` mutex),
    - `{c, e}` (producteurs `A` et `B` mutex).
    - *(Note : `d` et `e` ne sont PAS mutex car produits ensemble par `B` !)*

- **Niveau 2 :**
  - **Actions :** `N_a`, `N_b`, `A`, `B`, `N_c`, `N_d`, `N_e`. *(Pas `C` !)*
  - **Mutex d'actions :**
    - *Structurels :* `{A, N_b}`, `{A, B}`.
    - *Contextuels (dus à `{b,c}`, `{c,d}`, `{c,e}` mutex niv 1) :*
      - `N_c` (prec `c`) est mutex avec : `N_b` (prec `b`), `A` (prec `a,b`), `B` (prec `b`), `N_d` (prec `d`), `N_e` (prec `e`).
    - *Point clé :* `A` (prec `a,b`) et `N_d` (prec `d`) ne sont **PAS** mutex (`{a,d}` et `{b,d}` non mutex niv 1, et `Del(A)={b}` ne touche pas `d`). Idem pour `A` et `N_e` !
  - **Fluents :** `a` (`N_a`), `b` (`N_b`), `c` (`A, N_c`), `d` (`B, N_d`), `e` (`B, N_e`).
  - **Mutex de fluents :**
    - `{c, d}` disparaît (`A` et `N_d` non mutex).
    - `{c, e}` disparaît (`A` et `N_e` non mutex).
    - **`{b, c}` reste mutex !** (seul producteur de `b` = `N_b`, qui est mutex avec `A` et `N_c`).

- **Niveau 3 :**
  - Comme `{c, d}`, `{c, e}`, `{d, e}` ne sont plus mutex au niveau 2, **`C` apparaît enfin au niveau 3 !**
  - Fluents : `a, b, c, d, e, f` (`f` produit par `C`).
  - But `{a, f}` : présents et non mutex (`N_a` et `C` ne sont pas mutex ; et `C` produit même `a` et `f` ensemble).

### 2. Pourquoi `C` n'apparaît-elle pas au niveau 2 ?
Parce que $\text{Prec}(C) = \{c, d, e\}$, et au niveau 1 les paires de fluents `{c, d}` et `{c, e}` sont **mutex** : les préconditions de `C` ne peuvent donc pas être satisfaites simultanément au niveau 1.

### 3. Fluents mutex au niveau 2
**`b` et `c`** sont mutex au niveau 2 : l'unique producteur de `b` au niveau 2 est `N_b`, et les producteurs de `c` sont `A` et `N_c`. Or `N_b` est mutex avec `A` (mutex structurel) et avec `N_c` (mutex contextuel car leurs préconditions `b` et `c` étaient mutex au niveau 1).

### 4. Extraction (`Noop-first`) & plans séquentiels
- **Niveau 3 (`{a, f}`) :** `a` $\leftarrow$ `N_a` (noop-first), `f` $\leftarrow$ `C`. Sous-buts niv 2 : `{a, c, d, e}`.
- **Niveau 2 (`{a, c, d, e}`) :** `a` $\leftarrow$ `N_a`, `d` $\leftarrow$ `N_d`, `e` $\leftarrow$ `N_e` (noops d'abord !). Pour `c`, `N_c` est mutex avec `N_d` et `N_e`, donc on choisit `A`. (`{N_a, A, N_d, N_e}` tous non mutex). Sous-buts niv 1 : `{a, b, d, e}`.
- **Niveau 1 (`{a, b, d, e}`) :** `a` $\leftarrow$ `N_a`, `b` $\leftarrow$ `N_b`, `d` $\leftarrow$ `B`, `e` $\leftarrow$ `B`. (`{N_a, N_b, B}` non mutex). Sous-buts niv 0 : `{a, b} = I`.

- **Plan-solution GRAPHPLAN :** $\langle \{N_a, N_b, B\},\ \{N_a, A, N_d, N_e\},\ \{N_a, C\} \rangle$
- **Plan séquentiel associé :** $\langle B, A, C \rangle$

### 5. Version LCGP
- Test de $B < A$ :
  - $\text{Prec}(A) \cap \text{Del}(B) = \{a, b\} \cap \emptyset = \emptyset$
  - $\text{Add}(B) \cap \text{Del}(A) = \{d, e\} \cap \{b\} = \emptyset$
  - Donc **$B < A$** !
- En LCGP, `{A, B}` n'est donc **pas mutex au niveau 1** $\Rightarrow$ `{c, d}` et `{c, e}` ne sont pas mutex au niveau 1 $\Rightarrow$ `C` apparaît dès le niveau 2 $\Rightarrow$ **2 niveaux suffisent** !
- **Plan LCGP :** $\langle \{N_a, B, A\},\ \{N_a, C\} \rangle$ (avec $B < A$), soit le plan séquentiel $\langle B, A, C \rangle$.

</details>

---

## Exercice 4 — Codage CSP : Encoder un graphe en CSP *(Style TD1 Ex 4 — 15 min)*

On reprend les **niveaux 0, 1 et 2** du graphe de l'Exercice 2 (`Init={a}`, `A: a -> +b,-a`, `B: a -> +c`, `C: b -> +d`), en supposant pour cet exercice que le but est à atteindre au niveau 2 et vaut `{d}` *(pour manipuler un petit graphe complet)* :

- **Niveau 0 :** `a0` (état initial)
- **Niveau 1 :** Actions `A1`, `Na1`, `B1` (mutex : `{A1, Na1}`, `{A1, B1}`) ; Fluents `b1` (par `A1`), `a1` (par `Na1`), `c1` (par `B1`) ; Mutex fluents : `{b1, a1}`, `{b1, c1}`.
- **Niveau 2 :** Actions `C2` (prec `b1`, add `d2`), `Nb2` (prec `b1`, add `b2`), `A2` (prec `a1`, add `b2`), `Na2` (prec `a1`, add `a2`), `B2` (prec `a1`, add `c2`), `Nc2` (prec `c1`, add `c2`).
  - Fluents : `d2` (but !), `b2`, `a2`, `c2`.

Encode ce graphe en un **CSP pour GP-CSP** en donnant :
1. L'ensemble des **variables** (en suivant la règle du cours sur l'état initial).
2. Le **domaine** de chaque variable.
3. Les **contraintes « Fluents Mutex »** du niveau 1.
4. Les **contraintes « Actions Mutex »** du niveau 1.
5. Les **contraintes d'« Activités »** du niveau 2 (pour les variables `d2`, `b2`, `c2`).

<details>
<summary><strong>Voir la correction de l'Exercice 4</strong></summary>

1. **Variables :** tous les fluents sauf l'état initial `a0` :
   $$V = \{b_1, a_1, c_1, d_2, b_2, a_2, c_2\}$$

2. **Domaines :** on ajoute $\perp$ partout **sauf** pour le but `d2` :
   - $D(b_1) = \{A_1, \perp\}$
   - $D(a_1) = \{N_{a1}, \perp\}$
   - $D(c_1) = \{B_1, \perp\}$
   - $D(d_2) = \{C_2\}$ *(fluent du but : pas de $\perp$ !)*
   - $D(b_2) = \{N_{b2}, A_2, \perp\}$
   - $D(a_2) = \{N_{a2}, \perp\}$
   - $D(c_2) = \{B_2, N_{c2}, \perp\}$

3. **Contraintes « Fluents Mutex » au niveau 1** (`{b1, a1}` et `{b1, c1}`) :
   - $\neg((b_1 \neq \perp) \land (a_1 \neq \perp))$
   - $\neg((b_1 \neq \perp) \land (c_1 \neq \perp))$

4. **Contraintes « Actions Mutex » au niveau 1** (`{A1, Na1}` et `{A1, B1}`) :
   - $(b_1 = A_1) \rightarrow (a_1 \neq N_{a1})$
   - $(b_1 = A_1) \rightarrow (c_1 \neq B_1)$

5. **Contraintes d'« Activités » au niveau 2 (pour `d2`, `b2`, `c2`) :**
   - $(d_2 = C_2) \rightarrow (b_1 \neq \perp)$
   - $(b_2 = N_{b2}) \rightarrow (b_1 \neq \perp)$
   - $(b_2 = A_2) \rightarrow (a_1 \neq \perp)$
   - $(c_2 = B_2) \rightarrow (a_1 \neq \perp)$
   - $(c_2 = N_{c2}) \rightarrow (c_1 \neq \perp)$

*(Vérification mentale : si le solveur fixe $d_2 = C_2$, alors par activité $b_1 \neq \perp \Rightarrow b_1 = A_1$, et par fluents mutex $a_1 = \perp, c_1 = \perp$, et tous les autres fluents niv 2 prennent $\perp$ : solution trouvée $\langle A, C \rangle$ !)*

</details>

---

## Exercice 5 — GP-CSP : Reconstruire un graphe depuis le CSP *(Annale 2021-22 / TD1 Ex 5 — 15 min)*

Voici un CSP équivalent à un graphe de planification obtenu avec GRAPHPLAN. **Reconstruis le graphe de planification complet** (niveaux, arcs de préconditions et d'ajouts, mutex d'actions et de fluents, état initial et but) :

- **Variables :** $\{f_1, f_2, f_3, f_4, f_5, f_6, f_7, f_8\}$
- **Domaines :**
  - $D(f_1) = \{A_1\}$
  - $D(f_2) = \{A_2, A_3, \perp\}$
  - $D(f_3) = \{A_4, A_5, A_6, \perp\}$
  - $D(f_4) = \{A_7, \perp\}$
  - $D(f_5) = \{A_8, \perp\}$
  - $D(f_6) = \{A_9, \perp\}$
  - $D(f_7) = \{A_{10}, \perp\}$
  - $D(f_8) = \{\text{Vrai}, \perp\}$
- **Contraintes Fluents Mutex :**
  - $\neg((f_4 \neq \perp) \land (f_7 \neq \perp))$
  - $\neg((f_5 \neq \perp) \land (f_7 \neq \perp))$
  - $\neg((f_6 \neq \perp) \land (f_7 \neq \perp))$
- **Contraintes Actions Mutex :**
  - $(f_2 = A_2) \rightarrow (f_3 \neq A_6)$
  - $(f_2 = A_3) \rightarrow (f_3 \neq A_5)$
  - $(f_2 = A_3) \rightarrow (f_3 \neq A_6)$
- **Contraintes d'Actions (Activités) :**
  - $(f_1 = A_1) \rightarrow (f_2 \neq \perp) \land (f_3 \neq \perp)$
  - $(f_2 = A_2) \rightarrow (f_4 \neq \perp)$
  - $(f_2 = A_3) \rightarrow (f_5 \neq \perp)$
  - $(f_3 = A_4) \rightarrow (f_5 \neq \perp)$
  - $(f_3 = A_5) \rightarrow (f_4 \neq \perp) \land (f_6 \neq \perp)$
  - $(f_3 = A_6) \rightarrow (f_7 \neq \perp)$
  - $(f_4 = A_7) \rightarrow (f_8 \neq \perp)$
  - $(f_5 = A_8) \rightarrow (f_8 \neq \perp)$
  - $(f_6 = A_9) \rightarrow (f_8 \neq \perp)$
  - $(f_7 = A_{10}) \rightarrow (f_8 \neq \perp)$

<details>
<summary><strong>Voir la correction de l'Exercice 5</strong></summary>

### Lecture niveau par niveau (de droite à gauche ou de gauche à droite)

- **Niveau 0 (État initial) :** `f8` *(car $D(f_8) = \{\text{Vrai}, \perp\}$ et aucune action ne le produit).*

- **Niveau 1 :**
  - **Actions :** `A7`, `A8`, `A9`, `A10` — toutes ont **`f8`** pour unique précondition.
  - **Ajouts :** `A7 -> f4`, `A8 -> f5`, `A9 -> f6`, `A10 -> f7`.
  - **Fluents :** `f4`, `f5`, `f6`, `f7`.
  - **Mutex de fluents (lus directement) :** `{f4, f7}`, `{f5, f7}`, `{f6, f7}`.
  - **Mutex d'actions implicites au niveau 1 :** comme `f4, f5, f6, f7` ont chacun un unique producteur et que `f7` est mutex avec `f4, f5, f6`, on a forcément les mutex d'actions `{A7, A10}`, `{A8, A10}`, `{A9, A10}` au niveau 1.

- **Niveau 2 :**
  - **Actions & préconditions / ajouts :**
    - `A2` : prec `f4` $\rightarrow$ add `f2`
    - `A3` : prec `f5` $\rightarrow$ add `f2`
    - `A4` : prec `f5` $\rightarrow$ add `f3`
    - `A5` : prec `f4, f6` $\rightarrow$ add `f3`
    - `A6` : prec `f7` $\rightarrow$ add `f3`
  - **Mutex d'actions (lus directement) :** `{A2, A6}`, `{A3, A5}`, `{A3, A6}`. *(Remarque : `{A2, A6}` et `{A3, A6}` sont même cohérents avec les fluents mutex `{f4,f7}` et `{f5,f7}` ; `{A3, A5}` est un mutex d'action additionnel. Note : `{A4, A6}` et `{A5, A6}` concernent tous deux le même fluent `f3` donc ne peuvent pas être choisis ensemble dans le CSP, même si `A4`/`A5` ont aussi des préconditions mutex avec `A6`.)*
  - **Fluents :** `f2`, `f3` (non mutex, ex. `A2` et `A4` ne sont pas mutex).

- **Niveau 3 (But) :**
  - **Action :** `A1` : prec `f2, f3` $\rightarrow$ add `f1`.
  - **Fluent du but :** **`f1`** *(seule variable sans $\perp$ dans son domaine !)*

### Schéma récapitulatif
```
Niv 0      Niv 1               Niv 2                 Niv 3
         ┌─► A7  ──► f4 ───┬──► A2 ───┐
         │                 ├──► A5 ───┼──► f2 ──┐
f8 ──────┼─► A8  ──► f5 ───┼──► A3 ───┤         ├──► A1 ──► f1 (BUT)
         │                 ├──► A4 ───┼──► f3 ──┘
         ├─► A9  ──► f6 ───┘          │
         └─► A10 ──► f7 ──────► A6 ───┘
```
*(Avec arcs pointillés de mutex fluents `{f4,f7}`, `{f5,f7}`, `{f6,f7}` et arcs pleins de mutex actions `{A2,A6}`, `{A3,A5}`, `{A3,A6}` + `{A7,A10}`, `{A8,A10}`, `{A9,A10}`.)*

</details>

---

## Exercice 6 — Codage SAT du graphe de planification *(Style Annale 22-23 Problème IV — 15 min)*

1. Explique en une phrase simple la signification de chacune des **4 règles de codage SAT** [Kautz & Selman, 1999].
2. En reprenant le graphe de l'**Exercice 2** (`Init={a}`, `But={c, d}`, `A: a -> +b,-a`, `B: a -> +c`, `C: b -> +d`, qui atteint la solution au niveau 3), **écris l'ensemble des clauses SAT correspondant aux niveaux 0, 1 et 2** (le niveau 3 n'est pas demandé, sauf pour écrire le but dans la Règle 1).

<details>
<summary><strong>Voir la correction de l'Exercice 6</strong></summary>

### 1. Signification des 4 règles
- **Règle 1 :** Les fluents de l'état initial sont vrais au niveau 0, et les fluents du but sont vrais au dernier niveau $k$.
- **Règle 2 :** Si une action (ou Noop) est exécutée au niveau $i$, alors toutes ses préconditions doivent être vraies au niveau $i-1$.
- **Règle 3 :** Tout fluent vrai au niveau $i \ge 1$ (hors état initial) doit être produit par au moins une action (ou Noop) du niveau $i$ qui l'ajoute.
- **Règle 4 :** Deux actions (ou Noops) mutex au même niveau ne peuvent pas être exécutées simultanément.

### 2. Application aux niveaux 0, 1 et 2 de l'Exercice 2

- **Règle 1 (Init au niv 0 et But au niv 3) :**
  $$a_0 \land c_3 \land d_3$$

- **Règle 2 (Action $\Rightarrow$ Préconditions) :**
  - *Niveau 1 :* $A_1 \Rightarrow a_0$ ; $N_{a1} \Rightarrow a_0$ ; $B_1 \Rightarrow a_0$
  - *Niveau 2 :* $N_{b2} \Rightarrow b_1$ ; $C_2 \Rightarrow b_1$ ; $A_2 \Rightarrow a_1$ ; $N_{a2} \Rightarrow a_1$ ; $B_2 \Rightarrow a_1$ ; $N_{c2} \Rightarrow c_1$

- **Règle 3 (Fluent $\Rightarrow \bigvee$ Actions qui l'ajoutent) :**
  - *Niveau 1 :* $b_1 \Rightarrow A_1$ ; $a_1 \Rightarrow N_{a1}$ ; $c_1 \Rightarrow B_1$
  - *Niveau 2 :* $d_2 \Rightarrow C_2$ ; $b_2 \Rightarrow N_{b2} \lor A_2$ ; $a_2 \Rightarrow N_{a2}$ ; $c_2 \Rightarrow B_2 \lor N_{c2}$

- **Règle 4 (Mutex d'actions : $\neg n_a \lor \neg n_b$) :**
  - *Niveau 1 (2 mutex) :*
    $$\neg A_1 \lor \neg N_{a1} \quad ; \quad \neg A_1 \lor \neg B_1$$
  - *Niveau 2 (10 mutex = 2 structurels + 8 contextuels) :*
    - Structurels : $\neg A_2 \lor \neg N_{a2}$ ; $\neg A_2 \lor \neg B_2$
    - Contextuels (`N_b2` avec `A2, Na2, B2, Nc2`) : $\neg N_{b2} \lor \neg A_2$ ; $\neg N_{b2} \lor \neg N_{a2}$ ; $\neg N_{b2} \lor \neg B_2$ ; $\neg N_{b2} \lor \neg N_{c2}$
    - Contextuels (`C2` avec `A2, Na2, B2, Nc2`) : $\neg C_2 \lor \neg A_2$ ; $\neg C_2 \lor \neg N_{a2}$ ; $\neg C_2 \lor \neg B_2$ ; $\neg C_2 \lor \neg N_{c2}$

*(Astuce de relecture : vérifie toujours que tu as reporté les mutex **structurels** du niveau 1 au niveau 2 !)*

</details>

---

## Exercice 7 — Examen Blanc Chrono *(1 heure, conditions réelles !)*

> **Pour te tester avant le jour J :** prends une feuille vierge, range la fiche de révision, mets un chrono de **60 minutes**, et fais les parties **au programme** de [Examen M2 Planification22-23.pdf](file:///home/haleckse/M2-IAFA-S1/reseaux-bayesiens-et-plannification/plannification/annale/Examen%20M2%20Planification22-23.pdf) :
> - **Problème I** (questions 1 à 18 : GRAPHPLAN / LCGP)
> - **Problème III** (questions 1 à 5 : GP-CSP)
> - **Problème IV** (codage SAT niveaux 0, 1, 2)
> - *(Bonus 5 min : Problème V — PDDL)*
>
> Puis corrige-toi avec [Examen M2 Planification Corrigé.pdf](file:///home/haleckse/M2-IAFA-S1/reseaux-bayesiens-et-plannification/plannification/annale/Examen%20M2%20Planification%20Corrigé.pdf).
>
> **Attention à 2 petites coquilles dans le corrigé officiel du prof :**
> - *Problème IV (page 7)* : dans la Règle 4 au niveau 2, le corrigé a oublié le mutex structurel `¬Na2 ∨ ¬B2` (pourtant bien présent !). Et `Nb2 -> b1` a été écrit deux fois par erreur dans la Règle 2.
> - *Problème V (page 8)* : lignes 8 et 9 du corrigé inversées/copiées-collées — ligne 8 (`at end (pointing ?s ?d_new)`) signifie bien *« à la fin de l'action le satellite pointe vers `?d_new` »*, et ligne 9 (`at start (not (pointing ?s ?d-prev))`) signifie *« dès le début de l'action le satellite ne pointe plus vers `?d-prev` »*.
