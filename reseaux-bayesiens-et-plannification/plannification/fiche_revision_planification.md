# Fiche de Révision Complète — Planification (M2 IAFA)

> **Infos examen (mail de Pierre Régnier) :**
> - **Durée :** 1 h (1 h 20 tiers-temps) · **Aucun document autorisé**
> - **Format :** Similaire (en plus court) à [Examen M2 Planification22-23.pdf](file:///home/haleckse/M2-IAFA-S1/reseaux-bayesiens-et-plannification/plannification/annale/Examen%20M2%20Planification22-23.pdf)
> - **Programme officiel :** Introduction, **GRAPHPLAN**, **LCGP**, **GP-CSP** & **codage CSP du graphe de planification**, **codage SAT du graphe de planification** *(Séances 1, 2 et 3 uniquement — pas d'espaces d'états / Sum / Max / FF)*.

---

## Table des matières

1. [Introduction & Cadre classique](#1-introduction--cadre-classique)
2. [GRAPHPLAN — Le cœur de l'examen](#2-graphplan--le-cœur-de-lexamen)
3. [LCGP & Relation d'autorisation](#3-lcgp--relation-dautorisation)
4. [GP-CSP & Codage CSP du graphe de planification](#4-gp-csp--codage-csp-du-graphe-de-planification)
5. [Codage SAT du graphe de planification (BLACKBOX)](#5-codage-sat-du-graphe-de-planification-blackbox)
6. [Bonus rapide : STRIPS, ADL & PDDL (Séance 1)](#6-bonus-rapide--strips-adl--pddl-séance-1)
7. [Mémo Express « Par Cœur » (10 min avant l'examen)](#7-mémo-express--par-cœur--10-min-avant-lexamen)

---

## 1. Introduction & Cadre classique

### 1.1 Idée intuitive
Planifier, c'est comme **écrire une recette de cuisine avant de toucher aux casseroles** : on part d'une situation de départ (**état initial**), on a un objectif (**but**), on connaît les gestes autorisés (**actions**), et on cherche une suite d'actions (**plan-solution**) qui nous amène au but.

### 1.2 Définitions exactes du cours
- **Plan :** collection organisée de descriptions d'opérations, destinée à guider l'action d'un ou plusieurs agents dans un monde particulier pour atteindre un but préalablement défini.
- **Planification :** domaine / processus qui synthétise automatiquement, par une procédure formalisée, un plan (le système qui le produit est le **planificateur**).
- **Exécution :** réalisation des actions dans le monde réel en suivant les directives du plan.
- **Plan-solution (plan correct) :** plan dont l'exécution fait évoluer le monde de l'état initial vers un état satisfaisant le but.
- **Flexibilité d'un plan-solution :** capacité à pouvoir modifier le plan (ordre d'actions non ordonnées, instanciation de variables) sans perdre sa correction.

### 1.3 Les 4 propriétés d'un planificateur *(à connaître par cœur)*
| Propriété | Définition exacte | En clair |
|---|---|---|
| **Sain** *(sound)* | Tous les plans qu'il produit sont des plans-solutions. | Il ne raconte jamais de bêtises. |
| **Complet** | S'il existe un plan-solution, il en trouve un. | S'il y a une solution, il la trouve. |
| **Systématique** | Deux feuilles distinctes de l'arbre de recherche correspondent à des plans différents. | Il ne teste jamais deux fois la même chose. |
| **Optimal** | Les plans-solutions produits sont optimaux selon un critère donné (nb d'actions, nb de niveaux, durée, ressources…). | Il trouve le *meilleur* plan selon un critère. |

### 1.4 Le cadre « classique » de la planification *(question classique d'annale !)*
Le cadre classique simplifie le problème en posant **6 hypothèses restrictives** (3 sur le monde, 3 sur les actions) :

| Sur le **Monde** | Sur les **Actions** |
|---|---|
| 1. **Fini** *(nombre fini d'états / objets)* | 1. **Discrètes** *(pas de variables continues)* |
| 2. **Statique** *(le monde ne change que par nos actions)* | 2. **Instantanées** *(pas de durée ni de recouvrement)* |
| 3. **Observabilité totale** *(on connaît l'état exact du monde)* | 3. **Déterministes** *(une action a toujours les mêmes effets)* |

> **Pourquoi ce cadre restrictif ?** Pour concevoir des algorithmes indépendants du domaine qui soient très performants sur une représentation simple, puis enrichir progressivement vers des problèmes réels (temps, ressources, incertitude).

### 1.5 Formalisme STRIPS d'un problème de planification
Un problème de planification est un triplet $\langle O, I, B \rangle$ :
- **Fluent :** formule atomique de base (sans variable) qui représente un fait élémentaire vrai dans le monde (ex. `a`, `sur(A, B)`).
- **État $E$ :** ensemble fini de fluents vrais à un instant donné.
  - $I$ = **état initial** (ensemble fini de fluents).
  - $B$ = **but** (ensemble fini de fluents à rendre vrais simultanément).
- **Opérateur $o$ :** modèle d'action $\langle \text{Prec}(o), \text{Add}(o), \text{Del}(o) \rangle$.
- **Action $a$ :** instance de base d'un opérateur (toutes ses variables sont instanciées).
  - Notation d'examen : `A : a, b -> +c, -b` signifie $\text{Prec}(A)=\{a,b\}$, $\text{Add}(A)=\{c\}$, $\text{Del}(A)=\{b\}$.
- **Application d'une action $A$ sur un état $E$ :**
  - **Applicable** ssi $\text{Prec}(A) \subseteq E$.
  - **Nouvel état :** $E \uparrow A = (E \setminus \text{Del}(A)) \cup \text{Add}(A)$.
  - **Problème du décor (frame problem) :** en STRIPS, tout fluent qui n'est ni dans $\text{Add}$ ni dans $\text{Del}$ reste **inchangé**.
- **Plan séquentiel :** suite finie d'actions $P = \langle a_1, a_2, \dots, a_n \rangle$. C'est un plan-solution ssi $B \subseteq (I \triangleright P)$.

### 1.6 Complexité *(repère utile)*
- Existence d'un plan dans le cadre classique : **PSPACE-complet**.
- Existence d'un plan de taille bornée $k$ : **NP-complet**.

---

## 2. GRAPHPLAN — Le cœur de l'examen

### 2.1 Principe général
Au lieu d'explorer directement tous les états possibles, **GRAPHPLAN** [Blum & Furst, 1995] sépare le travail en **2 phases en boucle** :

1. **Expansion (construction du graphe de planification)** — *complexité polynomiale* : on construit le graphe niveau par niveau (actions puis fluents), en calculant les incompatibilités (**mutex**).
2. **Extraction (recherche arrière)** — *NP-difficile* : dès que tous les fluents du but apparaissent au niveau $i$ **et qu'aucune paire du but n'est mutex**, on cherche un plan en remontant du niveau $i$ au niveau $0$.
   - Si on trouve un plan → **Gagné !** (et il est **optimal en nombre de niveaux**).
   - Si on échoue → on mémorise les sous-buts impossibles (**NoGood**), puis on ajoute un niveau $i+1$ (sauf si le graphe s'est stabilisé → pas de solution).

### 2.2 Typologie des interactions entre deux actions $a_1$ et $a_2$
- **Interactions positives :**
  - *Effets multiples* : une action produit plusieurs fluents.
  - *Add / Add* : $\exists f \in \text{Add}(a_1) \cap \text{Add}(a_2)$.
  - *Add / Prec* : $\exists f \in \text{Add}(a_1) \cap \text{Prec}(a_2)$.
- **Interactions négatives (ce sont elles qui empêchent le parallélisme !)** :
  - **Effets antagonistes :** $\exists f \in \text{Add}(a_1) \cap \text{Del}(a_2)$ *(l'une ajoute ce que l'autre détruit)*.
  - **Interactions croisées :** $\exists f \in \text{Del}(a_2) \cap \text{Prec}(a_1)$ *(l'une détruit une précondition de l'autre)*.

### 2.3 Indépendance entre deux actions (`a1 # a2`)
Deux actions $a_1$ et $a_2$ sont **indépendantes** ($a_1 \# a_2$) ssi elles n'ont **aucune interaction négative**, c'est-à-dire :
$$\text{Del}(a_1) \cap (\text{Prec}(a_2) \cup \text{Add}(a_2)) = \emptyset \quad \text{et} \quad \text{Del}(a_2) \cap (\text{Prec}(a_1) \cup \text{Add}(a_1)) = \emptyset$$

> **Traduction simple :** Tu peux faire $a_1$ puis $a_2$, **OU** $a_2$ puis $a_1$, dans n'importe quel ordre : tu obtiens exactement le même résultat ! Un **plan d'ensembles d'actions** $P = \langle Q_1, Q_2, \dots, Q_n \rangle$ est donc composé d'ensembles d'actions indépendantes 2 à 2.

### 2.4 Les Noops (actions de persistance)
Pour garder un fluent $f$ vrai d'un niveau au suivant sans agir dessus, GRAPHPLAN ajoute pour chaque fluent $f$ présent au niveau $i-1$ une action fictive **$N_f$** (*No-op*) :
- $\text{Prec}(N_f) = \{f\}$, $\text{Add}(N_f) = \{f\}$, $\text{Del}(N_f) = \emptyset$.
- **Important :** $N_f$ est une action comme une autre ! Elle peut donc être **mutex** avec une action qui retire $f$ (ex. si $B$ a $-a$, alors $B$ et $N_a$ sont mutex structurellement !).

### 2.5 Construction du graphe niveau par niveau
- **Niveau 0 :** uniquement les fluents de l'état initial $I$ (aucun mutex).
- **Passage du niveau $i-1$ au niveau $i$ :**
  1. **Actions du niveau $i$ :** on ajoute tous les Noops des fluents du niveau $i-1$, et toute action $A$ telle que :
     - toutes ses préconditions sont présentes au niveau $i-1$, **ET**
     - **aucune paire de ses préconditions n'est mutex au niveau $i-1$** *(piège classique : si `Prec(C) = {b, c}` et que `b` et `c` sont mutex au niveau 1, alors `C` n'est PAS créée au niveau 2 !)*.
  2. **Mutex d'actions au niveau $i$ :** deux actions $a_1, a_2$ sont mutex au niveau $i$ ssi :
     - **Mutex structurel (permanent)** : $a_1$ et $a_2$ ne sont **pas indépendantes** (elles ont une interaction négative : effet antagoniste ou interaction croisée).
       - *Intérêt :* **n'a pas à être recalculé** aux niveaux suivants car il demeure vrai quel que soit le niveau !
     - **OU Mutex contextuel (temporaire)** : elles ont des **préconditions mutex** au niveau $i-1$ : $\exists (p, q) \in \text{Prec}(a_1) \times \text{Prec}(a_2)$ tels que $p$ et $q$ sont mutex au niveau $i-1$.
       - *Remarque :* peut disparaître aux niveaux suivants si les préconditions cessent d'être mutex.
  3. **Fluents du niveau $i$ :** tous les fluents ajoutés ($\text{Add}$) par au moins une action (ou Noop) du niveau $i$.
  4. **Mutex de fluents au niveau $i$ :** *(définition exacte demandée quasi chaque année !)*
     > Deux fluents $p$ et $q$ sont mutex au niveau $i$ **ssi il n'existe aucun couple d'actions non mutex au niveau $i$ qui les produise** (autrement dit : **tous** les couples $(a_1, a_2)$ tels que $p \in \text{Add}(a_1)$ et $q \in \text{Add}(a_2)$ sont mutex au niveau $i$).
     - *Note :* si une seule action $A$ ajoute à la fois $p$ et $q$ ($p, q \in \text{Add}(A)$), alors le couple $(A, A)$ n'est pas mutex → $p$ et $q$ ne sont **pas** mutex.
     - *Y a-t-il des mutex de fluents qui n'ont pas à être recalculés ?* Les mutex de fluents sont **tous contextuels** au départ (si deux fluents cessent d'être mutex au niveau $i$, ils ne le redeviendront jamais au niveau $i+1$ grâce aux Noops : dès que $p$ et $q$ ne sont plus mutex au niveau $i$, $N_p$ et $N_q$ ne sont plus mutex au niveau $i+1$, donc $p$ et $q$ ne sont plus mutex ! En revanche, un mutex de fluents présent au niveau $i$ doit être revérifié au niveau $i+1$ car de nouvelles actions peuvent apparaître et le faire disparaître).

### 2.6 Conventions graphiques de l'examen
- **Flèche pleine** fluent → action : précondition (`Prec`).
- **Flèche pleine** action → fluent : ajout (`Add`).
- **Flèche en pointillés / tirets** action ⇢ fluent : retrait (`Del`).
- **Arc courbe plein** entre deux actions : mutex d'actions.
- **Arc courbe en pointillés** entre deux fluents : mutex de fluents.

### 2.7 Extraction d'un plan & Heuristiques d'extraction
- **Quand démarre-t-on une extraction au niveau $i$ ?**
  - Si tous les fluents du but sont présents au niveau $i$ **et non mutex deux à deux** → on démarre une tentative d'extraction (recherche arrière du niveau $i$ vers $0$).
  - Si un fluent du but manque **ou si deux fluents du but sont mutex au niveau $i$** → on **ne démarre pas** d'extraction, on construit le niveau $i+1$ (sauf condition d'arrêt).
- **Heuristique `Noop-first` :** pour établir chaque sous-but $f$ au niveau $i$, on essaie d'abord son Noop $N_f$ (si compatible avec les actions déjà choisies à ce niveau), sinon les actions qui l'ajoutent (dans l'ordre de l'énoncé / alphabétique). Elle vise à minimiser le nombre d'actions, mais n'est pas la plus rapide.
- **Plans séquentiels associés :** on supprime les Noops, puis dans chaque niveau $Q_i$, les actions restantes sont **indépendantes** → on peut les ordonner dans **toutes les permutations possibles** !
  - Exemple : $\langle \{A, N_a\}, \{N_b, B\}, \{N_b, C, N_c\} \rangle \implies$ sans Noops : $\langle \{A\}, \{B\}, \{C\} \rangle \implies$ un seul plan séquentiel : $\langle A, B, C \rangle$.
  - Si un niveau contenait $\{A, B\}$ (deux vraies actions indépendantes), cela donnerait **deux** ordres possibles : $A, B$ et $B, A$.
- **Heuristique d'extraction la plus efficace pour GRAPHPLAN** *(question 5 de l'annale 22-23 !)* :
  - **`Noops-first, Level-based, NumberMutex`** :
    1. Pour choisir le prochain fluent (variable) : celui de **plus haut niveau d'apparition** (*level-based*), et en cas d'égalité celui qui a le **plus de mutex** (*number mutex*).
    2. Pour choisir l'action (valeur) qui l'établit : **Noops d'abord** (*noops-first*), puis les actions de **plus faible niveau d'apparition**, et en cas d'égalité celles qui ont le **moins de mutex**.

### 2.8 Condition d'arrêt en cas d'absence de solution *(très demandé !)*
GRAPHPLAN conclut qu'il **n'existe pas de solution** lorsque **deux niveaux successifs $i$ et $i+1$ du graphe sont identiques**.

> **À quelles conditions deux niveaux successifs sont-ils identiques ?** *(à savoir mot pour mot !)*
> Ssi ces deux niveaux comportent :
> 1. les **mêmes actions**,
> 2. les **mêmes fluents**,
> 3. les **mêmes mutex d'actions**,
> 4. les **mêmes mutex de fluents**,
> 5. **et les mêmes `NoGood`** (les ensembles de sous-buts mémorisés comme impossibles à atteindre à ce niveau).

*(Pourquoi les NoGood sont-ils indispensables ? Parce que même si le graphe (actions/fluents/mutex) s'est stabilisé, il peut exister un plan plus long utilisant des combinaisons de 3+ fluents impossibles à voir avec des mutex binaires ; tant que de nouveaux NoGood peuvent encore disparaître ou évoluer, il faut vérifier que les ensembles de NoGood sont eux aussi identiques !)*

---

## 3. LCGP & Relation d'autorisation

### 3.1 Le problème avec GRAPHPLAN
GRAPHPLAN exige l'**indépendance** ($a_1 \# a_2$) pour mettre deux actions au même niveau : elles doivent pouvoir s'exécuter dans les **deux sens** ($a_1$ puis $a_2$ **ET** $a_2$ puis $a_1$).
Or, parfois, **un seul sens fonctionne très bien !**
- Exemple du cours : `A : a -> +b` et `B : a -> +c, -a`.
  - Si on fait `B` puis `A` : `B` détruit `a`, donc `A` ne peut plus s'exécuter (échoue).
  - Si on fait `A` puis `B` : `A` utilise `a` et produit `b`, puis `B` utilise `a` et produit `c` (et retire `a`). **Ça marche parfaitement et ça produit tous les effets !**

### 3.2 Les 4 formules d'or *(TOMBENT SYSTÉMATIQUEMENT À L'EXAMEN !)*

1. **Relation d'autorisation ($A_1$ autorise $A_2$, notée $A_1 \prec A_2$ ou $A_1 < A_2$) :**
   $$A_1 < A_2 \iff \text{Prec}(A_2) \cap \text{Del}(A_1) = \emptyset \quad \text{et} \quad \text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$$
   > **Astuce mnémotechnique pour ne JAMAIS se tromper :**
   > On exécute **$A_1$ d'abord, puis $A_2$**. Pour que ça marche et qu'on garde tous les effets :
   > - $A_1$ (la 1re) ne doit pas **casser une précondition** de $A_2$ (la 2e) : $\text{Del}(A_1) \cap \text{Prec}(A_2) = \emptyset$.
   > - $A_2$ (la 2e) ne doit pas **effacer un ajout** de $A_1$ (la 1re) : $\text{Del}(A_2) \cap \text{Add}(A_1) = \emptyset$.

2. **Relation d'indépendance ($A_1 \# A_2$) en fonction de $<$ :**
   $$A_1 \# A_2 \iff (A_1 < A_2) \text{ et } (A_2 < A_1)$$

3. **Mutex d'action structurel dans GRAPHPLAN en fonction de $<$ :**
   $$\text{mutex}_{\text{GP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ ou } \neg(A_2 < A_1)$$
   *(Il suffit qu'un seul des deux sens bloque pour que GRAPHPLAN les déclare mutex !)*

4. **Mutex d'action structurel dans LCGP en fonction de $<$ :**
   $$\text{mutex}_{\text{LCGP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ et } \neg(A_2 < A_1)$$
   *(Dans LCGP, elles sont mutex seulement si **aucune** n'autorise l'autre ! Bien sûr, comme dans GRAPHPLAN, deux actions restent aussi mutex si elles ont des préconditions mutex au niveau précédent.)*

### 3.3 Conséquences dans LCGP [Cayrol, Régnier, Vidal, 2000]
- **Moins de mutex** → le graphe est plus compact et trouve une solution en **moins de niveaux** (sur l'exemple du cours `A, B, C` : **2 niveaux** au lieu de 3, plan `< {A, B}, {C} >` avec $A < B$, donnant le plan séquentiel `< A, B, C >`).
- **Condition supplémentaire à l'extraction :** dans GRAPHPLAN, il suffit qu'il n'y ait aucune paire mutex au sein d'un niveau. Dans **LCGP**, il faut en plus qu'il existe une **linéarisation autorisée** (un ordre total des actions du niveau sans cycle, ex. éviter un cycle $A_1 < A_2 < A_3 < A_1$ — vérifiable en temps polynomial).
- **Post-traitement :** l'algorithme **PRF** (polynomial) réordonne le plan autorisé pour obtenir un plan indépendant.
- **Compromis :** LCGP est optimal en nombre de **niveaux autorisés**, mais perd l'optimalité en nombre de **niveaux indépendants** (en pratique beaucoup plus rapide que GRAPHPLAN sur les domaines peu contraints).

---

## 4. GP-CSP & Codage CSP du graphe de planification

### 4.1 Principe général de GP-CSP [Do & Kambhampati, 2000] *(Q1 du Problème III)*
1. GP-CSP construit le graphe de planification **exactement comme GRAPHPLAN** jusqu'à obtenir tous les fluents du but non mutex (niveau $k$).
2. Ce graphe est ensuite **encodé en un problème CSP** (variables, domaines, contraintes) puis envoyé à un **solveur CSP**.
3. Si le solveur trouve une solution au CSP → on la **décode** pour obtenir un plan-solution.
4. S'il n'y a pas de solution au CSP → pas de plan de longueur $\le k$, on construit le niveau $k+1$ et on recommence.

*Objectif :* profiter automatiquement de toutes les techniques efficaces des solveurs CSP (filtrage, heuristiques, retour arrière intelligent), tout en consommant moins de mémoire que BLACKBOX (SAT).

### 4.2 Correspondance Graphe $\leftrightarrow$ CSP *(à savoir par cœur !)*

| Élément du CSP | Correspondance dans le graphe de planification |
|---|---|
| **Variables** | Les **fluents** du graphe (un nœud fluent par niveau), **SAUF** les fluents de l'état initial (car ils sont déjà vrais au niveau 0 : pas besoin de leur affecter une action pour les établir !). |
| **Valeurs (Domaines $D(f)$)** | Les **actions** (y compris les Noops) qui **produisent** (ajoutent) ce fluent $f$ à ce niveau... |
| **La valeur spéciale $\perp$** | On ajoute **$\perp$** dans le domaine de **toutes les variables SAUF celles qui représentent les fluents du but** ! |

> **Pourquoi ajoute-t-on $\perp$ ?** *(Question 5 de l'annale 22-23 !)*
> Affecter $\perp$ à une variable-fluent $f$ signifie que **ce fluent ne fait pas partie du plan-solution** (on n'a pas besoin de l'établir). Cela permet de passer d'un **CSP dynamique** (où seules certaines variables sont actives) à un **CSP classique** (où toutes les variables doivent recevoir une valeur). Les fluents du **but** ne peuvent pas prendre $\perp$ car ils **doivent** obligatoirement être établis !

*(Nuance vue dans le TD1 Ex 5 / annale 21-22 : dans certains énoncés de reconstruction de graphe, le fluent de l'état initial `f8` apparaît quand même comme variable avec `D(f8) = {Vrai, ⊥}` ou `{T}` pour uniformiser les contraintes d'actions du niveau 1. En question de cours, retiens bien : on ne prend pas en compte les fluents de l'état initial car ils sont déjà vrais.)*

### 4.3 Les 3 familles de contraintes du codage CSP

Soit $f, g$ des fluents d'un même niveau et $A_i, A_j$ des actions d'un même niveau :

1. **Contraintes « Fluents Mutex » :**
   Si deux fluents $f$ et $g$ sont mutex au même niveau, ils ne peuvent pas être tous les deux actifs (différents de $\perp$) en même temps :
   $$\neg\big((f \neq \perp) \land (g \neq \perp)\big)$$
   *(Ce qui revient à dire : si $f \neq \perp$, alors $g = \perp$.)*

2. **Contraintes « Actions Mutex » :**
   Si l'action $A_1$ (qui produit $f$) et l'action $A_2$ (qui produit $g$) sont mutex au même niveau, on ne peut pas choisir $A_1$ pour $f$ et $A_2$ pour $g$ en même temps :
   $$(f = A_1) \rightarrow (g \neq A_2)$$

3. **Contraintes d'« Activités » (ou « Contraintes d'Actions ») :**
   Si l'on choisit l'action $A$ pour établir le fluent $f$, alors **toutes les préconditions** $p_1, p_2, \dots, p_m$ de $A$ au niveau précédent doivent être actives (différentes de $\perp$) :
   $$(f = A) \rightarrow (p_1 \neq \perp) \land (p_2 \neq \perp) \land \dots \land (p_m \neq \perp)$$
   *(Note : pour les actions du niveau 1 dont les préconditions sont dans l'état initial, soit on n'écrit pas la contrainte si l'état initial est exclu des variables, soit on écrit `(f = A) -> (f_init ≠ ⊥)` si `f_init` est présent.)*

### 4.4 Méthode pour RECONSTRUIRE un graphe à partir d'un CSP *(TD1 Ex 5 / Annales 20-21 & 21-22)*
1. **Repérer le but** : les variables dont le domaine **ne contient pas $\perp$** (ex. `D(f1) = {A1}`) sont les **fluents du but** (dernier niveau, à droite).
2. **Repérer l'état initial** : les variables avec `D(f) = {Vrai, ⊥}` ou `{T}` (niveau 0, tout à gauche).
3. **Remonter niveau par niveau grâce aux Domaines et Contraintes d'Actions :**
   - `D(f) = {A2, A3, ⊥}` $\implies$ `A2` et `A3` ont une flèche vers `f` (elles produisent `f`).
   - `(f = A2) -> (p1 ≠ ⊥) ∧ (p2 ≠ ⊥)` $\implies$ `p1` et `p2` (au niveau précédent) ont une flèche vers `A2` (ce sont ses préconditions).
4. **Placer les mutex de fluents** : chaque `¬((f ≠ ⊥) ∧ (g ≠ ⊥))` donne un arc pointillé entre `f` et `g`.
5. **Placer les mutex d'actions** : chaque `(f = A2) -> (g ≠ A6)` donne un arc plein entre `A2` et `A6`. *(Pense aussi à vérifier au niveau 1 : si deux fluents `f4` et `f7` sont mutex et produits chacun par une unique action `A7` et `A10`, alors `A7` et `A10` sont forcément mutex !)*

---

## 5. Codage SAT du graphe de planification (BLACKBOX)

### 5.1 Principe général [Kautz & Selman, 1999]
Même philosophie que GP-CSP, mais au lieu d'un solveur CSP, on traduit le graphe de planification (à longueur fixée $k$) en une **base de clauses propositionnelles (SAT)** et on la donne à un **solveur SAT** :
- Chaque **fluent $f$ au niveau $i$** devient une variable booléenne $f_i$ (« $f$ est vrai au niveau $i$ »).
- Chaque **action $A$ (ou Noop $N_f$) au niveau $i$** devient une variable booléenne $A_i$ (« $A$ est exécutée au niveau $i$ »).
- Si le solveur SAT trouve un **modèle** → on le décode en un plan-solution.
- S'il n'y a pas de modèle (avec un solveur **complet**) → pas de plan de longueur $\le k$, on passe à $k+1$. *(Avec un solveur **incomplet**, on ne peut rien conclure.)*

### 5.2 Les 4 règles de codage [Kautz & Selman, 1999] *(À SAVOIR EXPLIQUER ET APPLIQUER !)*

| # | Formule du cours | Signification en français simple | Exemple (sur le graphe du cours) |
|---|---|---|---|
| **1** | $\left(\bigwedge_{n_f \in \text{NoeudsInit}(GP)} n_f\right) \land \left(\bigwedge_{n_f \in \text{NoeudsBut}(GP)} n_f\right)$ | **État initial et But :** tous les fluents de l'état initial sont vrais au niveau 0, et tous les fluents du but sont vrais au dernier niveau $k$. | $a_0 \land b_3 \land c_3 \land d_3$ |
| **2** | $\bigwedge_{(n_f, n_a) \in \text{ArcsPrec}(GP)} (n_a \Rightarrow n_f)$ | **Préconditions des actions :** si une action (ou un Noop) est exécutée au niveau $i$, alors chacune de ses préconditions doit être vraie au niveau $i-1$. | $A_1 \Rightarrow a_0$ ; $N_{a1} \Rightarrow a_0$ ; $B_1 \Rightarrow a_0$ ; $C_3 \Rightarrow b_2$ ; $C_3 \Rightarrow c_2$ |
| **3** | $\bigwedge_{n_f \in (\text{NoeudsF}(GP) \setminus \text{NoeudsInit}(GP))} \left(n_f \Rightarrow \bigvee_{(n_a, n_f) \in \text{ArcsAdd}(GP)} n_a\right)$ | **Établissement des fluents (hors état initial) :** si un fluent est vrai au niveau $i \ge 1$, alors **au moins une** des actions (ou Noop) du niveau $i$ qui l'ajoutent doit être exécutée. | $b_1 \Rightarrow A_1$ ; $b_2 \Rightarrow N_{b2} \lor A_2$ ; $c_2 \Rightarrow B_2 \lor N_{c2}$ |
| **4** | $\bigwedge_{\{n_a, n_b\} \in \text{MutexA}(GP)} (\neg n_a \lor \neg n_b)$ | **Exclusions mutuelles d'actions :** deux actions mutex au même niveau ne peuvent pas être exécutées en même temps. | $\neg A_1 \lor \neg B_1$ ; $\neg N_{a1} \lor \neg B_1$ ; $\neg N_{b2} \lor \neg N_{c2}$ ... |

> **Attention aux 3 pièges classiques en examen sur SAT :**
> 1. **Ne pas oublier les Noops !** Ils participent aux règles 2, 3 et 4 exactement comme les vraies actions (`Na1 -> a0`, `a1 -> Na1`, `¬Na1 ∨ ¬B1`).
> 2. **Dans la Règle 3**, on ne met **PAS** les fluents du niveau 0 ($\text{NoeudsF} \setminus \text{NoeudsInit}$).
> 3. **Dans la Règle 4**, on code **tous** les mutex d'actions (structurels **ET** contextuels), et **uniquement** les mutex d'actions (les mutex de fluents en découlent automatiquement via la règle 3 !). Vérifie bien chaque paire d'actions au niveau 2 pour n'en oublier aucune (y compris les mutex structurels qui reviennent au niveau 2 comme `¬A2 ∨ ¬B2` et `¬Na2 ∨ ¬B2` !).

---

## 6. Bonus rapide : STRIPS, ADL & PDDL (Séance 1)

*(Même si le mail cible surtout GRAPHPLAN/LCGP/GP-CSP/SAT, ces notions sont aux pages 51–58 de la Séance 1 et sont tombées au Problème V de 22-23 — 5 minutes pour être blindé !)*

- **STRIPS :** un opérateur a `<Prec, Add, Del>`, uniquement des conjonctions de littéraux positifs en préconditions, pas de conditions dans les effets.
- **ADL** *(Action Description Language)* : enrichit STRIPS avec un doublet `<Pre, Eff>` (ajouts = littéraux positifs, retraits = négatifs) et autorise : **effets conditionnels** ($\rightarrow$), **préconditions disjonctives** ($\lor$), **quantificateurs** ($\forall, \exists$), contraintes d'égalité ($\neq$).
- **PDDL** *(Planning Domain Description Language)* : langage standard de la communauté (compétitions IPC).
  - Un **domaine** (`:types`, `:predicates`, `:action` / `:durative-action`) + un **problème** (`:objects`, `:init`, `:goal`).
  - **Action durative (PDDL 2.1)** — exemple exact de la slide 58 (domaine *Satellite*) :
    ```lisp
    (:durative-action turn_to           ; Action avec durée : pivoter le satellite
      :parameters (?s - satellite       ; Paramètre typé : un satellite ?s
                   ?d-new - direction   ; Nouvelle direction ?d-new
                   ?d-prev - direction) ; Ancienne direction ?d-prev
      :duration (= ?duration (slew-time ?d-prev ?d-new)) ; Durée calculée par slew-time
      :condition (and (at start (pointing ?s ?d-prev))   ; Vrai AU DÉBUT : pointe vers ?d-prev
                      (over all (not (= ?d-new ?d-prev)))) ; Vrai PENDANT TOUTE L'ACTION : directions ≠
      :effect (and (at end (pointing ?s ?d_new))         ; À LA FIN : pointe vers ?d_new
                   (at start (not (pointing ?s ?d-prev))))) ; DÈS LE DÉBUT : ne pointe plus vers ?d-prev
    ```

---

## 7. Mémo Express « Par Cœur » (10 min avant l'examen)

1. **Cadre classique :** Monde = *fini, statique, observabilité totale*. Actions = *discrètes, instantanées, déterministes*.
2. **Planificateur :** *Sain* (ne produit que des solutions), *Complet* (trouve s'il en existe), *Systématique* (pas de doublons), *Optimal* (meilleur selon un critère).
3. **Action applicable :** $\text{Prec}(A) \subseteq E$ ; résultat $E \uparrow A = (E \setminus \text{Del}(A)) \cup \text{Add}(A)$.
4. **Mutex d'actions GRAPHPLAN :** non indépendantes (*structurel*, permanent) **OU** préconditions mutex au niveau précédent (*contextuel*, peut disparaître).
5. **Mutex de fluents :** aucun couple d'actions non mutex au niveau $i$ ne les produit.
6. **Arrêt de GRAPHPLAN (pas de solution) :** deux niveaux successifs identiques = mêmes **actions**, mêmes **fluents**, mêmes **mutex d'actions**, mêmes **mutex de fluents** et mêmes **NoGood**.
7. **Meilleure heuristique d'extraction :** `Noops-first, Level-based, NumberMutex`.
8. **Les 4 formules LCGP / GRAPHPLAN :**
   - $A_1 < A_2 \iff \text{Prec}(A_2) \cap \text{Del}(A_1) = \emptyset \text{ et } \text{Add}(A_1) \cap \text{Del}(A_2) = \emptyset$
   - $A_1 \# A_2 \iff (A_1 < A_2) \text{ et } (A_2 < A_1)$
   - $\text{mutex}_{\text{GP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ ou } \neg(A_2 < A_1)$
   - $\text{mutex}_{\text{LCGP}}(A_1, A_2) \iff \neg(A_1 < A_2) \text{ et } \neg(A_2 < A_1)$
9. **GP-CSP :** Variables = **fluents** (sauf état initial) · Valeurs = **actions** (+ $\perp$ partout sauf pour les fluents du **but**, pour passer d'un CSP dynamique à classique).
   - Fluents mutex : $\neg((f \neq \perp) \land (g \neq \perp))$
   - Actions mutex : $(f = A_1) \rightarrow (g \neq A_2)$
   - Activités : $(f = A) \rightarrow \bigwedge_{p \in \text{Prec}(A)} (p \neq \perp)$
10. **SAT (4 règles) :** (1) Init $\land$ But · (2) Action $\Rightarrow$ Préconditions · (3) Fluent (hors init) $\Rightarrow \bigvee$ Actions qui l'ajoutent · (4) $\neg a_1 \lor \neg a_2$ pour chaque mutex d'actions.
