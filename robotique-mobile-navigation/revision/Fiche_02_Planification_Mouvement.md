# Fiche Complète 02 — Planification de Mouvement (PRM, RRT, RRT\* & Champs de Potentiel)

> **Cours associés :** [MRN-04-prob-planning.pdf](./cours/MRN-04-prob-planning.pdf) & [05-RMN-art-pot-field.pdf](./cours/05-RMN-art-pot-field.pdf) (Marco Cognetti — M2 IAFA)  
> **Poids à l'examen :** **3 à 6 points / 20** (le recâblage RRT\* est tombé à **100 % des annales** : Jan 2024, Juin 2024, Jan 2025 !)  
> **Cahier d'exercices associé :** [Exercices_02_Planification_Mouvement.md](./Exercices_02_Planification_Mouvement.md)

---

## Table des matières
1. [L'idée de base : pourquoi la planification par échantillonnage ?](#1-lidée-de-base--pourquoi-la-planification-par-échantillonnage-)
2. [PRM (*Probabilistic Roadmap*) — Approche *Multi-Query*](#2-prm-probabilistic-roadmap--approche-multi-query)
3. [RRT (*Rapidly-exploring Random Tree*) & RRT Bidirectionnel — Approche *Single-Query*](#3-rrt-rapidly-exploring-random-tree--rrt-bidirectionnel)
4. [RRT\* — LE CŒUR DE L'EXAMEN (Choix du parent & Recâblage)](#4-rrt--le-cœur-de-lexamen-choix-du-parent--recâblage)
5. [Comparaison PRM vs RRT vs RRT\* & Complexités](#5-comparaison-prm-vs-rrt-vs-rrt--complexités)
6. [Champs de Potentiel Artificiels (*Artificial Potential Fields — APF*)](#6-champs-de-potentiel-artificiels-artificial-potential-fields--apf)
7. [Mémo express « Le Jour J »](#7-mémo-express--le-jour-j-)

---

## 1. L'idée de base : pourquoi la planification par échantillonnage ?

Dans la Fiche 01, les polynômes ne géraient pas les obstacles. Pour éviter les obstacles dans un vrai espace de configuration $\mathcal{C}$ (qui peut avoir 6, 7 ou 10 dimensions pour un bras ou un drone !), calculer explicitement la forme mathématique de tous les obstacles $\mathcal{C}_{obs}$ est **beaucoup trop coûteux** (c'est la **malédiction de la dimensionnalité** / *curse of dimensionality*).

### L'astuce du *Sampling-Based Planning* (planification par échantillonnage)
Au lieu de dessiner tout $\mathcal{C}_{obs}$, on **tire des points au hasard** dans $\mathcal{C}$ et on teste juste si chaque point (ou petit segment) touche un obstacle !

On a donc besoin de seulement **2 briques** ([MRN-04, p. 2](./cours/MRN-04-prob-planning.pdf)) :
1. **Des modèles géométriques** du robot et du monde.
2. **Un détecteur de collision (*Collision Detection Module*)** : une boîte noire à qui on donne une configuration $q$ et qui répond simplement *Oui (collision)* ou *Non (libre)*.

### Les 3 niveaux de complétude à connaître par cœur (slide 2)
- **Complet (*Complete*)** : pour n'importe quel problème, l'algorithme trouve une solution si elle existe, ou dit correctement qu'il n'en existe pas, en un **temps fini**.
- **Complet en résolution (*Resolution complete*)** : approche déterministe (ex : grille fine) qui échantillonne densément $\mathcal{C}$. Si une solution existe, elle la trouve ; sinon, l'algorithme tourne indéfiniment.
- **Probabilistiquement complet (*Probabilistically complete*)** : **c'est la propriété de PRM, RRT et RRT\*** ! Plus on tire de points aléatoires, plus la probabilité de trouver une solution (si elle existe) **converge vers $1$** ($100\,\%$). *(En revanche, s'il n'existe aucune solution, l'algorithme ne le sait pas et continue jusqu'à la limite d'itérations $k$).*

### Schéma général de recherche incrémentale (slide 3)
Tout algorithme par échantillonnage construit un graphe $\mathcal{G}(V, E)$ (sommets $V$ = configurations, arêtes $E$ = chemins locaux sans collision) en répétant :
1. **Initialisation** ($\mathcal{G}$ contient $q_0$, $q_{\text{goal}}$ ou d'autres points libres).
2. **VSM (*Vertex Selection Method*)** : choisir un sommet $q_{\text{cur}} \in V$ à étendre.
3. **LPM (*Local Planning Method*)** : essayer de relier $q_{\text{cur}}$ à $q_{\text{new}}$ par un chemin local sans collision $\tau_s : [0,1] \to \mathcal{C}_{free}$.
4. **Insertion** de l'arête (et du sommet $q_{\text{new}}$) dans $\mathcal{G}$.
5. **Test de solution** et répétition jusqu'au succès ou au nombre max d'itérations.

---

## 2. PRM (*Probabilistic Roadmap*) — Approche *Multi-Query*

*Tombé en Janvier 2024 (Question 2b et 2c — 2 pts) !*

### L'analogie pour comprendre en 10 secondes
Imagine que tu gères un robot de livraison dans un **entrepôt où les étagères ne bougent jamais** :
1. **Phase d'apprentissage (*Learning phase*, hors-ligne)** : tu tires plein de points libres au hasard dans tout l'entrepôt et tu relies les points proches s'il n'y a pas d'obstacle entre eux $\rightarrow$ tu construis une **carte routière (*roadmap*)**, un graphe $\mathcal{G}(V, E)$ réutilisable.
2. **Phase de requête (*Query phase*, en ligne)** : à chaque nouvelle mission *(aller de $q_{\text{start}}$ à $q_{\text{end}}$)*, tu relies simplement $q_{\text{start}}$ et $q_{\text{end}}$ aux nœuds les plus proches de la carte routière, et tu cherches le chemin dans le graphe (ex : Dijkstra / A\*).

> **Caractéristique clé :** PRM est **multi-requête (*multi-query*)** — on construit le graphe **une seule fois**, puis on peut lui poser des centaines de trajets différents très rapidement !

### Pseudocode officiel de construction (`BUILD_ROADMAP`, slide 12) — commenté ligne par ligne
```text
BUILD_ROADMAP:
1. G.init() ; i <- 0                                         // Graphe G vide + compteur de points valides i = 0
2. while i < N do                                            // Tant qu'on n'a pas placé N sommets libres
3.     if alpha(i) in C_free then                            // Si le point aléatoire alpha(i) n'est pas dans un mur
4.         G.add_vertex(alpha(i)) ; i <- i + 1               // On l'ajoute au graphe G et on incrémente i
5.         for each q in NEIGHBORHOOD(alpha(i), G) do        // Pour chaque voisin q proche de alpha(i) dans G
6.             if (not G.same_component(alpha(i), q))        // S'ils ne sont PAS déjà dans le même îlot connecté...
                  AND CONNECT(alpha(i), q) then              // ...ET que le chemin local (LPM) est sans collision
7.                 G.add_edge(alpha(i), q)                   // On ajoute l'arête (fusionne les deux îlots !)
```
> **À retenir sur ce pseudocode :**
> - **$\alpha(i)$** est le point tiré au hasard dans $\mathcal{C}$. S'il tombe dans un obstacle ($\notin \mathcal{C}_{free}$), il est ignoré et `i` n'augmente pas (on obtient bien $N$ sommets libres au final).
> - **`not G.same_component(alpha(i), q)`** vérifie que $\alpha(i)$ et $q$ ne sont pas déjà reliés entre eux (même indirectement) : cela évite de perdre du temps à tester des collisions pour créer des arêtes redondantes.
> - **Image de la *Query phase* (comme un réseau de métro) :** on branche $q_{\text{start}}$ et $q_{\text{end}}$ à leurs stations les plus proches sans collision, puis on cherche le chemin dans le graphe (Dijkstra / A\*).

### Détails du cours (slides 13–17)
- **4 façons de définir `NEIGHBORHOOD` (le voisinage) :**
  1. **Nearest $K$** : les $K$ points les plus proches (typiquement $K = 15$, choix par défaut).
  2. **Component $K$** : jusqu'à $K$ points les plus proches dans *chaque composante connexe* (typiquement $K = 1$).
  3. **Radius** : tous les points dans une boule de rayon $r$ (plafonné à $K = 20$).
  4. **Visibility (Visibilité)** : garde un graphe tout petit avec 2 types de sommets :
     - **Gardes (*Guards*, points noirs)** : un sommet $q$ qui ne peut voir **aucun autre garde** (si un point tiré ne voit aucun garde, il devient garde).
     - **Connecteurs (*Connectors*, points blancs)** : un sommet $q$ qui voit **au moins deux gardes de composantes connexes différentes** (il est ajouté avec ses arêtes pour les relier). Sinon (ne voit que des gardes d'une même composante), le point est **rejeté**. *(Inconvénient : on ne peut pas supprimer un ancien garde pour un meilleur garde plus tard).*
- **`CONNECT` (LPM)** : tente de relier $\alpha(i)$ à $q$ sans collision (ligne droite / plus court chemin, polynômes cubiques, etc.).
- **3 heuristiques pour améliorer la roadmap (passages étroits !) :**
  1. **Vertex enhancement** : tirer davantage autour des sommets difficiles à connecter selon $P(v) = \dfrac{n_f}{(n_t + 1)m}$ ($n_f$ = échecs, $n_t$ = tentatives).
  2. **Sampling on $\partial \mathcal{C}_{free}$** : échantillonner près de la frontière des obstacles (par dichotomie / *binary search*) au lieu de gaspiller des points dans les grands espaces vides.
  3. **Gaussian sampling** : tirer $q_1$ uniformément, puis $q_2$ selon une gaussienne centrée en $q_1$ ; **si l'un est dans $\mathcal{C}_{free}$ et l'autre dans $\mathcal{C}_{obs}$**, on garde celui qui est dans $\mathcal{C}_{free}$ (ce qui place automatiquement les points près des bords d'obstacles !).

### Avantages & inconvénients de PRM
- **Avantages :** Idéal pour les **environnements statiques** (les obstacles ne bougent pas) avec de **multiples requêtes** (*multi-query*) ; probabilistiquement complet.
- **Inconvénients :** **Sur-échantillonne** tout l'espace de configuration (même les zones inutiles) ; si un obstacle bouge, il faut recalculer / réparer toute la roadmap ; moins adapté aux problèmes *single-query* ou dynamiques.

---

## 3. RRT (*Rapidly-exploring Random Tree*) & RRT Bidirectionnel

### L'analogie pour comprendre en 10 secondes
Au lieu de cartographier toute la pièce à l'avance, **RRT fait pousser un arbre de branches depuis le point de départ $q_0$** jusqu'à toucher l'objectif $q_{\text{goal}}$ :
- **Nœud (*Node*)** = une configuration du robot.
- **Arête (*Edge*)** = un petit mouvement sans collision qui relie deux configurations.
- C'est une approche **mono-requête (*single-query*)** : on l'appelle pour **un seul** trajet.

### Comment fonctionne une itération de RRT ? (Pseudocode officiel, slide 64) — commenté ligne par ligne
```text
RRT:
1.  G.init(q_0)                                  // Arbre G initialisé avec la seule racine q_0 (départ)
2.  for i = 1 to k do                            // Au maximum k essais (évite une boucle infinie si pas de solution)
3.      q_rnd  <- RANDOM_CONFIGURATION()         // Tire un point cible au hasard dans C (attire l'arbre)
4.      q_near <- NEAREST(G, q_rnd)              // Trouve le nœud de l'arbre le plus proche de q_rnd (distance)
5.      q_new  <- EXPAND(q_near, q_rnd, eps)     // Avance d'un petit pas fixe eps depuis q_near vers q_rnd
6.      if COLLISION_FREE(q_near, q_new) then    // Vérifie si le segment [q_near, q_new] évite les obstacles
7.          G.add_vertex(q_new)                  // Si libre : ajoute le sommet q_new...
8.          G.add_edge(q_near, q_new)            // ...et l'arête le reliant à son parent q_near
9.          if STOPPING_CONDITION(q_new, q_goal) then // Si q_new est assez proche du but q_goal
10.             return SUCCESS                   // Succès : on remonte de parent en parent jusqu'à q_0 !
11. return FAILURE                               // Échec si les k essais sont épuisés sans atteindre le but
```
> **À retenir sur ce pseudocode :**
> - **Pourquoi un petit pas $\epsilon$ (`EXPAND`) ?** Parce que $q_{\text{rnd}}$ peut tomber très loin ou derrière un mur : avancer par petits pas permet à l'arbre de contourner les obstacles progressivement.
> - **Si `COLLISION_FREE` est faux :** $q_{\text{new}}$ est simplement jeté et on passe à l'itération suivante (`i + 1`).
> - **Pourquoi `STOPPING_CONDITION` (et pas `q_new == q_goal`) ?** En espace continu, tomber exactement au millimètre près sur $q_{\text{goal}}$ a une probabilité nulle ; on s'arrête donc dès qu'on entre dans une petite zone de tolérance autour de $q_{\text{goal}}$.
> - **Pourquoi une limite `k` et `return FAILURE` ?** RRT est seulement *probabilistiquement complet* : s'il n'existe aucune solution, il ne peut pas le prouver et tournerait indéfiniment sans ce budget `k`.

### Avantages & inconvénients de RRT (slides 4 & 72)
- **Avantages :** Probabilistiquement complet ; planificateur très **général** (marche pour robots à roues, bras, drones, hautes dimensions) ; **robuste aux changements d'obstacles** car il ne dépend pas d'une carte pré-calculée.
- **Inconvénients :** **Repart de zéro** à chaque nouvel appel (*single-query*) ; plus complexe que des polynômes simples ; **le chemin trouvé n'est PAS optimal** (souvent très long et en zigzag !).

### Variante : RRT Bidirectionnel (slides 73–83)
- **Idée :** Faire pousser **deux arbres simultanément** — $\mathcal{G}_a$ depuis le départ $q_0$ et $\mathcal{G}_b$ depuis l'arrivée $q_{\text{goal}}$ — pour qu'ils se rencontrent au milieu beaucoup plus vite !

```text
BIDIRECTIONAL_RRT:
1.  G_a.init(q_0), G_b.init(q_goal), CONN <- FALSE          // 2 arbres (départ et but), pas encore connectés
2.  for i = 1 to k do
3.      q_rnd  <- RANDOM_CONFIGURATION()                    // Tirer un point aléatoire
4.      q_near <- NEAREST(G_a, q_rnd)                       // --- Extension standard de l'arbre G_a ---
5.      q_new  <- EXPAND(q_near, q_rnd, eps)
6.      if COLLISION_FREE(q_near, q_new) then
7.          G_a.add_vertex(q_new), G_a.add_edge(q_near, q_new)
8.          if CONNECT(q_new, G_b) then CONN <- TRUE        // Tente de relier q_new directement à G_b
9.          if STOPPING_CONDITION(q_new, q_goal) AND CONN then return SUCCESS
10.         q'_near <- NEAREST(G_b, q_new)                  // --- Extension de G_b vers q_new (vers G_a) ---
11.         q'_new  <- EXPAND(q'_near, q_new, eps)
12.         if COLLISION_FREE(q'_near, q'_new) then
13.             G_b.add_vertex(q'_new), G_b.add_edge(q'_near, q'_new)
14.             if CONNECT(q'_new, G_a) then CONN <- TRUE   // Tente de relier q'_new directement à G_a
15.             if STOPPING_CONDITION(q'_new, q_goal) AND CONN then return SUCCESS
16.     if |G_b| > |G_a| then SWAP(G_a, G_b)                // Échange les 2 arbres pour équilibrer leurs tailles
17. return FAILURE

CONNECT(q, G):                                              // Tente de relier un point q directement à l'arbre G
1.  q_near <- NEAREST(G, q)                                 // Nœud de G le plus proche de q
2.  q_new  <- EXPAND(q_near, q, eps = DISTANCE(q, q_near))  // Avance sur TOUTE la distance jusqu'à q
3.  if q_new == q then return TRUE                          // Succès si on atteint q sans collision
4.  else return FALSE                                       // Échec sinon (obstacle sur le chemin)
```

---

## 4. RRT\* — LE CŒUR DE L'EXAMEN (Choix du parent & Recâblage)

*Tombé à **100 % des examens** : Janvier 2024 (6 pts), Juin 2024 (4 pts), Janvier 2025 (3 pts) !*

### Qu'est-ce que RRT\* ? (Question d'examen type !)
**RRT\*** est la **version optimisée de RRT** : en plus de trouver un chemin sans collision, il cherche à **minimiser une fonction de coût `COST()`** (par exemple la longueur totale du trajet).
- Il est **probabilistiquement complet** ET **asymptotiquement optimal** (plus on ajoute de nœuds, plus le chemin converge vers le chemin le plus court et le plus lisse !).
- **Utilisation en robotique :** planification de mouvement globale optimale (hors-ligne) dans des espaces de configuration complexes et de haute dimension (bras manipulateurs, drones, robots mobiles).

### Les 2 différences clés entre RRT et RRT\* (slides 85–106)
Quand un nouveau nœud $q_{\text{new}}$ libre de collision est généré, RRT\* cherche d'abord ses $N_{\text{near}}$ voisins dans un cercle autour de $q_{\text{new}}$ (`Q_near <- NEAR(G, q_new, N_near)`), puis effectue **2 étapes d'optimisation** :

1. **Choix du meilleur parent (`CHOOSE_PARENT`, slide 93) — *Cost-to-reach* :**
   Au lieu de brancher bêtement $q_{\text{new}}$ sur $q_{\text{nearest}}$, on teste tous les voisins $q_{\text{near}} \in Q_{\text{near}}$ et on choisit le parent $q_{\min}$ (sans collision) qui donne le **plus petit coût total depuis la racine $q_0$** :
   $$\text{COST}(q_{\text{near}}) + c(q_{\text{near}}, q_{\text{new}})$$
2. **Recâblage de l'arbre (`REWIRE_TREE`, slide 100) — *Rewiring* :**
   Une fois $q_{\text{new}}$ branché dans l'arbre, on regarde l'**inverse** : est-ce que certains voisins $q_{\text{near}} \in Q_{\text{near}}$ auraient un **coût plus faible en passant par $q_{\text{new}}$** plutôt que par leur parent actuel ?
   - Si oui (et sans collision), on **coupe** leur ancien lien avec leur ancien parent et on les **rebranche** sur $q_{\text{new}}$ ! Cela rend le chemin plus court et plus lisse.

### 1) Pseudocode principal de `RRT*` (slide 86) — commenté ligne par ligne
```text
RRT*:
1.  G.init(q_0)                                             // Racine q_0 (COST(q_0) = 0)
2.  for i = 1 to k do
3.      q_rnd     <- RANDOM_CONFIGURATION()                 // --- Lignes 3 à 7 : comme RRT standard ---
4.      q_nearest <- NEAREST(G, q_rnd)                      // Nœud de l'arbre le plus proche de q_rnd
5.      q_new     <- EXPAND(q_nearest, q_rnd, eps)          // Avance d'un pas eps vers q_rnd
6.      if COLLISION_FREE(q_nearest, q_new) then
7.          G.add_vertex(q_new)                             // Ajoute le sommet q_new (pas encore l'arête !)
8.          Q_near <- NEAR(G, q_new, N_near)                // --- Lignes 8 à 11 : optimisation RRT* ---
                                                            // Trouve les N_near voisins proches autour de q_new
9.          q_min  <- CHOOSE_PARENT(G, q_new, q_nearest, Q_near, N_near) // Meilleur parent pour q_new
10.         G.add_edge(q_min, q_new)                        // Relie q_new à son meilleur parent q_min
11.         G <- REWIRE_TREE(G, q_new, Q_near)              // Recâble les voisins s'il est moins cher de passer par q_new
12.         if STOPPING_CONDITION(q_new, q_goal) then
13.             return SUCCESS
14. return FAILURE
```

### 2) Pseudocode de `CHOOSE_PARENT` (slide 93) — commenté ligne par ligne
*(Cherche le meilleur parent $q_{\min} \in Q_{\text{near}}$ pour brancher le **nouveau nœud $q_{\text{new}}$**)*
```text
(q_min, c_min) <- CHOOSE_PARENT(G, q_new, q_nearest, Q_near, N_near)
1.  q_min <- q_nearest                                      // Par défaut, le meilleur parent est q_nearest
2.  c_min <- COST(q_nearest) + c(q_nearest, q_new)          // Coût total pour atteindre q_new via q_nearest
3.  for q_near in Q_near do                                 // On teste tous les autres voisins dans le cercle
4.      c_near <- COST(q_near) + c(q_near, q_new)           // Coût total si on passait par q_near
5.      if COLLISION_FREE(q_near, q_new) AND c_near < c_min then // Si libre ET strictement moins cher :
6.          q_min <- q_near ; c_min <- c_near               // On met à jour le meilleur parent et le coût min
7.  return (q_min, c_min)                                   // Renvoie le parent optimal de q_new
```

### 3) Pseudocode officiel de `REWIRE_TREE` (slide 100 — À CONNAÎTRE PAR CŒUR, tombe à CHAQUE exam !)
*(À l'inverse de `CHOOSE_PARENT`, on vérifie si les **voisins $q_{\text{near}}$** gagnent à prendre $q_{\text{new}}$ comme nouveau parent !)*
```text
G <- REWIRE_TREE(G, q_new, Q_near)
1.  for q_near in Q_near do                                 // Pour chaque voisin q_near dans le cercle rouge
2.      c_new <- COST(q_new) + c(q_new, q_near)             // Coût candidat pour atteindre q_near en passant par q_new
3.      if COLLISION_FREE(q_new, q_near) AND c_new < COST(q_near) then // Si libre ET moins cher que son coût actuel :
4.          q_parent <- PARENT(q_near)                      // Récupère l'ancien parent de q_near
5.          G.remove_edge(q_parent, q_near)                 // Coupe l'ancienne arête (q_parent -> q_near)
6.          G.add_edge(q_new, q_near)                       // Crée la nouvelle arête (q_new -> q_near)
7.          PARENT(q_near) <- q_new                         // Met à jour le parent de q_near
8.          COST(q_near) <- c_new                           // Met à jour le coût de q_near
9.          PROPAGATE_COST_FROM(q_near)                     // Propage la baisse de coût à tous les enfants de q_near !
10. return G                                                // Renvoie l'arbre recâblé
```
> **Différence mnémotechnique entre `CHOOSE_PARENT` et `REWIRE_TREE` :**
> - `CHOOSE_PARENT` = **voisin $\longrightarrow q_{\text{new}}$** *(qui est le meilleur parent **pour** $q_{\text{new}}$ ?)*
> - `REWIRE_TREE` = **$q_{\text{new}} \longrightarrow$ voisin** *(est-ce que $q_{\text{new}}$ est un meilleur parent **pour** un voisin ?)*
> - Et ne jamais oublier la ligne 9 (`PROPAGATE_COST_FROM(q_near)`) qui met à jour tous les descendants d'un nœud recâblé !

---

### Méthode infaillible en 4 étapes pour l'exercice pratique de Recâblage (2 pts gratuits !)

1. **Étape 1 — Calculer le coût initial de chaque nœud** depuis la racine $q_0$ ($\text{COST}(q_0) = 0$) en additionnant les poids des arêtes le long du chemin depuis $q_0$, **y compris $\text{COST}(q_{\text{new}})$**.
2. **Étape 2 — Lister les nœuds dans le cercle rouge ($Q_{\text{near}}$)** *(sans inclure $q_{\text{new}}$ lui-même, ni son parent qui ne peut jamais être amélioré en repassant par son propre enfant !)*.
3. **Étape 3 — Pour CHAQUE nœud $q_i \in Q_{\text{near}}$**, calculer le coût candidat :
   $$c_{\text{new}} = \text{COST}(q_{\text{new}}) + c(q_{\text{new}}, q_i)$$
   - Comparer avec son coût actuel $\text{COST}(q_i)$ :
     - Si **$c_{\text{new}} < \text{COST}(q_i)$** $\implies$ **RECÂBLAGE !** On supprime l'ancienne arête $(\text{PARENT}(q_i), q_i)$, on ajoute $(q_{\text{new}}, q_i)$, on met à jour $\text{COST}(q_i) = c_{\text{new}}$ et on propage à ses enfants éventuels.
     - Si **$c_{\text{new}} \ge \text{COST}(q_i)$** $\implies$ **AUCUN CHANGEMENT.**
4. **Étape 4 — Redessiner proprement le nouvel arbre final** avec les nouveaux coûts !

---

### Exemple 1 (corrigé) — Exemple officiel du cours ([MRN-04, slides 108–109](./cours/MRN-04-prob-planning.pdf))

**Arbre initial :**
```text
        1        3        2
  q0 ------ q1 ----- q2 ----- q_new       (cercle rouge autour de q_new :
   \                            : : :      contient q4, q5, q6)
  1 \                         9 : : : 1    Arêtes candidates en pointillés :
     \      1          8       :  :2  :    - (q_new, q4) = 9
      q3 ------ q4 ---------- q6  :        - (q_new, q5) = 2
        \                         :        - (q_new, q6) = 1
       3 \------ q5 --------------'
```
1. **Coûts initiaux depuis $q_0 = 0$ :**
   - $\text{COST}(q_1) = 1$, $\text{COST}(q_2) = 1 + 3 = 4$, **$\text{COST}(q_{\text{new}}) = 4 + 2 = 6$**.
   - $\text{COST}(q_3) = 1$, $\text{COST}(q_4) = 1 + 1 = 2$, $\text{COST}(q_6) = 2 + 8 = 10$, $\text{COST}(q_5) = 1 + 3 = 4$.
2. **Test de chaque nœud dans le cercle rouge $Q_{\text{near}} = \{q_4, q_5, q_6\}$ :**
   - **$q_4$ :** $c_{\text{new}} = 6 + 9 = 15$. Or $\text{COST}(q_4) = 2$. Comme $15 \not< 2$ $\rightarrow$ **pas de recâblage**.
   - **$q_5$ :** $c_{\text{new}} = 6 + 2 = 8$. Or $\text{COST}(q_5) = 4$. Comme $8 \not< 4$ $\rightarrow$ **pas de recâblage**.
   - **$q_6$ :** $c_{\text{new}} = 6 + 1 = 7$. Or $\text{COST}(q_6) = 10$. Comme **$7 < 10$** $\rightarrow$ **RECÂBLAGE de $q_6$ !**
     - Supprimer $(q_4, q_6)$, ajouter $(q_{\text{new}}, q_6)$, $\text{PARENT}(q_6) \leftarrow q_{\text{new}}$, $\text{COST}(q_6) = 7$.

---

### Exemple 2 (corrigé) — Annale Janvier 2024, Fig. 1(a) ([2401, p. 2](./annale/2401-mobRobNavExam_fr_text.pdf))

**Arbre initial :**
- Branche haute : $q_0 \xrightarrow{2} q_1 \xrightarrow{1} q_3 \xrightarrow{4} q_{\text{new}}$
- Branche basse : $q_0 \xrightarrow{1} q_2 \xrightarrow{7} q_5$ et $q_2 \xrightarrow{1} q_4$
- Cercle rouge $Q_{\text{near}} = \{q_5, q_4\}$ avec $c(q_{\text{new}}, q_5) = 0{,}5$ et $c(q_{\text{new}}, q_4) = 7$.

1. **Coûts initiaux :**
   - $\text{COST}(q_1) = 2$, $\text{COST}(q_3) = 3$, **$\text{COST}(q_{\text{new}}) = 3 + 4 = 7$**.
   - $\text{COST}(q_2) = 1$, $\text{COST}(q_5) = 1 + 7 = 8$, $\text{COST}(q_4) = 1 + 1 = 2$.
2. **Test des voisins dans le cercle rouge :**
   - **$q_5$ :** $c_{\text{new}} = \text{COST}(q_{\text{new}}) + c(q_{\text{new}}, q_5) = 7 + 0{,}5 = \mathbf{7{,}5} < \text{COST}(q_5) = 8$ $\implies$ **RECÂBLAGE !**
     - On supprime $(q_2, q_5)$, on ajoute $(q_{\text{new}}, q_5)$ de coût $0{,}5$, $\text{PARENT}(q_5) \leftarrow q_{\text{new}}$, $\text{COST}(q_5) = 7{,}5$.
   - **$q_4$ :** $c_{\text{new}} = 7 + 7 = 14 \not< \text{COST}(q_4) = 2$ $\implies$ **pas de recâblage** (on conserve $(q_2, q_4)$).

---

### Exemple 3 (corrigé) — Annale Janvier 2025, Fig. 3(a) ([2501, p. 4](./annale/2501-mobRobNavExam-fr-red-text.pdf))

**Arbre initial :**
- Branche haute : $q_0 \xrightarrow{1} q_1 \xrightarrow{2} q_3 \xrightarrow{3} q_{\text{new}}$
- Branche basse : $q_0 \xrightarrow{1} q_2 \xrightarrow{3} q_{\text{inter}}$ *(nœud intermédiaire non étiqueté)*, puis $q_{\text{inter}} \xrightarrow{1} q_5$ et $q_{\text{inter}} \xrightarrow{4} q_4$.
- Cercle rouge $Q_{\text{near}} = \{q_5, q_4\}$ avec $c(q_{\text{new}}, q_5) = 0{,}5$ et $c(q_{\text{new}}, q_4) = 1$.

1. **Coûts initiaux :**
   - $\text{COST}(q_1) = 1$, $\text{COST}(q_3) = 3$, **$\text{COST}(q_{\text{new}}) = 3 + 3 = 6$**.
   - $\text{COST}(q_2) = 1$, $\text{COST}(q_{\text{inter}}) = 1 + 3 = 4$, $\text{COST}(q_5) = 4 + 1 = 5$, $\text{COST}(q_4) = 4 + 4 = 8$.
2. **Test des voisins dans le cercle rouge :**
   - **$q_5$ :** $c_{\text{new}} = 6 + 0{,}5 = 6{,}5 \not< \text{COST}(q_5) = 5$ $\implies$ **pas de recâblage**.
   - **$q_4$ :** $c_{\text{new}} = 6 + 1 = \mathbf{7} < \text{COST}(q_4) = 8$ $\implies$ **RECÂBLAGE de $q_4$ !**
     - On supprime $(q_{\text{inter}}, q_4)$, on ajoute $(q_{\text{new}}, q_4)$ de coût $1$, $\text{PARENT}(q_4) \leftarrow q_{\text{new}}$, $\text{COST}(q_4) = 7$.

---

## 5. Comparaison PRM vs RRT vs RRT\* & Complexités

### Tableau comparatif PRM vs RRT\* *(tombé en Janvier 2024 Q2c !)*

| Critère | **PRM** (*Probabilistic Roadmap*) | **RRT** | **RRT\*** |
| :--- | :--- | :--- | :--- |
| **Type de requête** | **Multi-query** (1 construction, plein de trajets) | **Single-query** (repart de zéro à chaque appel) | **Single-query** (repart de zéro à chaque appel) |
| **Structure** | Graphe (peut avoir des cycles et plusieurs composantes) | Arbre enraciné en $q_0$ | Arbre enraciné en $q_0$ (recâblé) |
| **Environnement dynamique (obstacles qui bougent)** | **Mauvais** (il faut reconstruire la carte) | **Bon** (robuste aux changements) | **Bon** (robuste aux changements) |
| **Efficacité pour 1 seul trajet** | Gaspille du temps (**sur-échantillonne** tout l'espace) | Rapide, explore vite vers le but | Rapide et améliore la qualité du chemin |
| **Complétude** | Probabilistiquement complet | Probabilistiquement complet | Probabilistiquement complet |
| **Optimalité du chemin** | Non garanti (dépend de la densité de la carte) | **Non optimal** (chemins en zigzag) | **Asymptotiquement optimal** (chemins courts et lisses) |

### Tableau des complexités ([MRN-04, slides 110–111](./cours/MRN-04-prob-planning.pdf))
Pour $n$ nœuds dans l'arbre / la roadmap :

| Algorithme | Complexité temps (construction / *processing*) | Complexité temps (requête / *query*) | Complexité mémoire (*space*) |
| :--- | :---: | :---: | :---: |
| **PRM** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ |
| **RRT** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ |
| **RRT\*** | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ |

*(Pourquoi la complexité mémoire de RRT est $\mathcal{O}(n)$ ? Un arbre à $n$ sommets possède exactement $n - 1$ arêtes $\implies n + (n - 1) = 2n - 1 = \mathcal{O}(n)$ !)*

---

## 6. Champs de Potentiel Artificiels (*Artificial Potential Fields — APF*)

*Source : [05-RMN-art-pot-field.pdf](./cours/05-RMN-art-pot-field.pdf) — Tombé en Juin 2024 (Question 3c) !*

### A. L'intuition physique (la bille sur une surface en relief)
Parfois un robot doit réagir **en temps réel (*online*)** avec seulement ses capteurs embarqués (sans carte complète à l'avance).
L'idée des **Champs de Potentiel Artificiels** : imaginer le robot comme une **bille** posée sur une surface :
- Le but $q_{\text{goal}}$ crée un **creux (potentiel attractif $U_a$)** qui attire la bille vers lui.
- Chaque obstacle $\mathcal{C}_{obs,i}$ crée une **montagne (potentiel répulsif $U_{r,i}$)** qui repousse la bille.
- On additionne tout : **$U_t(q) = U_a(q) + U_r(q)$**, et la bille suit la **pente la plus raide vers le bas** (l'opposé du gradient) :
  $$f_t(q) = -\nabla U_t(q) = f_a(q) + \sum_{i=1}^{p} f_{r,i}(q)$$

### B. Potentiel attractif $U_a(q)$ (slides 4–7)
On note l'erreur $e(q) = q_{\text{goal}} - q$ :
1. **Paraboloïdal :** $U_{a1}(q) = \dfrac{1}{2} k_a \|e(q)\|^2 \implies f_{a1}(q) = -\nabla U_{a1}(q) = k_a e(q)$ *(force proportionnelle à la distance : très doux près du but, mais devient énorme très loin !)*.
2. **Conique :** $U_{a2}(q) = k_b \|e(q)\| \implies f_{a2}(q) = -\nabla U_{a2}(q) = k_b \dfrac{e(q)}{\|e(q)\|}$ *(force de norme constante $k_b$ : maîtrisée loin du but, mais discontinue au but !)*.
3. **Solution combinée (le meilleur des deux mondes !)** : **conique loin** ($\|e(q)\| > \delta$) et **paraboloïdal près** ($\|e(q)\| \le \delta$) :
   $$f_a(q) = \begin{cases} k_a e(q) & \text{si } \|e(q)\| \le \delta \\ k_b \dfrac{e(q)}{\|e(q)\|} & \text{si } \|e(q)\| > \delta \end{cases}$$
   **Condition de continuité de la force à $\|e(q)\| = \delta$ :** $k_a e = k_b \frac{e}{\delta} \implies \boxed{k_b = \delta\,k_a}$.

### C. Potentiel répulsif $U_{r,i}(q)$ (slides 8–12)
**Hypothèse :** $\mathcal{C}_{obs}$ est décomposé en composantes **convexes** $\mathcal{C}_{obs,i}$ (garantit la continuité de la force).
On note $\mu_i(q) = \min_{q' \in \mathcal{C}_{obs,i}} \|q - q'\|$ la **distance minimale (*clearance*)** à l'obstacle $i$, et $\mu_{0,i}$ son **rayon d'influence** (au-delà, l'obstacle n'agit plus) :
$$U_{r,i}(q) = \begin{cases} \dfrac{k_{r,i}}{\gamma}\left(\dfrac{1}{\mu_i(q)} - \dfrac{1}{\mu_{0,i}}\right)^\gamma & \text{si } \mu_i(q) \le \mu_{0,i} \\ 0 & \text{si } \mu_i(q) > \mu_{0,i} \end{cases} \qquad (\gamma \in \{2, 3, \dots\})$$
Force répulsive résultante (orthogonale aux courbes équipotentielles, pointe **à l'opposé** de l'obstacle, tend vers $+\infty$ sur le bord de l'obstacle) :
$$f_{r,i}(q) = -\nabla U_{r,i}(q) = \begin{cases} \dfrac{k_{r,i}}{\mu_i^2(q)}\left(\dfrac{1}{\mu_i(q)} - \dfrac{1}{\mu_{0,i}}\right)^{\gamma - 1} \nabla \mu_i(q) & \text{si } \mu_i(q) \le \mu_{0,i} \\ 0 & \text{si } \mu_i(q) > \mu_{0,i} \end{cases}$$

### D. Comment commander le robot avec $f_t(q)$ ? (slides 14–16)
3 stratégies possibles :
1. **Forces / couples généralisés :** $\tau = f_t(q)$ *(mouvements plus doux, besoin d'amortissement pour stabiliser)*.
2. **Accélérations :** $\ddot{q} = f_t(q)$ *(intermédiaire, besoin d'amortissement)*.
3. **Vitesses :** $\dot{q} = f_t(q)$ *(**la plus populaire !** Plus rapide, seule à garantir la stabilité asymptotique sans amortissement, donne en discret l'algorithme de descente de gradient : **$q_{k+1} = q_k + T\,f_t(q_k)$**)*.

**Application aux robots à roues (non-holonomes, ex : unicycle, slides 23–25) :**
Un robot à roues ($\dot{q} = G(q) u$, avec $q = [x, y, \theta]^T$ et $u = [v, \omega]^T$) ne peut pas glisser sur le côté ! On ne peut donc pas imposer directement $\dot{q} = f_t$. On utilise la **pseudo-inverse** $G^\#(q) = (G^T G)^{-1} G^T$ :
$$u = G^\#(q) f_t \implies \boxed{v = f_{t,x}\cos\theta + f_{t,y}\sin\theta, \qquad \omega = f_{t,\theta}}$$
*(La vitesse linéaire $v$ est simplement la projection orthogonale de la force cartésienne $(f_{t,x}, f_{t,y})$ sur l'axe avant du robot !)*

### E. Le problème majeur : les Minima Locaux & ses 2 solutions (slides 18–22)
- **Le problème :** Il existe souvent des points $q_m \neq q_{\text{goal}}$ (ex : juste derrière un mur en U, ou aligné face à un obstacle) où la force attractive et la force répulsive s'annulent : **$f_t(q_m) = -\nabla U_t(q_m) = 0$**. Le robot reste **coincé** !
- **Conséquence fondamentale :** Les champs de potentiel artificiels **ne sont PAS complets** (ce sont des planificateurs **locaux**, pas globaux !).
- **Solution 1 — Fonctions de navigation (*Navigation functions* / *Wavefront expansion*, slide 19) :**
  - On découpe $\mathcal{C}_{free}$ en une **grille** : on met `0` sur le but, `1` sur les cases voisines, `2` sur les suivantes, etc., en contournant les obstacles. Ensuite, descendre les nombres garantit d'arriver au `0` **sans aucun minimum local** !
  - *Limite :* nécessite une **connaissance complète de l'environnement** $\implies$ uniquement **hors-ligne (*offline*)**.
- **Solution 2 — Champs Vortex (*Vortex fields*, slides 20–22) :**
  - Remplace la force répulsive (normale à l'obstacle) par une force **tangente** qui fait **contourner** l'obstacle (sens horaire CW ou anti-horaire CCW choisi au point d'entrée) :
    $$f_v = \pm \begin{pmatrix} \dfrac{\partial U_{r,i}}{\partial y} \\[6pt] -\dfrac{\partial U_{r,i}}{\partial x} \end{pmatrix}$$
  - *Avantage :* pas besoin de carte complète $\implies$ utilisable **en ligne (*online*)** ! *(Une relaxation du vortex est nécessaire pour éviter de tourner en rond autour de l'obstacle).*

---

### F. Comparaison APF vs RRT\* *(Tombé en Juin 2024, Question 3c !)*

| Critère | **Champs de Potentiel Artificiels (APF)** | **RRT\*** |
| :--- | :--- | :--- |
| **Type de planificateur** | **Local et réactif (*online*)** | **Global (*offline* en général)** |
| **Vitesse & simplicité** | **Très rapide** en temps réel et **facile à implémenter** ; réagit aux obstacles détectés en direct par les capteurs | Plus lent (vérifications de collision coûteuses) et plus complexe à coder |
| **Complétude** | **NON complet** (peut rester bloqué dans des **minima locaux**) | **Probabilistiquement complet** (évite les minima locaux) |
| **Optimalité** | Aucune garantie d'optimalité | **Asymptotiquement optimal** (minimise un coût `COST()`) |
| **Usage typique** | Évitement d'obstacles réactif en ligne (robot dans une foule) | Calcul d'un trajet global optimal dans un environnement encombré |

---

## 7. Mémo express « Le Jour J »

- **Complétude :** PRM, RRT et RRT\* sont **probabilistiquement complets**. RRT\* est en plus **asymptotiquement optimal**. APF est **non complet** (minima locaux).
- **PRM vs RRT\* :** PRM = *multi-query* (statique, sur-échantillonne) ; RRT\* = *single-query* (robuste aux changements, repart de zéro, optimise un coût).
- **Recâblage RRT\* (`REWIRE_TREE`) :**
  1. Calculer le coût initial de tous les nœuds (dont $q_{\text{new}}$).
  2. Pour chaque $q_{\text{near}}$ dans le cercle rouge : calculer $c_{\text{new}} = \text{COST}(q_{\text{new}}) + c(q_{\text{new}}, q_{\text{near}})$.
  3. Si `COLLISION_FREE` ET $c_{\text{new}} < \text{COST}(q_{\text{near}})$ : couper l'ancienne arête, relier à $q_{\text{new}}$, mettre à jour `PARENT`, `COST`, et **propager aux descendants** (`PROPAGATE_COST_FROM`).
  4. Redessiner le nouvel arbre !
- **APF :** $U_t = U_a + U_r$, $f_t = -\nabla U_t$, continuité attractif $k_b = \delta k_a$, descente $q_{k+1} = q_k + T f_t(q_k)$, 2 parades aux minima locaux = **Fonctions de navigation (*Wavefront*, offline)** et **Champs Vortex (*online*)**.
