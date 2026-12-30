# Révision — Planification (M2 IAFA)

> **Infos examen (mail de Pierre Régnier) :**
> - **Durée :** **1 h** *(1 h 20 tiers-temps)* · **Aucun document autorisé**.
> - **Format :** similaire (en plus court) au sujet **22-23** (`Examen M2 Planification22-23.pdf`).
> - **Au programme :** uniquement Séance 1 (*Introduction*) et Séances 2–3 (*GRAPHPLAN*) :
>   1. **Introduction & cadre classique**
>   2. **GRAPHPLAN**
>   3. **LCGP**
>   4. **GP-CSP & codage CSP du graphe de planification**
>   5. **Codage SAT du graphe de planification**
> - **Hors programme (ne pas réviser) :** Séance 4 (*Espaces d'états*, heuristiques `Sum`, `Max`, `FF` = Problème II de 22-23), apprentissage par renforcement (Q-learning).

---

## 1. Introduction & Cadre classique

### Les mots de base (l'analogie du robot cuisinier)
- **Fluent** : un fait simple qui est vrai dans le monde à un instant donné (ex : `a`, `b`, `œuf_entier`).
- **État $E$** : l'ensemble des fluents vrais à un moment donné (ex : $E = \{a, b\}$).
- **Action (format STRIPS)** :
  $$\text{Action} : \text{Prec} \longrightarrow +\text{Add},\ -\text{Del}$$
  - **Préconditions (`Prec`)** : ce qui doit être vrai *avant* pour pouvoir exécuter l'action ($\text{Prec}(A) \subseteq E$).
  - **Ajouts (`Add`, les `+`)** : ce qui devient vrai *après*.
  - **Retraits (`Del`, les `-`)** : ce qui disparaît *après*.
  - Tout le reste **reste inchangé** : $E' = (E \setminus \text{Del}(A)) \cup \text{Add}(A)$.
- **Problème de planification** : un triplet $\langle O, I, B \rangle$ = opérateurs/actions $O$, état initial $I$, but $B$.
- **Plan-solution** : une suite d'actions qui, appliquée depuis $I$, mène à un état contenant **tout** le but $B$.

---

### Le « cadre classique » de la planification *(question de cours fréquente !)*
Pour rendre la planification faisable, on se place dans un monde « jeu d'échecs parfait » défini par **6 hypothèses** :

| Sur le **Monde** *(mémo : **FSO**)* | Explication simple | Sur les **Actions** *(mémo : **DID**)* | Explication simple |
| :--- | :--- | :--- | :--- |
| **1. Fini** | Nombre limité d'objets et d'états | **4. Discrètes** | Pas de valeurs continues |
| **2. Statique** | Le monde ne change pas tout seul pendant qu'on réfléchit | **5. Instantanées** | Pas de durée (pas de gestion du temps) |
| **3. Observabilité totale** | On connaît 100 % de l'état du monde, rien n'est caché | **6. Déterministes** | Zéro hasard : le résultat est toujours certain |

---

### Les 4 propriétés d'un planificateur
- **Sain** : tout plan qu'il renvoie est un vrai plan-solution *(il ne se trompe jamais)*.
- **Complet** : s'il existe une solution, il en trouve toujours une *(il ne rate aucune solution)*.
- **Optimal** : il trouve la meilleure solution selon un critère *(ex : nombre minimal de niveaux ou d'actions)*.
- **Systématique** : il n'explore jamais deux fois le même plan *(deux feuilles différentes de l'arbre = deux plans différents)*.

*(Complexité à retenir au cas où : trouver un plan en cadre classique = **PSPACE-complet** ; trouver un plan de taille fixée $k$ = **NP-complet**.)*

> **Mini-bonus PDDL (5 min de sécurité) :** le Problème V de l'examen 22-23 (action durative `turn_to`) vient de la fin du PDF d'Introduction (p. 58). Même si PDDL n'est pas listé dans le mail, retiens juste ces 4 mots-clés au cas où :
> - `(:durative-action ...)` : action qui a une durée (`:duration (= ?duration ...)`).
> - `(at start ...)` : vrai/appliqué **au début** de l'action.
> - `(over all ...)` : doit rester vrai **pendant toute la durée** de l'action.
> - `(at end ...)` : vrai/appliqué **à la fin** de l'action.

---

## 2. GRAPHPLAN *(le cœur de l'examen)*

### 2.1 Comment lire un graphe de planification
Le graphe se lit de **gauche à droite** (comme le temps qui passe : Niveau 0 → Niveau 1 → Niveau 2 → …) :
- **Niveau 0** : uniquement les fluents de l'**état initial** (lettres minuscules).
- **Chaque niveau $i \ge 1$** contient **2 colonnes** :
  1. Les **Actions** (majuscules `A, B, C` + les **No-Op** `N_a, N_b, N_c`).
  2. Les **Fluents** (minuscules `a, b, c, d`).
- **Qu'est-ce qu'un No-Op (`N_a`) ?** C'est une action « photocopieuse / ne rien faire » (`a -> +a`) qui sert simplement à **conserver** un fluent d'un niveau au suivant.
- **Les flèches noires :**
  - Flèche pleine qui **entre** dans une action (gauche → action) = **Précondition** (`Prec`).
  - Flèche pleine qui **sort** d'une action (action → droite) = **Ajout** (`+`, `Add`).
  - Flèche **en pointillés** qui **sort** d'une action = **Retrait** (`-`, `Del`).
- **Les arcs courbes de couleur (les MUTEX = « ennemis jurés ») :**
  - **Arc en trait PLEIN** entre deux actions = **mutex d'actions** *(impossible de les exécuter ensemble à ce niveau)*.
  - **Arc en POINTILLÉS** entre deux fluents = **mutex de fluents** *(impossible d'avoir ces deux faits vrais ensemble à ce niveau)*.

---

### 2.2 📋 Fiche Mémo « dans ma tête » : Construire le graphe et tracer TOUS les mutex

Pour chaque niveau $i = 1, 2, 3, \dots$, pose-toi ces questions **toujours dans cet ordre** :

#### Étape 0 *(si tu dois dessiner le graphe toi-même)* : Quelles actions mettre au niveau $i$ ?
> 🧠 **Question :** *« Quelles actions ont le droit d'apparaître ici ? »*
- Un **No-Op** (`N_x`) pour chaque fluent `x` présent au niveau $i-1$.
- Chaque vraie action dont **toutes les préconditions** sont présentes au niveau $i-1$ **ET ne sont pas reliées par un pointillé (non mutex)** au niveau $i-1$.
- Ensuite, tu écris dans la colonne de droite tous les fluents produits par les flèches pleines (`+`) de ces actions.

#### Étape 1 : Les MUTEX D'ACTIONS structurels *(traits PLEINS)*
> 🧠 **Question :** *« Quelles actions cassent quelque chose (`-x`) ? »*
- Je repère chaque action qui a une **flèche noire en pointillés** (`-x`).
- Je trace un **arc plein** entre elle et toute autre action qui utilise `x` en **précondition** *(flèche qui entre)* ou en **ajout** *(flèche pleine qui sort)*.
- 💡 **Astuce :** un mutex structurel est **éternel** → aux niveaux suivants, je le recopie directement sans recalculer !

#### Étape 2 : Les MUTEX D'ACTIONS contextuels *(traits PLEINS)*
> 🧠 **Question :** *« Quels fluents étaient ennemis (en pointillés) au niveau juste avant ($i-1$) ? »*
- Pour chaque paire de fluents `(p, q)` reliée par un **pointillé** au niveau $i-1$ :
- Je trace un **arc plein** entre toute action du niveau $i$ qui a `p` en précondition et toute action du niveau $i$ qui a `q` en précondition.

#### Étape 3 : Les MUTEX DE FLUENTS *(traits EN POINTILLÉS)*
> 🧠 **Question :** *« Existe-t-il au moins UN duo d'actions AMIES (sans arc plein entre elles) qui fabrique `p` et `q` ? »*
- 💡 **Astuce gain de temps :** au niveau 1 je teste toutes les paires de fluents ; à partir du niveau 2, je ne teste **QUE les paires qui avaient déjà un pointillé au niveau $i-1$** *(deux fluents amis ne redeviennent jamais ennemis !)*.
- **Si OUI** (au moins 1 duo d'actions sans arc plein) → **je ne trace rien** (ils ne sont pas/plus mutex).
- **Si NON** (tous les duos possibles ont un arc plein) → **je trace un arc en POINTILLÉS** entre `p` et `q`.

---

#### Application complète : l'examen 2022-2023 (Problème I)
> **État initial** $= \{a\}$ · **But** $= \{b, c, d\}$  
> **Actions :** `A : a -> +b` · `B : a -> +c, -a` · `C : b, c -> +d`

- **Niveau 1 :** Actions `A, N_a, B` → Fluents `b, a, c`.
  1. *Structurels :* seule `B` a `-a`. `A` et `N_a` utilisent `a` → arcs pleins **`(A, B)`** et **`(N_a, B)`**.
  2. *Contextuels :* aucun (Niveau 0 n'a que `a`).
  3. *Fluents :* `b ← {A}`, `a ← {N_a}`, `c ← {B}`.
     - `(b, a)` : `(A, N_a)` ami → rien.
     - `(b, c)` : `(A, B)` mutex → **pointillé `(b, c)`**.
     - `(a, c)` : `(N_a, B)` mutex → **pointillé `(a, c)`**.
- **Niveau 2 :** `C` n'apparaît PAS car ses préconditions `b` et `c` sont mutex au N1 ! Actions `N_b, A, N_a, B, N_c` → Fluents `b, a, c`.
  1. *Structurels (recopiés) :* **`(A, B)`**, **`(N_a, B)`**.
  2. *Contextuels (depuis `(b, c)` et `(a, c)` du N1) :* seul `N_c` a besoin de `c` → arcs pleins **`(N_b, N_c)`**, **`(A, N_c)`**, **`(N_a, N_c)`**, **`(B, N_c)`**.
  3. *Fluents (on teste seulement `(b, c)` et `(a, c)`) :* `b ← {N_b, A}`, `a ← {N_a}`, `c ← {B, N_c}`.
     - `(b, c)` : le duo `(N_b, B)` n'a pas d'arc plein → **ami ! Le mutex `(b, c)` disparaît !**
     - `(a, c)` : `(N_a, B)` mutex et `(N_a, N_c)` mutex → **pointillé `(a, c)`**.
- **Niveau 3 :** maintenant `b` et `c` ne sont plus mutex → `C` apparaît ! On obtient `d`. Le but `{b, c, d}` est présent et sans aucun mutex entre ses éléments → on peut extraire un plan !

---

### 2.3 📋 Fiche Mémo « dans ma tête » : Extraire le plan (`Noop-first`) & Plans séquentiels

On lit le graphe **À L'ENVERS (de droite à gauche)**, en partant du **But** au dernier niveau :

> 🧠 **À chaque niveau (en reculant de droite à gauche) :**
> 1. Pour chaque fluent que je dois obtenir à droite, je choisis une action qui le produit, en appliquant **`Noop-first`** = **je prends le `N_x` en priorité s'il existe**, sinon une vraie action *(dans l'ordre alphabétique s'il y a le choix)*.
> 2. **Vérification :** les actions choisies à ce niveau doivent être **toutes amies 2 à 2** (aucun arc plein entre elles) ! Si deux actions choisies sont mutex, je reviens en arrière (backtrack) et j'essaie une autre action.
> 3. Les **préconditions** de toutes les actions choisies deviennent mes **nouveaux sous-buts** pour le niveau juste à gauche !
> 4. Je continue jusqu'au Niveau 0.

#### Application sur l'examen 2022-2023 (But $= \{b, c, d\}$ au Niveau 3) :
1. **Niveau 3** — on veut `{b, c, d}` :
   - pour `b` → `N_b` *(Noop-first !)*
   - pour `c` → `N_c` *(Noop-first !)*
   - pour `d` → `C` *(seule option)*
   - Check mutex : `N_b`, `C`, `N_c` sont-elles amies ? **OUI !** (aucun arc plein entre elles).
   - Préconditions à obtenir au Niveau 2 : `b` (pour `N_b` et `C`) et `c` (pour `C` et `N_c`) → sous-buts $= \{b, c\}$.
2. **Niveau 2** — on veut `{b, c}` :
   - pour `b` → `N_b` *(Noop-first)*
   - pour `c` → si j'essaie `N_c`, problème : `N_b` et `N_c` sont **mutex** ! Donc je prends l'autre créateur de `c` : **`B`** !
   - Check mutex : `N_b` et `B` sont amies ? **OUI !**
   - Préconditions à obtenir au Niveau 1 : `b` (pour `N_b`) et `a` (pour `B`) → sous-buts $= \{a, b\}$.
3. **Niveau 1** — on veut `{a, b}` :
   - pour `a` → `N_a` *(seule option)*
   - pour `b` → `A` *(seule option)*
   - Check mutex : `N_a` et `A` sont amies ? **OUI !**
   - Préconditions au Niveau 0 : `{a}` = état initial → **TERMINÉ !**

- **Plan-solution renvoyé par GRAPHPLAN** *(on le lit de gauche à droite !)* :
  $$\langle \{A, N_a\},\ \{N_b, B\},\ \{N_b, C, N_c\} \rangle$$
- **Plans séquentiels associés :** on enlève tous les `No-Op` et on met les vraies actions dans l'ordre des niveaux *(s'il y avait 2 vraies actions dans un même niveau, on pourrait les mettre dans les 2 ordres possibles)* :
  $$\langle A, B, C \rangle$$

---

### 2.4 Les questions de cours GRAPHPLAN qui tombent TOUT LE TEMPS *(réponses exactes du corrigé)*

| Question type à l'examen | Réponse exacte à écrire sur la copie |
| :--- | :--- |
| **Mutex structurel : exemple, nom, intérêt ?** *(Q6)* | Ex : mutex entre `A` et `B`. C'est un **mutex structurel** : il est **permanent** quel que soit le niveau, donc **n'a pas à être recalculé** aux niveaux suivants. |
| **Mutex contextuel : exemple ?** *(Q7)* | Ex : mutex entre les fluents `b` et `c` (existe au niveau 1, disparaît au niveau 2). C'est un **mutex contextuel**. |
| **Pourquoi `N_a` et `N_c` sont mutex au niveau 3 ?** *(Q8)* | Car leurs **préconditions** `a` et `c` sont **mutex au niveau précédent** (niveau 2). |
| **Quand 2 fluents sont-ils mutex au niveau $i$ ?** *(Q9)* | **Ssi** il n'existe **aucun couple d'actions non mutex** de ce même niveau qui les produise. |
| **Heuristique d'extraction la plus efficace ?** *(Q5)* | **`NoopFirst, Level-Based, NumberMutex`** *(priorité aux fluents apparus le plus tard — si égalité, ceux avec le plus de mutex — établis par les No-Op d'abord, puis actions apparues le plus tôt — si égalité, celles avec le moins de mutex)*. |
| **Que fait GRAPHPLAN si un but est présent au niveau $i$ MAIS contient des fluents mutex ?** *(Q10)* | Il **ne peut pas** démarrer de tentative d'extraction de plan → il passe à la construction du **niveau suivant** ($i+1$). |
| **Que se passe-t-il quand les fluents du but sont présents et NON mutex au niveau $i$ ?** *(Q11)* | Il lance une **tentative d'extraction**. Si elle échoue, il mémorise les sous-buts impossibles (**`NoGood`**), vérifie si le graphe s'est stabilisé ; sinon il construit le niveau $i+1$. |
| **Quand deux niveaux successifs sont-ils identiques / condition d'arrêt (pas de solution) ?** *(Q12)* | Ssi les deux niveaux ont les **mêmes actions**, les **mêmes fluents**, les **mêmes mutex d'actions et de fluents**, ET les **mêmes `NoGood`** *(ne jamais oublier les `NoGood` !)*. Dans ce cas, il conclut qu'il n'y a **pas de solution**. |

---

## 3. LCGP — Relation d'autorisation vs Indépendance

### L'idée simple (pourquoi inventer LCGP ?)
Dans GRAPHPLAN, `A` (`a -> +b`) et `B` (`a -> +c, -a`) sont **interdites** au même niveau parce qu'on veut pouvoir les exécuter dans **n'importe quel ordre** (`A` puis `B`, OU `B` puis `A`).
Or ici, **`A` puis `B` marche très bien !** Seul `B` puis `A` casse tout.

**LCGP** se dit : *« Tant qu'il existe **au moins un ordre qui marche** (`A` puis `B`, OU `B` puis `A`), on les autorise dans le même niveau ! »*
Résultat : le graphe a **moins de mutex**, donc trouve une solution en **moins de niveaux** !

---

### Les 4 formules PAR CŒUR *(Questions 13 à 16 de l'exam 22-23 !)*

1. **Relation d'autorisation ($A_1$ autorise $A_2$, noté $A_1 \prec A_2$)** :
   > 🧠 *Image mentale :* je veux faire **$A_1$ d'abord, puis $A_2$ juste après**, et à la fin je veux avoir les effets des deux :
   > - $A_1$ ne doit pas casser une précondition de $A_2$ : $\text{Del}(A_1) \cap \text{Prec}(A_2) = \emptyset$
   > - $A_2$ ne doit pas effacer ce que $A_1$ vient d'ajouter : $\text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$

   $$A_1 \prec A_2 \iff \text{Prec}(A_2) \cap \text{Del}(A_1) = \emptyset \quad \text{et} \quad \text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$$

2. **Relation d'indépendance ($A_1 \# A_2$, utilisée dans GRAPHPLAN)** *(marche dans les 2 sens)* :
   $$A_1 \# A_2 \iff (A_1 \prec A_2) \quad \text{et} \quad (A_2 \prec A_1)$$

3. **Mutex d'action dans GRAPHPLAN** *(il suffit qu'UN sens échoue → **OU**)* :
   $$\text{mutex}_{\text{GP}}(A_1, A_2) \iff \neg(A_1 \prec A_2) \quad \textbf{ou} \quad \neg(A_2 \prec A_1)$$

4. **Mutex d'action dans LCGP** *(il faut que LES DEUX sens échouent → **ET**)* :
   $$\text{mutex}_{\text{LCGP}}(A_1, A_2) \iff \neg(A_1 \prec A_2) \quad \textbf{et} \quad \neg(A_2 \prec A_1)$$

*(+ toujours les mutex contextuels si préconditions mutex au niveau précédent !)*

> 💡 **Astuce mémo inratable :**
> - **GRAPHPLAN** est sévère → mutex si un seul sens bloque (**OU**).
> - **LCGP** est cool → mutex seulement si les deux sens bloquent (**ET**).

#### Exemple de l'exam 2022-2023 (Questions 17–18) :
- `A : a -> +b` (`Del(A) = ∅`, `Add(A) = {b}`, `Prec(A) = {a}`)
- `B : a -> +c, -a` (`Del(B) = {a}`, `Add(B) = {c}`, `Prec(B) = {a}`)
- Testons `A < B` : $\text{Prec}(B) \cap \text{Del}(A) = \{a\} \cap \emptyset = \emptyset$ (OK) et $\text{Add}(A) \cap \text{Del}(B) = \{b\} \cap \{a\} = \emptyset$ (OK) → **`A < B` est autorisé !**
- Testons `B < A` : $\text{Prec}(A) \cap \text{Del}(B) = \{a\} \cap \{a\} = \{a\} \neq \emptyset$ → `B < A` est interdit.
- **Conséquence dans LCGP :** `A` et `B` ne sont **plus mutex** au Niveau 1 ! Donc `b` et `c` ne sont plus mutex au Niveau 1 → `C` apparaît dès le **Niveau 2** !
- **Plan LCGP (2 niveaux au lieu de 3) :** $\langle \{A, B\},\ \{C\} \rangle$ avec $A \prec B$ → plan séquentiel $\langle A, B, C \rangle$.

---

## 4. GP-CSP & Codage CSP du graphe de planification

### 4.1 Principe général *(Problème III, Q1)*
**GP-CSP** construit le graphe de planification comme GRAPHPLAN jusqu'à obtenir les fluents du but non mutex. Il **encode ensuite ce graphe en un problème CSP**, le confie à un **solveur CSP**, puis **décode la solution du CSP** pour obtenir un plan-solution *(si le CSP n'a pas de solution, on ajoute un niveau au graphe et on recommence)*.

---

### 4.2 📋 Fiche Mémo « dans ma tête » : Comment encoder un graphe en CSP

> 💡 **La règle d'or à ne JAMAIS inverser :**
> - Les **Variables** du CSP = les **FLUENTS** *(sauf ceux de l'état initial)*
> - Les **Valeurs** (domaines) = les **ACTIONS** qui produisent ce fluent *(+ la valeur `⊥`)*

#### 1. Variables
- **Tous les fluents du graphe, SAUF ceux de l'état initial (Niveau 0).**
- *Pourquoi on ignore l'état initial ?* Parce que ces fluents sont **déjà vrais** : on n'a pas à leur affecter une action pour les établir !

#### 2. Domaines $D(f)$
- Pour chaque variable $f$, $D(f)$ contient **toutes les actions (y compris No-Op) qui ont une flèche pleine `+` vers $f$**.
- On ajoute la valeur **`⊥`** (« inactif / non utilisé ») dans le domaine de **toutes les variables SAUF celles du BUT**.
- *Pourquoi rajouter `⊥` ?* *(Q5 de l'exam !)* Affecter `⊥` à une variable signifie que ce fluent **ne fait pas partie du plan-solution**. Cela permet de passer d'un **CSP dynamique** (nombre de variables variable) à un **CSP classique** (ensemble fixe de variables). On ne la met pas aux fluents du but car ils doivent obligatoirement être établis.

#### 3. Les 3 types de contraintes à écrire
| Type de contrainte | 🧠 Question dans ma tête | Formule exacte à écrire |
| :--- | :--- | :--- |
| **1. Fluents mutex** | *Quels fluents ont un arc en pointillés entre eux ?* | $\neg\big((f_i \neq \bot) \land (f_j \neq \bot)\big)$ *(« ils ne peuvent pas être actifs tous les deux »)* |
| **2. Actions mutex** | *Quelles actions $A_u$ (dans $D(f_i)$) et $A_v$ (dans $D(f_j)$) ont un arc plein entre elles ?* | $(f_i = A_u) \rightarrow (f_j \neq A_v)$ *(« si je choisis $A_u$ pour $f_i$, je ne peux pas choisir $A_v$ pour $f_j$ »)* |
| **3. Activités (Actions)** | *Si je choisis $A_u$ pour fabriquer $f_i$, de quelles préconditions $p_1, p_2$ (hors état initial) a-t-elle besoin ?* | $(f_i = A_u) \rightarrow (p_1 \neq \bot) \land (p_2 \neq \bot)$ *(« ses préconditions doivent être actives »)* |

---

### 4.3 Comment faire l'inverse : Reconstruire le graphe à partir du CSP *(TD1 Exo 5 & Annales 20-21 / 21-22)*

Si le prof te donne un CSP et demande de redessiner le graphe, lis-le **de droite à gauche** en 4 coups d'œil :
1. **Trouve le BUT (tout à droite) :** ce sont les variables qui n'ont **PAS `⊥`** dans leur domaine *(ex : $D(f_1) = \{A_1\}$)*. *(S'il y a une variable avec `{Vrai}` ou `{T}` dans un vieux sujet, c'est l'état initial tout à gauche.)*
2. **Trouve les flèches d'AJOUT (`action -> fluent`) :** chaque action dans $D(f)$ pointe vers $f$ *(ex : $D(f_2) = \{A_2, A_3, \bot\}$ ⇒ $A_2 \to f_2$ et $A_3 \to f_2$)*.
3. **Trouve les flèches de PRÉCONDITION (`fluent -> action`) :** lis les **contraintes d'activités** ! Si $(f_1 = A_1) \rightarrow (f_2 \neq \bot) \land (f_3 \neq \bot)$, ça veut dire que $f_2$ et $f_3$ sont les préconditions de $A_1$ ⇒ trace $f_2 \to A_1$ et $f_3 \to A_1$ (au niveau précédent) !
4. **Trace les MUTEX :**
   - Chaque contrainte $\neg((f_i \neq \bot) \land (f_j \neq \bot))$ = **arc en pointillés** entre $f_i$ et $f_j$.
   - Chaque contrainte $(f_i = A_u) \rightarrow (f_j \neq A_v)$ = **arc plein** entre $A_u$ et $A_v$.

---

## 5. Codage SAT du graphe de planification *(BLACKBOX — Kautz & Selman, 1999)*

### Principe
On transforme le graphe de planification (de longueur $k$) en une **base de clauses logiques** (variables booléennes `a0, b1, A1, Na1...`), puis on la donne à un **solveur SAT**. Un modèle trouvé par le solveur se décode directement en un plan-solution *(sinon, on relance pour $k+1$)*.

---

### 📋 Fiche Mémo : Les 4 règles de codage SAT

| Règle | Formule du cours | Traduction « enfant » & 🧠 Question dans ma tête |
| :---: | :--- | :--- |
| **1** | $\displaystyle\left(\bigwedge_{n_f \in \text{Init}} n_f\right) \land \left(\bigwedge_{n_f \in \text{But}} n_f\right)$ | **État initial et But :** les fluents du départ (niveau 0) ET du but (dernier niveau $k$) doivent tous être vrais.<br>🧠 *« Qu'ai-je au niveau 0 et que veux-je au dernier niveau ? »* |
| **2** | $\displaystyle\bigwedge_{(n_f, n_a) \in \text{ArcsPrec}} (n_a \Rightarrow n_f)$ | **Préconditions des actions :** si j'exécute une action au niveau $i$, toutes ses préconditions doivent être vraies au niveau $i-1$.<br>🧠 *« Pour chaque flèche qui ENTRE dans une action : `Action_i -> Prec_(i-1)` »* |
| **3** | $\displaystyle\bigwedge_{n_f \in F \setminus \text{Init}} \left(n_f \Rightarrow \bigvee_{(n_a, n_f) \in \text{ArcsAdd}} n_a\right)$ | **Établissement des fluents :** chaque fluent (après le niveau 0) ne peut être vrai que si **au moins une** des actions (ou No-Op) qui le fabriquent est choisie.<br>🧠 *« Pour chaque fluent (niveaux $\ge 1$) : `Fluent_i -> Action1_i ∨ Action2_i ∨ ...` »* |
| **4** | $\displaystyle\bigwedge_{\{n_a, n_b\} \in \text{MutexA}} (\neg n_a \lor \neg n_b)$ | **Exclusions mutuelles d'actions :** deux actions mutex ne peuvent pas être exécutées en même temps.<br>🧠 *« Pour chaque arc PLEIN entre deux actions : `¬Act1_i ∨ ¬Act2_i` »* |

*(Remarque : on n'a pas besoin de règle spéciale pour les mutex de fluents ni pour les flèches de retrait `-`, car les mutex d'actions de la Règle 4 les capturent déjà !)*

---

### Exemple complet corrigé : Problème IV de l'examen 2022-2023 *(niveaux 0, 1 et 2)*

À partir du graphe du Problème I complété aux niveaux 0, 1 et 2 (avec but au niveau 3) :
- **Règle 1 (Init niveau 0 + But niveau 3) :**
  $$a_0 \land b_3 \land c_3 \land d_3$$
- **Règle 2 (Chaque flèche entrante `Prec -> Action` aux niveaux 1 et 2) :**
  - *Niveau 1 :* $A_1 \Rightarrow a_0$ ; $Na_1 \Rightarrow a_0$ ; $B_1 \Rightarrow a_0$
  - *Niveau 2 :* $Nb_2 \Rightarrow b_1$ ; $A_2 \Rightarrow a_1$ ; $Na_2 \Rightarrow a_1$ ; $B_2 \Rightarrow a_1$ ; $Nc_2 \Rightarrow c_1$
- **Règle 3 (Chaque fluent des niveaux 1 et 2 $\Rightarrow$ disjonction de ses créateurs) :**
  - *Niveau 1 :* $b_1 \Rightarrow A_1$ ; $a_1 \Rightarrow Na_1$ ; $c_1 \Rightarrow B_1$
  - *Niveau 2 :* $b_2 \Rightarrow Nb_2 \lor A_2$ ; $a_2 \Rightarrow Na_2$ ; $c_2 \Rightarrow B_2 \lor Nc_2$
- **Règle 4 (Chaque arc PLEIN entre actions aux niveaux 1 et 2) :**
  - *Niveau 1 (2 mutex) :* $\neg A_1 \lor \neg B_1$ ; $\neg Na_1 \lor \neg B_1$
  - *Niveau 2 (6 mutex) :* $\neg A_2 \lor \neg B_2$ ; $\neg Na_2 \lor \neg B_2$ ; $\neg Nb_2 \lor \neg Nc_2$ ; $\neg A_2 \lor \neg Nc_2$ ; $\neg Na_2 \lor \neg Nc_2$ ; $\neg B_2 \lor \neg Nc_2$

---

## 6. Checklist express « 10 minutes avant l'examen » ✅

Relis juste ces 8 points avant de poser ton stylo :
1. **Cadre classique :** Monde = **Fini, Statique, Observabilité totale** ; Actions = **Discrètes, Instantanées, Déterministes**.
2. **Mutex actions :** Structurel (un `-` détruit un `Prec` ou un `+`, permanent) **OU** Contextuel (préconditions mutex au niveau précédent).
3. **Mutex fluents :** ssi **aucun couple d'actions non mutex** de ce niveau ne les produit.
4. **Niveaux identiques / arrêt sans solution :** mêmes actions, mêmes fluents, mêmes mutex d'actions & fluents **ET mêmes `NoGood`**.
5. **Meilleure heuristique d'extraction GRAPHPLAN :** `NoopFirst, Level-Based, NumberMutex`.
6. **LCGP vs GRAPHPLAN :**
   - $A_1 \prec A_2 \iff \text{Prec}(A_2) \cap \text{Del}(A_1) = \emptyset \land \text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$
   - Indépendance $A_1 \# A_2 \iff A_1 \prec A_2 \land A_2 \prec A_1$
   - Mutex GP = **OU** ($\neg(A_1 \prec A_2) \lor \neg(A_2 \prec A_1)$) · Mutex LCGP = **ET** ($\neg(A_1 \prec A_2) \land \neg(A_2 \prec A_1)$)
7. **GP-CSP :** Variables = **fluents** *(sauf état initial)* · Valeurs = **actions** *(+ `⊥` partout sauf au but, pour passer d'un CSP dynamique à un CSP classique)*.
8. **SAT (4 règles) :** `1.` Init & But · `2.` Action $\Rightarrow$ Prec · `3.` Fluent $\Rightarrow \bigvee$ Actions créatrices · `4.` $\neg A_1 \lor \neg A_2$ pour chaque mutex d'action.
