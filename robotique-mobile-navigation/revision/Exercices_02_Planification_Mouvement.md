# Cahier d'Exercices 02 — Planification de Mouvement (12 exercices)

> **Fiche de cours associée :** [Fiche_02_Planification_Mouvement.md](./Fiche_02_Planification_Mouvement.md)  
> **Contenu :** **2 exercices progressifs pour chacun des 6 sous-thèmes** (PRM, RRT, RRT\* choix du parent, RRT\* recâblage, APF calculs, Minima locaux & Comparaisons), calibrés sur le niveau exact de l'examen de Marco Cognetti.  
> **Conseil d'utilisation :** Fais chaque exercice sur feuille **en écrivant toutes les étapes** avant de vérifier avec les [Corrigés détaillés](#corrigés-détaillés-des-12-exercices) en bas du fichier.

---

## Sommaire des exercices
- **Thème 1 — Complétude, *Sampling-based* & PRM** : Exercices 1.1 & 1.2
- **Thème 2 — RRT, RRT Bidirectionnel & Complexités** : Exercices 2.1 & 2.2
- **Thème 3 — RRT\* : Choix du meilleur parent (`CHOOSE_PARENT`)** : Exercices 3.1 & 3.2
- **Thème 4 — RRT\* : Recâblage (`REWIRE_TREE`) — *Must-have examen*** : Exercices 4.1 & 4.2
- **Thème 5 — Champs de Potentiel Artificiels (APF) : Calculs** : Exercices 5.1 & 5.2
- **Thème 6 — Minima locaux (Wavefront & Vortex) & Comparaisons** : Exercices 6.1 & 6.2
- **[Corrigés détaillés des 12 exercices](#corrigés-détaillés-des-12-exercices)**

---

# ÉNONCÉS

## Thème 1 — Complétude, *Sampling-based* & PRM

### Exercice 1.1 — Fondamentaux du *Sampling-based Planning* & PRM
1. Quelle est l'idée principale de la planification par échantillonnage (*sampling-based planning*), et de quelles **2 briques** a-t-on besoin ?
2. Définir les 3 types de complétude : *Complet*, *Complet en résolution*, et *Probabilistiquement complet*. À quelle catégorie appartiennent PRM, RRT et RRT\* ?
3. Décrire le fonctionnement de **PRM** en distinguant ses **2 phases** (*Learning* et *Query*).
4. Expliquer en 3 lignes comment fonctionne l'heuristique **Gaussian sampling** pour améliorer une roadmap PRM, et pourquoi elle est utile.

### Exercice 1.2 — PRM *Visibility* & Comparaison PRM vs RRT\* *(Style Janvier 2024)*
1. Dans la variante **Visibility** de PRM, on a déjà 2 gardes $g_1$ et $g_2$ qui appartiennent à **deux composantes connexes différentes** (séparées par un mur). On tire successivement 3 nouveaux points libres $\alpha_1, \alpha_2, \alpha_3$ :
   - $\alpha_1$ ne peut voir ni $g_1$ ni $g_2$.
   - $\alpha_2$ voit uniquement $g_1$.
   - $\alpha_3$ voit à la fois $g_1$ et $g_2$.
   $\rightarrow$ Pour chacun des 3 points, indiquer s'il devient **garde**, **connecteur**, ou s'il est **rejeté**, et justifier.
2. Citer les principales différences (**avantages / inconvénients**) entre **PRM** et **RRT\***.

---

## Thème 2 — RRT, RRT Bidirectionnel & Complexités

### Exercice 2.1 — Dérouler 2 itérations de RRT à la main en 2D
Un robot ponctuel évolue dans le plan 2D avec un pas d'expansion **$\epsilon = 2$**. L'arbre est initialisé à $q_0 = (0, 0)$. Un obstacle circulaire occupe toute la zone autour du point $(2, 2)$ (tout segment touchant $(2, 2)$ est en collision).
- **Itération 1 :** On tire $q_{\text{rnd}}^{(1)} = (6, 0)$.
  1. Quel est le nœud $q_{\text{near}}$ dans l'arbre ?
  2. Calculer la position de $q_{\text{new}}^{(1)}$ obtenu en avançant d'une distance $\epsilon = 2$ depuis $q_{\text{near}}$ en direction de $q_{\text{rnd}}^{(1)}$. Est-il ajouté à l'arbre ?
- **Itération 2 :** On tire $q_{\text{rnd}}^{(2)} = (2, 5)$.
  3. Calculer la distance entre $q_{\text{rnd}}^{(2)}$ et chaque nœud actuel de l'arbre pour trouver $q_{\text{near}}$.
  4. Calculer $q_{\text{new}}^{(2)}$ (avec $\epsilon = 2$). Est-il ajouté à l'arbre ? Pourquoi ?

### Exercice 2.2 — RRT Bidirectionnel & Analyse de complexité
1. Expliquer l'idée du **RRT Bidirectionnel** (les deux arbres $\mathcal{G}_a, \mathcal{G}_b$, le rôle de `CONNECT` et l'intérêt de `SWAP`).
2. Compléter le tableau de complexité pour $n$ nœuds (temps de construction *processing*, temps de requête *query*, et espace mémoire *space*) pour **PRM**, **RRT** et **RRT\***.
3. Justifier en une phrase pourquoi la **complexité mémoire** de RRT est $\mathcal{O}(n)$.

---

## Thème 3 — RRT\* : Choix du meilleur parent (`CHOOSE_PARENT`)

### Exercice 3.1 — Trouver le parent optimal $q_{\min}$ (sans obstacle)
Dans un arbre RRT\* de racine $q_0$ ($\text{COST}(q_0) = 0$), on dispose des arêtes suivantes :
- $q_0 \xrightarrow{2} q_1 \xrightarrow{5} q_2$
- $q_0 \xrightarrow{1} q_3 \xrightarrow{2} q_4$

Un nouveau nœud $q_{\text{new}}$ vient d'être créé par expansion depuis $q_{\text{nearest}} = q_2$ avec $c(q_2, q_{\text{new}}) = 1$. Les autres nœuds dans le voisinage $Q_{\text{near}}$ de $q_{\text{new}}$ sont :
- $q_1$ avec $c(q_1, q_{\text{new}}) = 3$
- $q_4$ avec $c(q_4, q_{\text{new}}) = 2{,}5$

*(Toutes les arêtes candidates sont sans collision).*
1. Calculer $\text{COST}(q_1), \text{COST}(q_2), \text{COST}(q_3), \text{COST}(q_4)$.
2. Dérouler `CHOOSE_PARENT` pour trouver le meilleur parent $q_{\min}$ de $q_{\text{new}}$ et son coût final $\text{COST}(q_{\text{new}})$.
3. Quelle aurait été la connexion choisie par un **RRT classique** (sans `*`) ? Quel gain de coût obtient-on grâce à RRT\* ?

### Exercice 3.2 — `CHOOSE_PARENT` en présence d'un obstacle
Même arbre initial que dans l'Exercice 3.1, mais pour un autre nœud $q_{\text{new}}'$ dont le voisinage $Q_{\text{near}}$ contient :
- $q_{\text{nearest}} = q_2$ avec $c(q_2, q_{\text{new}}') = 2$ *(libre)*
- $q_4$ avec $c(q_4, q_{\text{new}}') = 1$ *(**EN COLLISION** avec un mur !)*
- $q_1$ avec $c(q_1, q_{\text{new}}') = 4$ *(libre)*
- $q_3$ avec $c(q_3, q_{\text{new}}') = 6$ *(libre)*

1. Dérouler `CHOOSE_PARENT` étape par étape en vérifiant les 2 conditions de la ligne `if` du pseudocode.
2. Quel parent $q_{\min}$ est finalement retenu et quel est $\text{COST}(q_{\text{new}}')$ ?

---

## Thème 4 — RRT\* : Recâblage (`REWIRE_TREE`) — *Must-have examen*

### Exercice 4.1 — Recâblage complet sur graphe à 7 nœuds *(Style Janvier 2024 & 2025)*
Considérons l'arbre RRT\* ci-dessous où $q_0 = 0$ est la racine et chaque nombre indique le coût de l'arête. Toutes les arêtes candidates sont supposées sans collision.

```text
          1          2          2
    q0 ------- q1 ------- q2 ------- q_new
    |           \                   /  |  \
   2|           6\             (1) /   |   \ (1.5)
    |             \               /  (1)    \
    q3 ---(1)--- q5              q6    |     q4
     \                                 |      ^
      '--------------(5)----------------------'

  Cercle rouge autour de q_new : Q_near = { q4, q5, q6 }
  Coûts des arêtes candidates depuis q_new :
    - c(q_new, q4) = 1.5
    - c(q_new, q5) = 1
    - c(q_new, q6) = 1
```
*(Arêtes actuelles de l'arbre : $(q_0, q_1)=1$, $(q_1, q_2)=2$, $(q_2, q_{\text{new}})=2$, $(q_1, q_6)=6$, $(q_0, q_3)=2$, $(q_3, q_5)=1$, $(q_3, q_4)=5$).*

1. Écrire le **pseudocode** complet de l'étape de recâblage `REWIRE_TREE(G, q_new, Q_near)`.
2. Calculer le coût initial de tous les nœuds de l'arbre.
3. Effectuer l'étape de recâblage en justifiant chaque nœud de $Q_{\text{near}}$, puis lister les arêtes et les nouveaux coûts de l'arbre final.

### Exercice 4.2 — Recâblage AVEC propagation de coût (`PROPAGATE_COST_FROM`)
Considérons l'arbre RRT\* suivant (racine $q_0 = 0$, toutes les connexions sans collision) :
- Branche haute : $q_0 \xrightarrow{1} q_1 \xrightarrow{1} q_2 \xrightarrow{2} q_{\text{new}}$
- Branche basse : $q_0 \xrightarrow{3} q_3 \xrightarrow{4} q_4 \xrightarrow{2} q_6$, et $q_3 \xrightarrow{2} q_5$.

Les nœuds situés dans le cercle rouge autour de $q_{\text{new}}$ sont **$Q_{\text{near}} = \{q_4, q_5\}$** *(attention : $q_6$ est un enfant de $q_4$, en dehors du cercle rouge !)*, avec les coûts candidats :
- $c(q_{\text{new}}, q_4) = 1$
- $c(q_{\text{new}}, q_5) = 2$

1. Calculer les coûts initiaux de tous les nœuds ($q_1, q_2, q_{\text{new}}, q_3, q_4, q_5, q_6$).
2. Dérouler `REWIRE_TREE` étape par étape.
3. Quel est le **nouveau coût de $q_6$** après le recâblage, bien que $q_6$ ne soit pas dans le cercle rouge ? Quelle ligne du pseudocode réalise cette mise à jour ?

---

## Thème 5 — Champs de Potentiel Artificiels (APF) : Calculs

### Exercice 5.1 — Potentiel attractif combiné & Descente de gradient
Un robot ponctuel en 2D doit rejoindre $q_{\text{goal}} = (5, 0)^T$ sans obstacle. On utilise le potentiel attractif combiné (paraboloïdal près du but pour $\|e\| \le \delta$, conique loin pour $\|e\| > \delta$) avec $k_a = 2$ et $\delta = 3$.
1. Pourquoi combine-t-on un potentiel paraboloïdal et un potentiel conique ?
2. Quelle valeur de $k_b$ doit-on choisir pour assurer la **continuité de la force attractive** à la distance $\delta = 3$ ?
3. Le robot démarre en $q_0 = (1, 0)^T$. Calculer le vecteur erreur $e(q_0) = q_{\text{goal}} - q_0$, sa norme $\|e(q_0)\|$, puis la force attractive $f_a(q_0)$.
4. On applique un pas de descente de gradient (*Technique 3*, $\dot{q} = f_t$) avec $T = 0{,}5\text{ s}$ : $q_1 = q_0 + T\,f_a(q_0)$. Calculer $q_1$, puis la nouvelle force attractive $f_a(q_1)$.

### Exercice 5.2 — Force répulsive, Minimum local en 1D & Robot Unicycle
**Partie A (1D) :** Un robot évolue sur l'axe réel ($x > 0$). Un obstacle se trouve en $x = 0$ (donc la distance à l'obstacle est $\mu(x) = x$), avec un rayon d'influence $\mu_0 = 2$, un gain $k_r = 2$ et $\gamma = 2$.
1. Calculer la force répulsive $f_r(x)$ (en amplitude et en signe : elle pousse vers $+x$) en $x = 1$, puis en $x = 3$.
2. On place le but derrière l'obstacle en $q_{\text{goal}} = -1$, avec un potentiel attractif paraboloïdal de gain $k_a = 0{,}5$ (donc $f_a(x) = 0{,}5(-1 - x)$). Calculer la force totale $f_t(x) = f_a(x) + f_r(x)$ au point $x = 1$. Que se passe-t-il pour le robot en ce point ? Comment appelle-t-on ce phénomène ?

**Partie B (Unicycle) :** Un robot à roues de modèle unicycle ($\dot{x} = v\cos\theta, \; \dot{y} = v\sin\theta, \; \dot{\theta} = \omega$) reçoit une force de potentiel totale $f_t = (4, 2, -0{,}5)^T$.
3. Pourquoi ne peut-on pas imposer directement $\dot{q} = f_t$ ?
4. À l'aide de la formule par pseudo-inverse du cours ($v = f_{t,x}\cos\theta + f_{t,y}\sin\theta$, $\omega = f_{t,\theta}$), calculer les commandes $(v, \omega)$ lorsque $\theta = 0$, puis lorsque $\theta = \frac{\pi}{2}$.

---

## Thème 6 — Minima locaux (Wavefront & Vortex) & Comparaisons

### Exercice 6.1 — Fonction de navigation (*Wavefront*) & Champs Vortex
1. On considère la grille $4 \times 5$ ci-dessous (voisinage 4-connexe : haut, bas, gauche, droite). `G` est le but (`0`), `S` est le départ, et `#` représente un obstacle.
   ```text
   +---+---+---+---+---+
   |   |   | # |   | S |
   +---+---+---+---+---+
   |   | G | # |   |   |
   +---+---+---+---+---+
   |   |   | # |   |   |
   +---+---+---+---+---+
   |   |   |   |   |   |
   +---+---+---+---+---+
   ```
   Remplir toutes les cases libres par **expansion *Wavefront*** (en partant de `G = 0`), puis donner un chemin optimal de `S` vers `G` par descente de gradient.
2. Pourquoi cette approche est-elle limitée à la planification **hors-ligne (*offline*)** ?
3. Expliquer le principe des **Champs Vortex (*Vortex fields*)** : en quoi remplacent-ils le champ répulsif, pourquoi fonctionnent-ils **en ligne (*online*)**, et à quoi sert la *relaxation* du vortex ?

### Exercice 6.2 — Comparaison APF vs RRT\* & Choix d'algorithme *(Style Juin 2024)*
1. Expliquer les principaux **avantages et inconvénients** de l'algorithme des **champs de potentiel artificiels** par rapport à **RRT\***.
2. Pour chacun des 4 scénarios suivants, recommander l'algorithme le plus adapté parmi **PRM**, **RRT\***, **APF (+ Vortex)** ou **Polynômes**, et justifier en une phrase :
   - (a) Un robot dans un entrepôt fixe doit calculer 500 trajets par jour entre différentes étagères qui ne bougent jamais.
   - (b) Un robot mobile roule dans une gare bondée de piétons et doit esquiver en temps réel avec son LiDAR.
   - (c) Un bras manipulateur à 6 axes doit trouver un chemin court et optimal pour contourner des pièces dans une machine (nouvelle configuration d'obstacles à chaque pièce).
   - (d) Une articulation sans obstacle doit passer de $0^\circ$ à $90^\circ$ en $3\text{ s}$ avec départ et arrêt en douceur.

---
---

# CORRIGÉS DÉTAILLÉS DES 12 EXERCICES

## Corrigés — Thème 1

### Corrigé 1.1
1. **Idée principale :** éviter de construire explicitement l'espace des obstacles $\mathcal{C}_{obs}$ (trop coûteux en haute dimension) en échantillonnant des points dans $\mathcal{C}$. **2 briques :** des *modèles géométriques* (monde + robot) et un *détecteur de collision*.
2. **Complétude :**
   - *Complet* : répond correctement (solution ou absence de solution) en temps fini.
   - *Complet en résolution* : déterministe sur une grille dense ; trouve la solution si elle existe, tourne à l'infini sinon.
   - *Probabilistiquement complet* : la probabilité de trouver une solution existante tend vers $1$ quand le nombre d'échantillons augmente. $\rightarrow$ **PRM, RRT et RRT\*** sont **probabilistiquement complets**.
3. **PRM :** (1) **Learning phase** (hors-ligne) : échantillonner $N$ configurations libres dans $\mathcal{C}_{free}$ et connecter les voisins sans collision pour former un graphe (roadmap) ; (2) **Query phase** (en ligne) : relier $q_{\text{start}}$ et $q_{\text{goal}}$ aux sommets les plus proches du graphe et chercher un chemin dedans.
4. **Gaussian sampling :** On tire $q_1 \in \mathcal{C}$ uniformément, puis $q_2$ selon une gaussienne de moyenne $q_1$. Si **exactement un** des deux est dans $\mathcal{C}_{free}$ et l'autre dans $\mathcal{C}_{obs}$, on garde celui dans $\mathcal{C}_{free}$. Cela concentre les points près des **frontières d'obstacles $\partial \mathcal{C}_{free}$** (utile pour les passages étroits) sans gaspiller de points au milieu du vide.

### Corrigé 1.2
1. **PRM Visibility :**
   - $\alpha_1$ ne voit aucun garde $\implies$ il devient un **nouveau garde (*guard*)** et est inséré dans $\mathcal{G}$.
   - $\alpha_2$ ne voit qu'un seul garde ($g_1$, une seule composante connexe) $\implies$ il est **rejeté (*discarded*)**.
   - $\alpha_3$ voit deux gardes ($g_1$ et $g_2$) de **composantes connexes différentes** $\implies$ il devient un **connecteur (*connector*)** et est inséré avec ses arêtes vers $g_1$ et $g_2$.
2. **PRM vs RRT\* :**
   - **PRM** est *multi-query* : très rapide après construction pour de nombreuses requêtes dans un environnement **statique**, mais sur-échantillonne tout l'espace et supporte mal les obstacles mobiles.
   - **RRT\*** est *single-query* : robuste aux changements d'obstacles et **asymptotiquement optimal** (minimise un coût grâce au recâblage), mais il repart de zéro à chaque nouvel appel.

---

## Corrigés — Thème 2

### Corrigé 2.1
1. **Itération 1 :** l'arbre ne contient que $q_0 = (0, 0) \implies q_{\text{near}} = (0, 0)$.
2. Direction de $(0, 0)$ vers $(6, 0)$ : axe $+x$ (vecteur unitaire $(1, 0)$). Avec un pas $\epsilon = 2$ :
   $$q_{\text{new}}^{(1)} = (0, 0) + 2(1, 0) = \mathbf{(2, 0)}$$
   Le segment $(0,0) \to (2,0)$ ne touche pas l'obstacle en $(2, 2)$ $\implies$ **ajouté à l'arbre** (sommet $q_1 = (2, 0)$ et arête $(q_0, q_1)$).
3. **Itération 2 :** distances à $q_{\text{rnd}}^{(2)} = (2, 5)$ :
   - $d(q_0, q_{\text{rnd}}^{(2)}) = \sqrt{(2-0)^2 + (5-0)^2} = \sqrt{29} \approx 5{,}39$
   - $d(q_1, q_{\text{rnd}}^{(2)}) = \sqrt{(2-2)^2 + (5-0)^2} = \mathbf{5}$
   Donc **$q_{\text{near}} = q_1 = (2, 0)$**.
4. Direction de $(2, 0)$ vers $(2, 5)$ : axe $+y$ (vecteur unitaire $(0, 1)$). Avec $\epsilon = 2$ :
   $$q_{\text{new}}^{(2)} = (2, 0) + 2(0, 1) = \mathbf{(2, 2)}$$
   Or $(2, 2)$ est **dans l'obstacle** (`COLLISION_FREE` = Faux) $\implies$ **$q_{\text{new}}^{(2)}$ est rejeté** et rien n'est ajouté à l'arbre !

### Corrigé 2.2
1. **RRT Bidirectionnel :** on initialise **2 arbres** ($\mathcal{G}_a$ en $q_0$, $\mathcal{G}_b$ en $q_{\text{goal}}$). À chaque tour, on fait pousser $\mathcal{G}_a$ vers un point aléatoire, puis on fait pousser $\mathcal{G}_b$ vers le nouveau nœud de $\mathcal{G}_a$ en tentant de les relier avec `CONNECT` (dès qu'ils se touchent sans collision, on a trouvé le chemin !). `SWAP(G_a, G_b)` échange les deux arbres quand l'un devient plus grand que l'autre pour équilibrer l'exploration des deux côtés.
2. **Tableau des complexités :**
   - **PRM :** Processing $\mathcal{O}(n \log n)$ | Query $\mathcal{O}(n \log n)$ | Space $\mathcal{O}(n)$.
   - **RRT :** Processing $\mathcal{O}(n \log n)$ | Query $\mathcal{O}(n)$ | Space $\mathcal{O}(n)$.
   - **RRT\* :** Processing $\mathcal{O}(n \log n)$ | Query $\mathcal{O}(n)$ | Space $\mathcal{O}(n)$.
3. **Mémoire de RRT :** Un arbre à $n$ sommets contient toujours exactement $n - 1$ arêtes ; la taille totale est $n + (n - 1) = 2n - 1$, soit **$\mathcal{O}(n)$**.

---

## Corrigés — Thème 3 (`CHOOSE_PARENT`)

### Corrigé 3.1
1. **Coûts initiaux :** $\text{COST}(q_1) = 2$, $\text{COST}(q_2) = 2 + 5 = 7$, $\text{COST}(q_3) = 1$, $\text{COST}(q_4) = 1 + 2 = 3$.
2. **`CHOOSE_PARENT` :**
   - Initialisation avec $q_{\text{nearest}} = q_2$ : $q_{\min} = q_2$, $c_{\min} = \text{COST}(q_2) + c(q_2, q_{\text{new}}) = 7 + 1 = 8$.
   - Test de $q_1$ : $c = \text{COST}(q_1) + c(q_1, q_{\text{new}}) = 2 + 3 = 5 < 8$ (libre) $\implies$ mise à jour : $q_{\min} = q_1$, $c_{\min} = 5$.
   - Test de $q_4$ : $c = \text{COST}(q_4) + c(q_4, q_{\text{new}}) = 3 + 2{,}5 = 5{,}5$. Comme $5{,}5 \not< 5$, on garde $q_1$.
   - **Résultat :** **$q_{\min} = q_1$** et **$\text{COST}(q_{\text{new}}) = 5$**.
3. Un RRT classique l'aurait branché directement sur $q_{\text{nearest}} = q_2$ avec un coût de $8$. RRT\* économise donc **$8 - 5 = 3$ unités de coût** !

### Corrigé 3.2
1. **Initialisation :** $q_{\min} = q_2$, $c_{\min} = 7 + 2 = 9$ (libre).
   - Test de $q_4$ : $c = 3 + 1 = 4 < 9$, **MAIS `COLLISION_FREE(q_4, q_new')` est FAUX** (mur) $\implies$ **ignoré !**
   - Test de $q_1$ : $c = 2 + 4 = 6 < 9$ ET libre $\implies$ mise à jour : $q_{\min} = q_1$, $c_{\min} = 6$.
   - Test de $q_3$ : $c = 1 + 6 = 7$. Comme $7 \not< 6$, on garde $q_1$.
2. **Résultat :** **$q_{\min} = q_1$** avec **$\text{COST}(q_{\text{new}}') = 6$**.

---

## Corrigés — Thème 4 (`REWIRE_TREE`)

### Corrigé 4.1
1. **Pseudocode `REWIRE_TREE(G, q_new, Q_near)` :**
   ```text
   1.  for q_near in Q_near do
   2.      c_new <- COST(q_new) + c(q_new, q_near)
   3.      if COLLISION_FREE(q_new, q_near) AND c_new < COST(q_near) then
   4.          q_parent <- PARENT(q_near)
   5.          G.remove_edge(q_parent, q_near)
   6.          G.add_edge(q_new, q_near)
   7.          PARENT(q_near) <- q_new
   8.          COST(q_near) <- c_new
   9.          PROPAGATE_COST_FROM(q_near)
   10. return G
   ```
2. **Coûts initiaux :**
   - $\text{COST}(q_0) = 0$, $\text{COST}(q_1) = 1$, $\text{COST}(q_2) = 1 + 2 = 3$, **$\text{COST}(q_{\text{new}}) = 3 + 2 = 5$**.
   - $\text{COST}(q_6) = 1 + 6 = 7$, $\text{COST}(q_3) = 2$, $\text{COST}(q_5) = 2 + 1 = 3$, $\text{COST}(q_4) = 2 + 5 = 7$.
3. **Boucle sur $Q_{\text{near}} = \{q_4, q_5, q_6\}$ :**
   - **$q_4$ :** $c_{\text{new}} = 5 + 1{,}5 = \mathbf{6{,}5} < \text{COST}(q_4) = 7$ $\implies$ **RECÂBLAGE !** Supprimer $(q_3, q_4)$, ajouter $(q_{\text{new}}, q_4)$ de coût $1{,}5$, $\text{PARENT}(q_4) \leftarrow q_{\text{new}}$, $\text{COST}(q_4) = 6{,}5$.
   - **$q_5$ :** $c_{\text{new}} = 5 + 1 = 6 \not< \text{COST}(q_5) = 3$ $\implies$ **pas de recâblage** (on garde $(q_3, q_5)$).
   - **$q_6$ :** $c_{\text{new}} = 5 + 1 = \mathbf{6} < \text{COST}(q_6) = 7$ $\implies$ **RECÂBLAGE !** Supprimer $(q_1, q_6)$, ajouter $(q_{\text{new}}, q_6)$ de coût $1$, $\text{PARENT}(q_6) \leftarrow q_{\text{new}}$, $\text{COST}(q_6) = 6$.
   - **Arbre final :** $(q_0, q_1)=1$, $(q_1, q_2)=2$, $(q_2, q_{\text{new}})=2$, $(q_{\text{new}}, q_6)=1$, $(q_{\text{new}}, q_4)=1{,}5$, $(q_0, q_3)=2$, $(q_3, q_5)=1$.

### Corrigé 4.2
1. **Coûts initiaux :**
   - $\text{COST}(q_1) = 1$, $\text{COST}(q_2) = 2$, **$\text{COST}(q_{\text{new}}) = 4$**.
   - $\text{COST}(q_3) = 3$, $\text{COST}(q_4) = 3 + 4 = 7$, $\text{COST}(q_6) = 7 + 2 = 9$, $\text{COST}(q_5) = 3 + 2 = 5$.
2. **Boucle sur $Q_{\text{near}} = \{q_4, q_5\}$ :**
   - **$q_4$ :** $c_{\text{new}} = 4 + 1 = \mathbf{5} < \text{COST}(q_4) = 7$ $\implies$ **RECÂBLAGE de $q_4$ !**
     - Supprimer $(q_3, q_4)$, ajouter $(q_{\text{new}}, q_4)$ de coût $1$, $\text{PARENT}(q_4) \leftarrow q_{\text{new}}$, $\text{COST}(q_4) \leftarrow 5$.
   - **$q_5$ :** $c_{\text{new}} = 4 + 2 = 6 \not< \text{COST}(q_5) = 5$ $\implies$ **pas de recâblage**.
3. **Nouveau coût de $q_6$ :** Comme $q_6$ est un enfant de $q_4$ (via l'arête de coût $2$), son coût passe automatiquement de $9$ à **$5 + 2 = \mathbf{7}$** ! C'est précisément le rôle de la ligne 9 : **`PROPAGATE_COST_FROM(q_near)`**.

---

## Corrigés — Thème 5 (APF : Calculs)

### Corrigé 5.1
1. Le potentiel paraboloïdal ($f_{a1} = k_a e$) est très doux près du but, mais grandit indéfiniment quand on est loin ; le conique ($f_{a2} = k_b \frac{e}{\|e\|}$) a une force bornée loin du but, mais est discontinu au but. Combiner les deux (conique loin, paraboloïdal près) cumule les deux avantages.
2. Continuité à $\|e\| = \delta$ : **$k_b = \delta\,k_a = 3 \times 2 = \mathbf{6}$**.
3. En $q_0 = (1, 0)^T$ :
   - $e(q_0) = (5, 0)^T - (1, 0)^T = (4, 0)^T$, donc $\|e(q_0)\| = 4 > \delta = 3$ (**zone conique**).
   - $f_a(q_0) = k_b \dfrac{e(q_0)}{\|e(q_0)\|} = 6 \cdot \dfrac{(4, 0)^T}{4} = \mathbf{(6, 0)^T}$.
4. Pas de descente ($T = 0{,}5$) :
   - $q_1 = (1, 0)^T + 0{,}5 (6, 0)^T = \mathbf{(4, 0)^T}$.
   - Nouvel écart : $e(q_1) = (5, 0)^T - (4, 0)^T = (1, 0)^T$, donc $\|e(q_1)\| = 1 \le \delta = 3$ (**zone paraboloïdale**).
   - $f_a(q_1) = k_a e(q_1) = 2 (1, 0)^T = \mathbf{(2, 0)^T}$.

### Corrigé 5.2
1. **Force répulsive 1D** ($k_r = 2, \mu_0 = 2, \gamma = 2 \implies \gamma - 1 = 1$, pointe vers $+x$ donc $\nabla \mu = +1$) :
   - En $x = 1 \le \mu_0 = 2$ : $f_r(1) = \dfrac{2}{1^2}\left(\dfrac{1}{1} - \dfrac{1}{2}\right)^1 = 2 \times 0{,}5 = \mathbf{+1}$.
   - En $x = 3 > \mu_0 = 2$ : hors du rayon d'influence $\implies \mathbf{f_r(3) = 0}$.
2. **Force totale en $x = 1$ :**
   - $f_a(1) = 0{,}5(-1 - 1) = -1$ (attire vers la gauche).
   - $f_t(1) = f_a(1) + f_r(1) = -1 + 1 = \mathbf{0}$ !
   - Le robot s'arrête définitivement en $x = 1 \neq q_{\text{goal}}$ : c'est un **minimum local** (preuve que les APF ne sont pas complets !).
3. **Unicycle :** Le robot est soumis à une **contrainte non-holonome** (ses roues ne peuvent pas se déplacer latéralement) ; la matrice $G(q) \in \mathbb{R}^{3 \times 2}$ n'est pas carrée (non inversible directement), d'où la pseudo-inverse $u = G^\#(q) f_t$.
4. **Commandes $(v, \omega)$ pour $f_t = (4, 2, -0{,}5)^T$ :**
   - À $\theta = 0$ ($\cos 0 = 1, \sin 0 = 0$) : $v = 4(1) + 2(0) = \mathbf{4}$, $\omega = \mathbf{-0{,}5}$.
   - À $\theta = \frac{\pi}{2}$ ($\cos\frac{\pi}{2} = 0, \sin\frac{\pi}{2} = 1$) : $v = 4(0) + 2(1) = \mathbf{2}$, $\omega = \mathbf{-0{,}5}$.

---

## Corrigés — Thème 6 (Wavefront, Vortex & Comparaisons)

### Corrigé 6.1
1. **Grille remplie par expansion *Wavefront*** (depuis `G = 0`, 4-connexe, en contournant le mur `#` par le bas) :
   ```text
   +---+---+---+---+---+
   | 2 | 1 | # | 7 | 8S|
   +---+---+---+---+---+
   | 1 | 0G| # | 6 | 7 |
   +---+---+---+---+---+
   | 2 | 1 | # | 5 | 6 |
   +---+---+---+---+---+
   | 3 | 2 | 3 | 4 | 5 |
   +---+---+---+---+---+
   ```
   *(On propage d'abord autour de `G = 0`, on passe sous le mur par la ligne 4 : `2 -> 3 -> 4 -> 5`, puis on remonte à droite du mur : `5 -> 6 -> 7 -> 8` jusqu'à `S = 8` !)*
   **Chemin optimal par descente de gradient ($8 \to 7 \to 6 \to 5 \to 4 \to 3 \to 2 \to 1 \to 0$) :**
   `(1,5) -> (2,5) -> (3,5) -> (4,5) -> (4,4) -> (4,3) -> (4,2) -> (3,2) -> (2,2)` (ou `(1,5) -> (1,4) -> (2,4) -> (3,4) -> (4,4) -> (4,3) -> (4,2) -> (3,2) -> (2,2)`, même longueur **8 pas** !).
2. **Pourquoi uniquement *offline* ?** Parce que pour numéroter toute la grille depuis le but jusqu'au départ, il faut connaître la **carte complète de tous les obstacles à l'avance**.
3. **Champs Vortex :** Ils remplacent la force répulsive (normale aux équipotentielles, responsable des blocages face aux obstacles) par une force **tangente** $f_v = \pm(\frac{\partial U_r}{\partial y}, -\frac{\partial U_r}{\partial x})^T$ qui oblige le robot à **contourner** l'obstacle. Ils marchent **en ligne (*online*)** car ils n'ont besoin que de la distance locale aux obstacles perçus par les capteurs (pas de carte globale). La **relaxation du vortex** est indispensable pour éviter que le robot reste coincé à **orbiter indéfiniment** autour d'un obstacle.

### Corrigé 6.2
1. **APF vs RRT\* :**
   - *Avantages de l'APF sur RRT\* :* beaucoup plus **rapide** (adapté au temps réel / **online**), très **simple à implémenter**, fonctionne avec une connaissance **partielle** de l'environnement via les capteurs embarqués.
   - *Inconvénients de l'APF par rapport à RRT\* :* planificateur **local non complet** (peut se bloquer dans des **minima locaux**), aucune garantie d'optimalité — alors que **RRT\*** est un planificateur **global**, **probabilistiquement complet** et **asymptotiquement optimal** (même s'il est plus coûteux en calcul de collisions et repart de zéro).
2. **Choix d'algorithme par scénario :**
   - (a) **PRM** : environnement statique + très nombreuses requêtes (*multi-query*).
   - (b) **APF (+ Vortex)** : environnement dynamique et inconnu, besoin d'une réaction rapide **en ligne (*online*)** à partir du LiDAR.
   - (c) **RRT\*** : haute dimension (6 axes), environnement encombré qui change (*single-query*), besoin d'un chemin global optimal sans collision.
   - (d) **Polynômes** (cubique / quintique / *Parabolic Blending*) : pas d'obstacle, besoin d'une loi horaire lisse en position/vitesse/accélération dans le temps.
