# Fiche Veille d'Examen — Robotique Mobile & Navigation (M2 IAFA)

> **Lecture calme en 10–15 min ce soir avant de dormir (et 5 min demain matin).**
> **Rappel format :** 2 heures · Sans documents · 4 questions indépendantes sur 20 pts · **Le pseudocode EKF est imprimé sur le sujet !**

---

## 1. Planification de trajectoires *(3,5 à 8 pts)*

### Définitions clés (questions à 0,5–1 pt)
- **Chemin (*path*) vs Trajectoire (*trajectory*) :**
  - **Chemin** = purement géométrique (courbe sans collision du départ à l'arrivée, **aucune notion de temps**).
  - **Trajectoire** = **Chemin + Temps** ($q(t)$) $\implies$ fixe aussi la **vitesse** $\dot{q}(t)$ et l'**accélération** $\ddot{q}(t)$.
- **Pourquoi un chemin sans collision peut être impossible à exécuter ?**
  - Contraintes **cinématiques / non-holonomes** (ex. une voiture ne peut pas tourner sur place ou faire un virage à angle droit) ou limites **dynamiques** (vitesse/accélération/couple max des moteurs).
- **Espace de configuration (articulaire) vs Espace Cartésien (opérationnel) :**
  - **Configuration ($q$) :** paramétré par les **variables internes** (angles des articulations, pose du robot). Subdivisé en $C_{\text{free}}$ (libre) et $C_{\text{obs}}$ (collision). *Avantage :* pas de cinématique inverse, facile de respecter les butées. *Inconvénient :* trajectoire de l'effecteur imprévisible dans le monde 3D.
  - **Cartésien ($x, y, z, \text{orientation}$) :** espace physique 2D/3D de l'effecteur (ex. souder en ligne droite, palettisation). *Avantage :* contrôle direct de la forme du trajet et des obstacles. *Inconvénient :* nécessite la cinématique inverse + risque de **singularités**.

### Raccorder 2 polynômes *(2 à 2,5 pts — méthode infaillible en temps relatif)*
1. Écrire $q_1(t)$ sur $[0, t_1]$ et poser le **temps relatif $\alpha = t - t_1 \in [0, t_f - t_1]$** pour $q_2(\alpha)$ *(le mentionner explicitement sur la copie !)*.
2. Poser leurs dérivées $\dot{q}_1, \ddot{q}_1, \dot{q}_2$ *(attention : si $q = a_0 + a_1 t + a_2 t^2 + a_3 t^3$, alors $\dot{q} = a_1 + 2a_2 t + 3a_3 t^2$ et $\ddot{q} = \mathbf{2}a_2 + \mathbf{6}a_3 t$ !)*.
3. Appliquer les conditions en $t = 0$ (trouve $a_0, a_1$ — et $a_2$ si accélération donnée).
4. Appliquer la continuité à la jonction ($q_1(t_1) = q_2(0) = b_0$ et $\dot{q}_1(t_1) = \dot{q}_2(0) = b_1$).
5. Résoudre le petit système avec les conditions finales en $\alpha = t_f - t_1$.
6. **Toujours vérifier** en réinjectant $t = 0$, $t = t_1$ et $t = t_f$ (ça prouve aussi la continuité si demandé en 1b !).
- *Cas particulier :* si tu as **plus d'inconnues que d'équations**, il reste un paramètre libre ; si tu as **trop de contraintes**, pas de solution.

### Mélange parabolique (*Parabolic Blending* / profil trapézoïdal)
- **Idée :** relier $q_0$ à $q_f$ avec **3 phases** : (1) accélération constante $+a$ sur $[0, t_b]$ (parabole), (2) vitesse constante $v$ sur $[t_b, t_f - t_b]$ (droite), (3) décélération $-a$ sur $[t_f - t_b, t_f]$ (parabole).
- **Formule de $t_b$ (symétrique, vitesses initiale et finale nulles) :**
  $$t_b = \frac{t_f}{2} - \frac{\sqrt{a^2 t_f^2 - 4a(q_f - q_0)}}{2a} \qquad \text{(réalisable ssi } a \ge \frac{4(q_f - q_0)}{t_f^2} \text{ et } 0 < t_b \le \frac{t_f}{2}\text{)}$$
  *Ce qu'il faut connaître pour calculer $t_b$ :* $q_0, q_f, t_f$ et l'accélération $a$ (ou la vitesse de croisière $v$).
- **Variante 2 phases (Juin 2024 — sans freinage) :** parabole $x_1(t) = a_0 + a_1 t + a_2 t^2$ sur $[0, t_b]$, puis droite $x_2(t) = b_0 + b_1 t$ à vitesse constante $v$ sur $[t_b, t_f]$. **Réalisable ssi $0 < t_b \le t_f$** *(si on trouve $t_b < 0$, solution mathématique oui, mais physiquement irréalisable !)*.
- **Bang-Coast-Bang :** profil optimal en temps avec bornes $v_{\max}$ et $a_{\max}$. Pour atteindre $v_{\max}$, il faut une distance minimale $L_{\min} = \dfrac{v_{\max}^2}{a_{\max}}$ (sinon profil triangulaire *Bang-Bang*, sans phase à vitesse constante).

---

## 2. Planification de mouvement : PRM, RRT, RRT\* & APF *(3 à 6 pts)*

### Bases de l'échantillonnage
- **Idée :** au lieu de calculer explicitement la forme mathématique des obstacles dans l'espace de configuration ($C_{\text{obs}}$), on tire des configurations aléatoires et on construit un graphe dans $C_{\text{free}}$.
- **2 briques principales :** (1) **modèles géométriques** du robot et de l'environnement, (2) un **détecteur de collision** (teste un point ou un segment).
- **Complétudes :**
  - **Complet :** trouve une solution si elle existe et s'arrête en temps fini sinon.
  - **Complet en résolution :** trouve une solution si la grille est assez fine (tourne sinon).
  - **Probabilistiquement complet** *(PRM, RRT, RRT\*)* : la probabilité de trouver une solution (si elle existe) tend vers $1$ quand $N \to \infty$ (ne s'arrête pas s'il n'y a pas de solution).
- **Grille vs Échantillonnage (piège des 7 DoF !) :**
  - **Grille (A\*, Wavefront)** $\implies$ uniquement en **faible dimension (2D / petite 3D)**.
  - **Haute dimension ($\ge 4$ DoF, ex. bras à 7 DoF)** $\implies$ **Échantillonnage obligatoire** à cause de la **malédiction de la dimension** ($k^7$ cellules explose en mémoire/temps !).

### Comparaisons qui tombent TOUS LES ANS

| Algo | Type | Optimalité | Environnement / Usage idéal | Points faibles |
| :--- | :--- | :--- | :--- | :--- |
| **PRM** | **Multi-query** (2 phases : roadmap puis requête + Dijkstra/A\*) | Non (optimal dans le graphe seulement) | **Statique** avec **beaucoup de requêtes** (ex. 50 robots en entrepôt fixe) | Pré-calcul coûteux ; doit tout reconstruire si un obstacle bouge ; difficile en non-holonome |
| **RRT** | **Single-query** (arbre depuis $q_0$) | **Non** (chemin souvent saccadé) | Requête unique rapide, haute dim, contraintes cinématiques | Chemin sous-optimal |
| **RRT\*** | **Single-query** (RRT + `CHOOSE_PARENT` + `REWIRE_TREE`) | **Asymptotiquement optimal** ($N \to \infty$) | Requête unique où la **qualité du chemin** compte ; contraintes cinématiques | Plus lent / plus coûteux que RRT ; doit repartir de zéro à chaque nouvelle requête |
| **APF** *(Champs de potentiel)* | Réactif (gradient négatif $-\nabla(U_{\text{att}} + U_{\text{rep}})$) | Non (**incomplet**) | **Temps réel**, très rapide, obstacles **dynamiques** | **Minima locaux** (le robot reste coincé ! Solutions : marche aléatoire, vortex, Wavefront) |

### Pseudocode garanti (1 pt) : `REWIRE_TREE(G, q_new, Q_near)`
- **Idée :** après avoir inséré $q_{\text{new}}$, vérifier pour chaque voisin $q \in Q_{\text{near}}$ si passer par $q_{\text{new}}$ réduit son coût depuis $q_0$ (et est sans collision) ; si oui, changer son parent pour $q_{\text{new}}$.
```text
REWIRE_TREE(G, q_new, Q_near):
  for each q in Q_near:
    currentCost = cost(q_0, q)
    newCost = cost(q_0, q_new) + cost(q_new, q)
    if collisionFree(q_new, q) and newCost < currentCost:
      deleteEdge(G, parent(q), q)
      addEdge(G, q_new, q)
      propagateCost(G, q)
  return G
```
- **Méthode sur le graphe (2 pts) :** (1) calculer le coût actuel de **chaque nœud** depuis $q_0 = 0$, (2) pour chaque nœud dans le cercle rouge, comparer $\text{cost}(q_{\text{new}}) + c(q_{\text{new}}, q)$ avec $\text{cost}(q)$, (3) si strictement inférieur : barrer l'ancienne arête parentale, tracer la nouvelle arête depuis $q_{\text{new}}$, mettre à jour le coût (et celui de ses enfants si besoin !).

---

## 3. Localisation : KF, EKF & EKF-SLAM *(5 à 9 pts — le plus gros bloc !)*

### Questions de cours garanties
- **Localisation & importance :** répondre à *« Où suis-je ? »* dans une **carte connue** à partir des commandes et capteurs bruités. Fondamentale pour : (1) le **contrôle** (retour d'état / stabilisation), (2) la **planification et le suivi de chemin**.
- **État $x_k$ :** ensemble minimal de variables qui décrit le système de manière unique (permet de prédire son futur avec $u_k$). *Ex :* unicycle $[q_x, q_y, q_\theta]^T$, bras robotique $[q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n]^T$. **Jamais de commandes $u_k$ dans $x_k$ !**
- **Notations de Marco Cognetti (NE PAS INVERSER) :**
  - **$R_k$** = covariance du bruit de processus $\delta_k \sim \mathcal{N}(0, R_k)$ (**R**obot / mouvement, taille $n \times n$).
  - **$Q_k$** = covariance du bruit de mesure $\epsilon_k \sim \mathcal{N}(0, Q_k)$ (**Q**apteur, taille $p \times p$).
- **Les 2 étapes de l'EKF :**
  1. **Prédiction :** entrées $(\hat{x}_k, \hat{\Sigma}_k, u_k, R_k)$ $\to$ utilise **$f$** (et **JAMAIS** $h$ !) et $A_k$ $\to$ sorties $(\hat{x}_{k+1|k}, \hat{\Sigma}_{k+1|k})$. **L'incertitude $\hat{\Sigma}$ augmente !**
  2. **Correction (Mesure) :** entrées $(\hat{x}_{k+1|k}, \hat{\Sigma}_{k+1|k}, z_{k+1}, Q_{k+1})$ $\to$ utilise **$h$**, $C_{k+1}$, le **résidu / innovation** $s_{k+1} = z_{k+1} - h(\hat{x}_{k+1|k})$ et le **gain de Kalman** $K_{k+1}$ (poids entre prédiction et capteur) $\to$ sorties $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$. **L'incertitude $\hat{\Sigma}$ diminue !**
- **Sortie $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ :** l'état est modélisé par une **loi Gaussienne**, entièrement décrite par sa moyenne et sa covariance (et le filtre est itératif) :
  - **$\hat{x}_{k+1}$ (moyenne)** = meilleure estimation de l'état.
  - **$\hat{\Sigma}_{k+1}$ (covariance)** = incertitude (**diagonale** = variance de chaque variable ; **hors diagonale** = corrélations entre erreurs).
- **Hypothèses de l'EKF :** (1) bruits $\delta_k, \epsilon_k$ Gaussiens de moyenne nulle, (2) état approximé par une Gaussienne, (3) $f$ et $h$ différentiables et assez lisses pour une linéarisation locale au 1er ordre.
- **KF vs EKF (Linéaire vs Non linéaire) :**
  1. KF = systèmes **linéaires** ($A_k x_k + B_k u_k$, $C_k x_k$) ; EKF = systèmes **non linéaires** ($f(x_k, u_k)$, $h(x_k)$).
  2. EKF utilise directement $f$ et $h$ pour prédire l'état et le résidu ($B_k$ disparaît).
  3. EKF linéarise à chaque étape via les **Jacobiennes $A_k = \frac{\partial f}{\partial x}$ et $C_{k+1} = \frac{\partial h}{\partial x}$** pour les covariances $\implies$ **approximatif / sous-optimal** (alors que KF est **optimal exact**).
- **Question piège 2025–2026 (Robot kidnappé, soulevé de 10 m) :** **NON, l'EKF ne converge généralement pas !** Il n'entretient qu'une seule Gaussienne (unimodale) autour de la fausse position, le saut de 10 m viole le modèle $f$, et la linéarisation ($C_k$) à 10 m de la réalité est complètement invalide *(il faudrait un filtre particulaire)*.

### Recette infaillible pour $f, h, A_k, C_k$
- **$A_k = \left.\frac{\partial f}{\partial x_k}\right|_{\hat{x}_{k|k}}$** ($n \times n$) : linéarise $f$ pour propager $\hat{\Sigma}$ (Prédiction).
- **$C_{k+1} = \left.\frac{\partial h}{\partial x_k}\right|_{\hat{x}_{k+1|k}}$** ($p \times n$) : linéarise $h$ pour calculer $K_{k+1}$ et mettre à jour $\hat{\Sigma}$ (Correction).
- **3 seules dérivées utiles :** $(\sin\theta)' = +\cos\theta$, $(\cos\theta)' = -\sin\theta$, $\big((l_x - q_x)^2\big)'_{q_x} = -2(l_x - q_x)$ *(ou $\frac{-(l_x - q_x)}{d}$ avec la racine)*.
- **Unicycle ($x = [q_x, q_y, q_\theta]^T$) :**
  $$A_k = \begin{bmatrix} 1 & 0 & -v_k\Delta t\sin q_{\theta,k} \\ 0 & 1 & v_k\Delta t\cos q_{\theta,k} \\ 0 & 0 & 1 \end{bmatrix}, \qquad C_k = \begin{bmatrix} -2(l_x - q_{x,k}) & -2(l_y - q_{y,k}) & \mathbf{0} \end{bmatrix}$$
- **Drone planaire ($x = [p_x, p_z, v_x, v_z, \theta, \omega]^T$, plan $X$-$Z$) :**
  $$A_k = \begin{bmatrix} 1 & 0 & \Delta t & 0 & 0 & 0 \\ 0 & 1 & 0 & \Delta t & 0 & 0 \\ 0 & 0 & 1 & 0 & -\frac{T_k}{m}\Delta t\cos\theta_k & 0 \\ 0 & 0 & 0 & 1 & -\frac{T_k}{m}\Delta t\sin\theta_k & 0 \\ 0 & 0 & 0 & 0 & 1 & \Delta t \\ 0 & 0 & 0 & 0 & 0 & 1 \end{bmatrix}, \quad C_k = \begin{bmatrix} -2(x_L - p_{x,k}) & -2(y_L - p_{z,k}) & \mathbf{0} & \mathbf{0} & \mathbf{0} & \mathbf{0} \end{bmatrix}$$

### Passer d'EKF à EKF-SLAM *(Carte connue vs Carte inconnue)*
1. **Augmenter l'état :** coller les coordonnées **inconnues** des $M$ amers à la fin : $x_k = [q_k^T,\; m_{1,x}, m_{1,y}, \dots]^T$ (taille $N + 2M$).
2. **Nouveau $f$ :** amers statiques $\implies m_{k+1} = m_k$ $\implies A_k = \begin{bmatrix} A_{r,k} & 0 \\ 0 & I_{2M} \end{bmatrix}$.
3. **Mesure $h$ :** même formule mathématique, **mais** les amers sont désormais des **variables d'état** $\implies C_k$ gagne des colonnes non nulles en $+2(m_x - q_x)$ et $+2(m_y - q_y)$ *(signe **`+`** opposé au robot !)*.
4. **Le pseudocode EKF ne change pas !**

---

## 4. BONUS EXPRESS (3 min = +3 à 5 pts !) : GraphSLAM & Élimination

> **Tombe dans 100 % des annales (Janv. 2024, Juin 2024, Janv. 2025, 2025–2026) !** C'est le chapitre le plus facile à apprendre en 3 minutes !

### 4.1 Qu'est-ce que GraphSLAM ?
- C'est une approche **SLAM hors ligne (*batch* / optimisation)** qui représente tout le problème SLAM sous forme d'un **graphe** :
  - **Nœuds :** toutes les poses du robot $q_0, q_1, \dots, q_K$ **et** tous les amers $m_1, \dots, m_L$.
  - **Arêtes (contraintes souples / « ressorts ») :**
    1. **Arêtes de mouvement** (traits pleins) entre poses consécutives $q_k \to q_{k+1}$ : $(q_{k+1} - f(q_k, u_k))^T R_k^{-1}(q_{k+1} - f(q_k, u_k))$.
    2. **Arêtes de mesure** (pointillés) entre une pose $q_k$ et un amer observé $m_j$ : $(z_k - h(q_k, m_j))^T Q_k^{-1}(z_k - h(q_k, m_j))$.
- **Objectif :** minimiser la somme de toutes ces contraintes (**moindres carrés non linéaires**) pour trouver la meilleure trajectoire complète et la meilleure carte en même temps.

### 4.2 GraphSLAM vs EKF-SLAM *(tombé en 2025–2026 Q4b — 1 pt !)*

| Critère | **EKF-SLAM** | **GraphSLAM** |
| :--- | :--- | :--- |
| **Quand ?** | **En ligne (*online*)** : incrémental à chaque instant $k$. | **Hors ligne (*offline / batch*)** : optimise tout le trajet d'un coup. |
| **Complexité (nb d'amers $M$)** | **Mauvaise ($O(M^2)$)** : matrice de covariance $\Sigma$ **dense**. | **Très bonne** : matrice d'information $\Omega$ **creuse (*sparse*)** (beaucoup de zéros). |
| **Réviser le passé** | **Non** : n'estime que la pose courante $q_k$. | **Oui** : garde toutes les poses $q_0 \dots q_K$ et corrige tout le passé (**fermeture de boucle**). |
| **Grand environnement + retour au départ ?** | ❌ | ✅ **GraphSLAM recommandé !** |

### 4.3 Matrice d'information $\Omega$ et vecteur d'information $\xi$ *(1 pt garanti !)*
- **Rôle :** deux structures de données qui stockent toutes les contraintes linéarisées du graphe. $\Omega = \Sigma^{-1}$ est l'inverse de la matrice de covariance (elle est **creuse** et **symétrique**).
- **Comment retrouver la carte et la trajectoire ?** Par la formule magique :
  $$\Sigma = \Omega^{-1}, \qquad \mathbf{\mu = \Omega^{-1}\xi}$$
- **Comment REMPLIR $\Omega$ et $\xi$ à partir du graphe (jeu de coloriage !) :**
  1. Mets tous les nœuds ($q_0, q_1, \dots, m_0, \dots$) en lignes et en colonnes de $\Omega$, et en lignes de $\xi$.
  2. **Règle d'or :** chaque arête entre deux nœuds $u$ et $v$ *(mouvement OU mesure)* **colorie (remplit) 4 cases dans $\Omega$** : $(u, u)$, $(v, v)$, $(u, v)$, $(v, u)$, **et 2 cases dans $\xi$** : $(u)$ et $(v)$ !
  3. Toutes les autres cases (nœuds sans arête directe entre eux) restent **blanches ($= 0$)** !

### 4.4 Élimination de variables (*Variable Elimination* — 1 à 2 pts garantis !)
- **Pourquoi & quand ?** Quand le robot revoit un même amer depuis plusieurs poses (fermeture de boucle), cet amer **crée un cycle** dans le graphe. On élimine alors cet amer $m_i$ (itérativement) pour supprimer les cycles et simplifier l'inversion de $\Omega$.
- **Les 3 étapes EXACTES pour éliminer un amer $m_i$ :**
  1. **Supprimer toutes les arêtes** entre $m_i$ et les poses qui le voyaient.
  2. **Relier directement entre elles** toutes les poses qui étaient connectées à $m_i$ *(si elles ne l'étaient pas déjà ! $\implies$ colorier ces nouvelles cases dans $\Omega$ !)*.
  3. **Supprimer le nœud $m_i$** du graphe, **supprimer la ligne et la colonne de $m_i$** dans $\Omega$, et **supprimer la ligne de $m_i$** dans $\xi$ !

**Mini-exemple (Annale 2025–2026 Q4c–d) :** 3 poses $q_1 - q_2 - q_3$, amer $L_1$ vu depuis $q_1$ et $q_3$ (crée un cycle !), amer $L_2$ vu depuis $q_2$.
- **Avant élimination :**
  - Dans $\Omega$ ($5 \times 5$, ordre $q_1, q_2, q_3, L_1, L_2$), les cases coloriées (`X`) sont : diagonale + $(q_1,q_2)$, $(q_2,q_3)$, $(q_1,L_1)$, $(q_3,L_1)$, $(q_2,L_2)$ *(et leurs symétriques)*. Dans $\xi$, toutes les 5 cases sont coloriées.
- **On élimine $L_1$ :**
  1. On coupe $(q_1, L_1)$ et $(q_3, L_1)$.
  2. $q_1$ et $q_3$ n'étaient pas reliés $\implies$ **on ajoute une arête directe $(q_1, q_3)$** sur le graphe **et on colorie les cases $(q_1, q_3)$ et $(q_3, q_1)$** dans $\Omega$ !
  3. On supprime la ligne et la colonne $L_1$ de $\Omega$ (qui devient $4 \times 4$ : $q_1, q_2, q_3, L_2$) et la ligne $L_1$ de $\xi$ ! *(Toutes les cases entre $q_1, q_2, q_3$ sont maintenant coloriées !)*

---

## 5. Check-list anti-erreurs « Spéciale Toi » (avant de rendre ta copie !)

1. **Matrice $C_k$ :** compte toujours le nombre de variables de $x_k$ avant de fermer le crochet `]` $\implies$ **n'oublie pas les colonnes `0`** (1 zéro pour l'unicycle, 4 zéros pour le drone) !
2. **Signe `-` dans $A_k$ :** mets bien le `-` **tout devant** (`-v_k sin(q_θ) Δt`, pas `v_k - sin(...)`), et rappelle-toi que sur le **drone**, les **deux** dérivées en $\theta_k$ (lignes 3 et 4) ont un signe **`-`** !
3. **Étape 1 (Prédiction) de l'EKF :** utilise **$f$ uniquement** — **jamais** le modèle de mesure $h$ !
4. **Drone planaire (coquilles de l'énoncé) :** $p_{x,k+1} = p_{x,k} + v_{\mathbf{x},k}\Delta t$, $p_{z,k+1} = p_{z,k} + v_{\mathbf{z},k}\Delta t$, et dans $h(x_k)$ c'est $(y_L - \mathbf{p_{z,k}})^2$ (pas $p_y$ !).
5. **Notations :** **$R_k$ = Robot** (processus), **$Q_k$ = Qapteur** (mesure) ; **EKF / KF** (pas EFK) ; **RRT / RRT\*** (pas RTT).
6. **Polynômes :** mets bien les petits points $\dot{q}$ sur les dérivées, vérifie tes valeurs en $t = 0$, $t = t_1$ et $t = t_f$, et précise ta variable de temps relatif $\alpha = t - t_1$ si tu l'utilises !

> **Respire un bon coup : tu as fait un super travail sur tous les thèmes, tu as les méthodes et les réflexes. Dors bien cette nuit et bon courage pour demain, tu vas assurer !**
