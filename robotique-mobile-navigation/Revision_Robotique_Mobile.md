# Guide de Révision Complet — Robotique Mobile et Navigation (M2 IAFA)

> **Objectif :** Réussir le contrôle terminal de **Marco Cognetti** (2h, 4 exercices indépendants sur 20 points) **en partant totalement de zéro**.
>
> **Bonne nouvelle :** D'après les 3 annales ([Janvier 2024](./annale/2401-mobRobNavExam_fr_text.pdf), [Juin 2024](./annale/2406-mobRobNavExam_fr_text.pdf), [Janvier 2025](./annale/2501-mobRobNavExam-fr-red-text.pdf)), **il n'y a aucune question sur ROS/TP**, et **les 4 mêmes thèmes tombent chaque année**.

## Sommaire du cours de révision
- **Partie 0 — Introduction générale (Spécial Grand Débutant)** *(ci-dessous)*
- **Partie 1 — Planification de trajectoires : Polynômes & Mélange Parabolique (3,5 à 8 pts)** *(ci-dessous)*
- *Partie 2 — Planification de mouvement : PRM, RRT, RRT\* & Champs de potentiel (3 à 6 pts) (à venir)*
- *Partie 3 — Localisation : Filtre de Kalman, EKF & EKF-SLAM (5 à 9 pts) (à venir)*
- *Partie 4 — GraphSLAM & Élimination de variables (2 à 5,5 pts) (à venir)*

---

# Partie 0 : Introduction générale (en partant de zéro)

*Sources du cours : [MRN-Intro.pdf](./cours/MRN-Intro.pdf)*

## 1. C'est quoi un robot, et pourquoi « robotique mobile » ?

En robotique, la définition la plus simple d'un **robot** est :
> **Une machine qui connecte intelligemment la perception (ce qu'elle capte) à l'action (comment elle bouge).**

Historiquement, dans les usines, on utilisait surtout des **bras manipulateurs** vissés au sol :
- Ils sont composés de **segments rigides** (*links*, comme les os de ton bras) et d'**articulations mobiles** (*joints*, comme ton épaule ou ton coude, animés par des moteurs).
- **Leur limite :** comme leur base est fixée au sol, leur zone d'action (*workspace*) est minuscule.

La **robotique mobile** consiste à détacher le robot du sol (avec des **roues**, des **pattes**, ou des **hélices** comme un drone) pour qu'il puisse se déplacer librement dans :
- des **environnements structurés** (entrepôts, hôpitaux, maisons — ex. aspirateur Roomba),
- des **environnements non structurés** (forêts, décombres, planète Mars — appelés *field robots*).

---

## 2. Comment fonctionne un robot ? (Les 4 organes)

Imagine que tu marches dans une pièce pour aller chercher une tasse sur une table. Un robot fonctionne exactement comme un humain, en **boucle fermée** ([MRN-Intro.pdf, p. 30](./cours/MRN-Intro.pdf)) :

```text
                +-------------------------------+
                |  4. SUPERVISION / PLANIF.     |  <-- Le "Cerveau" (décide où aller)
                +---------------+---------------+
                                | Commandes (u)
                                v
+---------------+       +-------+---------------+       +-------------------+
| 3. CAPTEURS   |       | 2. ACTIONNEURS        | ----> | 1. MÉCANIQUE      |
| (Yeux/Oreilles|       | (Muscles / Moteurs)   |       | (Roues, châssis)  |
+-------+-------+       +-----------------------+       +---------+---------+
        ^                                                         |
        | Mesures (z)                                             v
        +-------------------- ENVIRONNEMENT <---------------------+
```

1. **Unité mécanique** : le corps physique (châssis, roues, hélices, articulations).
2. **Actionneurs (*Actuators*)** : les moteurs. On leur envoie des **entrées de commande** (souvent notées $u$, par exemple : *"avance à $2\text{ m/s}$ et tourne à $0.5\text{ rad/s}$"*).
3. **Capteurs (*Sensors*)** : les sens du robot pour observer le monde ou lui-même (caméra, laser LiDAR qui mesure la distance aux murs, GPS, compte-tours des roues). On note souvent les mesures $z$.
   - **Problème fondamental :** dans la vraie vie, les roues patinent un peu sur le sol et les capteurs ne sont jamais précis à 100 %. Il y a toujours de petites erreurs aléatoires qu'on appelle le **bruit (*noise*)**.
4. **Supervision / Navigation** : les algorithmes informatiques qui réfléchissent à partir des capteurs pour commander les moteurs.

---

## 3. C'est quoi « Naviguer » ? (Les 4 questions = les 4 exos de l'examen !)

Pour qu'un robot aille tout seul d'un point de départ à un objectif sans se perdre ni foncer dans un mur, son "cerveau" doit résoudre **4 problèmes**, qui correspondent **exactement aux 4 exercices de ton examen** :

| Question que se pose le robot | Nom en robotique | Algorithmes de ton cours | Poids à l'examen |
| :--- | :--- | :--- | :--- |
| **1. « Où suis-je sur la carte ? »** *(j'ai le plan du bâtiment, mais mes roues glissent et mon laser est un peu flou)* | **Localisation** (*State Estimation*) | **Filtre de Kalman (KF)** et **Kalman Étendu (EKF)** | **5 à 9 pts** |
| **2. « Où suis-je ET à quoi ressemble ce lieu inconnu ? »** *(on me lâche sans carte !)* | **SLAM** (*Simultaneous Localization And Mapping*) | **EKF-SLAM** et **GraphSLAM** | **2 à 5,5 pts** |
| **3. « Par où passer pour éviter les obstacles ? »** *(tracer l'itinéraire sur la carte)* | **Planification de mouvement / chemin** (*Motion / Path Planning*) | **PRM**, **RRT**, **RRT\***, **Champs de potentiel** | **3 à 6 pts** |
| **4. « Comment accélérer puis freiner en douceur ? »** *(gérer le chronomètre et la vitesse des moteurs)* | **Planification de trajectoire** (*Trajectory Planning*) | **Polynômes** et **Mélange parabolique** (*Parabolic Blending*) | **3,5 à 8 pts** |

---

## 4. La boîte à outils « Zéro Panique » (vocabulaire & maths de base)

Avant d'attaquer la Partie 1, voici les **4 seules notions de physique/maths** dont tu as besoin maintenant, expliquées simplement.

### A. Repère du monde ($\mathcal{W}$) vs Repère du robot ($\mathcal{B}$)
- **Repère inertiel / Monde $\mathcal{W}$ (*World*)** : c'est une règle graduée fixe collée au sol de la pièce (axe $X$ vers la droite, axe $Y$ vers le haut). Il ne bouge jamais.
- **Configuration / État d'un robot ($q$ ou $x$)** : c'est la "fiche d'identité" de la situation du robot à un instant donné.
  - Exemple pour un robot à roues au sol : il suffit de **3 nombres** $x = [q_x, q_y, q_\theta]^T$ : sa position $(q_x, q_y)$ dans la pièce et son angle d'orientation $q_\theta$ (la direction vers laquelle il regarde).
  - Parfois, pour un drone par exemple, on ajoute aussi ses vitesses dans l'état !

### B. Position, Vitesse et Accélération (et le point au-dessus des lettres !)
En robotique, la lettre $t$ désigne le **temps** (en secondes). Pour gagner de la place, les physiciens mettent des **petits points au-dessus d'une lettre** pour parler de la vitesse et de l'accélération :
- **$q(t)$** *(aucun point)* = la **position** à l'instant $t$ (en mètres $\text{m}$, ou en degrés $\text{deg}$ pour l'angle d'un moteur). *C'est le compteur kilométrique de la voiture.*
- **$\dot{q}(t)$** *(1 point au-dessus, se lit « q point »)* = la **vitesse** à l'instant $t$ (en $\text{m/s}$ ou $\text{deg/s}$). C'est la **dérivée** de la position par rapport au temps. *Si le robot est à l'arrêt (« au repos »), alors $\dot{q}(t) = 0$.*
- **$\ddot{q}(t)$** *(2 points au-dessus, se lit « q deux points »)* = l'**accélération** à l'instant $t$ (en $\text{m/s}^2$ ou $\text{deg/s}^2$). C'est la **dérivée** de la vitesse. *Si le robot roule à vitesse constante, il n'accélère plus, donc $\ddot{q}(t) = 0$.*

### C. Comment dériver un polynôme en 10 secondes ?
Un **polynôme**, c'est juste une addition de puissances de $t$ avec des nombres devant (appelés **coefficients** $a_0, a_1, a_2, a_3$) :
- Degré 1 (**linéaire** = une droite, 2 coefficients) : $q(t) = a_0 + a_1 t$
- Degré 2 (**quadratique / parabolique** = une parabole, 3 coefficients) : $q(t) = a_0 + a_1 t + a_2 t^2$
- Degré 3 (**cubique**, 4 coefficients) : $q(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$

**La règle unique pour dériver :**
1. Une constante toute seule (comme $a_0$) **disparaît** (devient $0$).
2. $a_1 t$ devient tout simplement **$a_1$**.
3. Pour une puissance $t^n$, l'exposant $n$ descend devant en multiplication et perd $1$ :
   - $(t^2)' = 2t$
   - $(t^3)' = 3t^2$

**Exemple concret à garder sous les yeux :**
Supposons que $q(t) = 5 + 3t + 4t^2 + 2t^3$.
- **Position $q(t)$** $= 5 + 3t + 4t^2 + 2t^3$
  - *Astuce magique à $t = 0$* : tous les termes avec $t$ valent $0$, donc **$q(0) = 5$** (c'est toujours le 1er nombre $a_0$ !).
- **Vitesse $\dot{q}(t)$** $= 3 + 4 \times (2t) + 2 \times (3t^2) = 3 + 8t + 6t^2$
  - *Astuce magique à $t = 0$* : tous les termes avec $t$ valent $0$, donc **$\dot{q}(0) = 3$** (c'est toujours le 2ème nombre $a_1$ !).
- **Accélération $\ddot{q}(t)$** $= 8 + 6 \times (2t) = 8 + 12t$
  - *Astuce magique à $t = 0$* : **$\ddot{q}(0) = 8$** (c'est toujours $2 \times a_2$ !).

Tu viens d'apprendre **tout le bagage mathématique** nécessaire pour réussir l'exercice de planification de trajectoires de l'examen !

---

# Partie 1 : Planification de trajectoires (3,5 à 8 pts / 20)

*Source du cours : [MRN-03-det-planning-new.pdf](./cours/MRN-03-det-planning-new.pdf)*

> **Rappel de consigne d'examen :** Toujours expliquer ses notations et détailler toutes les étapes de calcul sur la copie.

## 1. Les questions de cours incontournables

### Question type 1 : Pourquoi la planification est-elle importante ? Quelle différence entre *Planification de chemin/mouvement* et *Planification de trajectoire* ?
- **Pourquoi planifier ?** Pour permettre à un robot d'atteindre autonomement un but en respectant les contraintes de sa tâche, les limites physiques de ses moteurs (vitesse/accélération max) et la sécurité (éviter les collisions).
- **Planification de chemin / mouvement (*Path / Motion planning*, ex : RRT, PRM)** :
  - Génère uniquement un **chemin géométrique** dans l'espace (une courbe reliant A à B sans toucher les obstacles), **sans notion de temps**.
  - *Avantage :* gère très bien l'évitement d'obstacles. *Conséquence :* ne dit pas à quelle vitesse ni à quel instant passer en chaque point.
- **Planification de trajectoire (*Trajectory planning*, ex : polynômes)** :
  - C'est un **chemin géométrique + une loi horaire (*timing law*)**, c'est-à-dire l'évolution de la position en fonction du temps $q(t)$ (et donc des vitesses $\dot{q}(t)$ et accélérations $\ddot{q}(t)$).
  - *Avantage :* garantit un mouvement fluide, contrôlable par les moteurs sans secousses infinies. *Inconvénient :* les polynômes seuls **ne prennent pas en compte les obstacles** ni les limites max des articulations.

### Question type 2 : Espace de configuration vs Espace Cartésien
- **Espace de configuration ($\mathcal{C}$)** : l'espace de toutes les configurations $q$ possibles du robot (par exemple l'espace des angles $[q_1, q_2]^T$ de ses articulations/roues). Il se divise en :
  - **Espace libre ($\mathcal{C}_{free}$)** : les configurations sans collision.
  - **Espace des obstacles ($\mathcal{C}_{obs}$)** : les configurations où le robot touche un obstacle ou se percute lui-même.
  - *Avantages de planifier dans $\mathcal{C}$ :* pas de blocages mathématiques (**pas de singularités**) et pas besoin de calcul géométrique inverse compliqué (*Inverse Kinematics - IK*) en temps réel.
  - *Inconvénient :* difficile à visualiser pour un humain, et le bout du robot ne suit pas forcément une ligne droite dans la pièce.
- **Espace Cartésien (ou opérationnel)** : l'espace physique 2D ou 3D $(x, y, z)$ du monde dans lequel se déplace l'outil du robot (ex : sa pince ou son centre).
  - *Exemple de problème en espace Cartésien :* demander à un bras robotique de souder en ligne droite de $(x_A, y_A, z_A)$ à $(x_B, y_B, z_B)$, ou faire suivre une courbe $(x(t), y(t))$ à un drone.
  - *Avantage :* très naturel et facile à visualiser.
  - *Inconvénients :* nécessite un solveur de **cinématique inverse (IK)** (traduire $(x,y,z)$ en angles moteurs, coûteux en calcul) et le robot risque de rencontrer des **singularités**.

---

## 2. Méthode 1 : Planifier une trajectoire en raccordant deux polynômes

### Le principe général
À l'examen, Marco Cognetti te demande presque toujours de construire une trajectoire en **2 morceaux** qui se suivent :
- **Segment 1** de $t = 0\text{ s}$ à $t = 1\text{ s}$ : un premier polynôme $q_1(t)$ (avec des coefficients $a_0, a_1, \dots$).
- **Segment 2** de $t = 1\text{ s}$ à $t = 2\text{ s}$ : un second polynôme $q_2$ (avec des coefficients $b_0, b_1, \dots$).

> **L'astuce officielle du cours (le temps relatif $\tau$) :**
> Pour le Segment 2 qui va de $t = 1\text{ s}$ à $t = 2\text{ s}$, au lieu de garder $t$, on pose sur sa copie :
> $$\tau = t - 1 \quad \text{avec } \tau \in [0, 1]$$
> Pourquoi c'est génial ?
> - Au moment du raccord ($t = 1\text{ s}$), on a **$\tau = 0$** !
> - À la fin du mouvement ($t = 2\text{ s}$), on a **$\tau = 1$** !
> Les calculs deviennent des additions d'école primaire.

### Que veut dire « trajectoire continue en position et en vitesse » ?
Au moment précis où l'on passe du Segment 1 au Segment 2 (à $t = 1\text{ s}$, donc $\tau = 0$) :
- **Continue en position** = le robot ne se téléporte pas ! La fin du segment 1 touche le début du segment 2 :
  $$q_1(1) = q_2(0)$$
- **Continue en vitesse** = pas de choc brutal de vitesse ! La vitesse à la fin du segment 1 est égale à la vitesse au début du segment 2 :
  $$\dot{q}_1(1) = \dot{q}_2(0)$$

*(Règle de vérification rapide : s'il y a **6 coefficients inconnus** au total, l'énoncé te donnera toujours **6 contraintes** = 6 équations !)*

---

### Exercice d'annale corrigé en détail — Janvier 2024, Question 1(a) (2,5 pts)

> **Énoncé officiel :** *Une trajectoire, composée de deux polynômes, doit être planifiée pour une articulation d'un robot mobile : un polynôme linéaire à coefficients $a_0, a_1$ puis, à $t = 1\text{ s}$, un polynôme cubique à coefficients $b_0, b_1, b_2, b_3$. L'articulation doit passer de $6\text{ deg}$ à $t = 0\text{ s}$ à $7\text{ deg}$ à $t = 2\text{ s}$. La vitesse initiale est de $2$ tandis que la vitesse finale est de $-2$. La trajectoire doit être continue en position et en vitesse. Trouvez les coefficients $a_0, a_1, b_0, b_1, b_2, b_3$.*

*(Remarque : puisqu'on planifie l'angle d'une articulation, ce problème est défini dans l'**espace de configuration** !)*

#### Étape 1 : Écrire proprement les deux polynômes et leurs vitesses (dérivées)
- **Segment 1** pour $t \in [0, 1]$ (polynôme linéaire = degré 1) :
  $$q_1(t) = a_0 + a_1 t$$
  $$\dot{q}_1(t) = a_1$$
- **Segment 2** en posant le temps relatif $\tau = t - 1 \in [0, 1]$ pour $t \in [1, 2]$ (polynôme cubique = degré 3) :
  $$q_2(\tau) = b_0 + b_1 \tau + b_2 \tau^2 + b_3 \tau^3$$
  $$\dot{q}_2(\tau) = b_1 + 2 b_2 \tau + 3 b_3 \tau^2$$

#### Étape 2 : Utiliser les conditions initiales (à $t = 0$)
- Position initiale $= 6$ :
  $$q_1(0) = a_0 + a_1(0) = 6 \implies \mathbf{a_0 = 6}$$
- Vitesse initiale $= 2$ :
  $$\dot{q}_1(0) = a_1 = 2 \implies \mathbf{a_1 = 2}$$
Le premier polynôme est déjà entièrement connu : $q_1(t) = 6 + 2t$ et $\dot{q}_1(t) = 2$.

#### Étape 3 : Utiliser la continuité au raccord ($t = 1\text{ s}$, soit $\tau = 0$)
À la fin du segment 1 ($t = 1$), le robot est à la position $q_1(1) = 6 + 2(1) = 8$, avec la vitesse $\dot{q}_1(1) = 2$.
Le segment 2 démarre en $\tau = 0$ avec ces mêmes valeurs :
- Continuité en position :
  $$q_2(0) = q_1(1) \implies b_0 = 8 \implies \mathbf{b_0 = 8}$$
- Continuité en vitesse :
  $$\dot{q}_2(0) = \dot{q}_1(1) \implies b_1 = 2 \implies \mathbf{b_1 = 2}$$

#### Étape 4 : Utiliser les conditions finales ($t = 2\text{ s}$, soit $\tau = 1$)
Il ne reste plus que $b_2$ et $b_3$ à trouver ! On remplace $\tau = 1$, $b_0 = 8$ et $b_1 = 2$ :
- Position finale $= 7$ :
  $$q_2(1) = b_0 + b_1(1) + b_2(1)^2 + b_3(1)^3 = 7$$
  $$8 + 2 + b_2 + b_3 = 7 \implies b_2 + b_3 = -3 \quad \text{(Équation A)}$$
- Vitesse finale $= -2$ :
  $$\dot{q}_2(1) = b_1 + 2b_2(1) + 3b_3(1)^2 = -2$$
  $$2 + 2b_2 + 3b_3 = -2 \implies 2b_2 + 3b_3 = -4 \quad \text{(Équation B)}$$

#### Étape 5 : Résoudre les 2 petites équations
- Avec l'Équation A, on isole $b_2$ :
  $$b_2 = -3 - b_3$$
- On remplace $b_2$ dans l'Équation B :
  $$2(-3 - b_3) + 3b_3 = -4$$
  $$-6 - 2b_3 + 3b_3 = -4 \implies -6 + b_3 = -4 \implies \mathbf{b_3 = 2}$$
- On revient calculer $b_2$ :
  $$b_2 = -3 - 2 \implies \mathbf{b_2 = -5}$$

**Conclusion à encadrer sur la copie :**
$$a_0 = 6, \quad a_1 = 2, \quad b_0 = 8, \quad b_1 = 2, \quad b_2 = -5, \quad b_3 = 2$$
*(Avec $q_1(t) = 6 + 2t$ sur $[0,1]$ et $q_2(t) = 8 + 2(t-1) - 5(t-1)^2 + 2(t-1)^3$ sur $[1,2]$).*

---

## 3. Méthode 2 : Le Mélange Parabolique (*Parabolic Blending*)

*Tombé en Juin 2024 (4 pts) et en Janvier 2025 (4,5 pts) !*

### L'intuition physique (pourquoi cet algorithme existe ?)
Souvent en robotique (ex: un tapis roulant, un bras qui transporte un verre d'eau, un chariot d'entrepôt), on veut que le robot se déplace à une **vitesse de croisière constante $\omega$** pendant la majeure partie du trajet.

Mais si on trace juste une ligne droite de $q_0$ à $q_f$, le robot devrait passer instantanément de $0\text{ m/s}$ à $\omega\text{ m/s}$ à $t=0$ : cela demanderait une **accélération infinie** (impossible pour un vrai moteur !).

**La solution du *Parabolic Blending* :** on découpe le trajet total $[0, t_f]$ en **3 phases** (en supposant que le robot **part à l'arrêt** $\dot{q}(0)=0$ et **finit à l'arrêt** $\dot{q}(t_f)=0$) :

```text
Position q(t)                                 Vitesse q_point(t) (profil trapézoïdal !)
  q_f |                 . - - B---              w |       A-----------B
      |               /                         |      /             \
      |             /  (droite vitesse w)       |     /               \
      |           A                             |    /                 \
  q_0 |   _ . - '                               0 +-----------------------> Temps t
      +-----------------------> Temps t           0      t_b       t_f-t_b  t_f
      0      t_b       t_f-t_b  t_f
        (parabole)          (parabole)
```

1. **Phase 1 : Accélération douce de $0$ à $t_b$ (jusqu'au point $A$)**
   - $t_b$ s'appelle le **temps de mélange (*blending time*)** : c'est la durée pendant laquelle le robot accélère.
   - L'accélération est constante et vaut $c = \frac{\omega}{t_b}$ (pour passer de la vitesse $0$ à la vitesse $\omega$ en $t_b$ secondes).
   - Équations sur $[0, t_b]$ :
     $$q(t) = q_0 + \frac{1}{2} c t^2, \qquad \dot{q}(t) = c t, \qquad \ddot{q}(t) = c$$
   - Au point $A$ ($t = t_b$), comme $c = \frac{\omega}{t_b}$, la position atteinte vaut :
     $$q_A = q_0 + \frac{1}{2} \left(\frac{\omega}{t_b}\right) t_b^2 = q_0 + \frac{1}{2}\omega t_b$$

2. **Phase 2 : Vitesse constante $\omega$ entre $A$ et $B$, sur $[t_b, t_f - t_b]$**
   - Cette phase dure $(t_f - t_b) - t_b = (t_f - 2t_b)$ secondes.
   - Équations sur $[t_b, t_f - t_b]$ :
     $$q(t) = q_A + \omega(t - t_b), \qquad \dot{q}(t) = \omega, \qquad \ddot{q}(t) = 0$$
   - Au point $B$ ($t = t_f - t_b$), la position vaut :
     $$q_B = q_A + \omega(t_f - 2t_b)$$

3. **Phase 3 : Freinage doux symétrique de $B$ à la fin, sur $[t_f - t_b, t_f]$**
   - Même parabole qu'au départ mais inversée (accélération négative $-\frac{\omega}{t_b}$) pour s'arrêter pile en $q_f$ à vitesse nulle :
     $$q(t) = q_f - \frac{\omega}{2t_b}(t_f - t)^2, \qquad \dot{q}(t) = \frac{\omega}{t_b}(t_f - t), \qquad \ddot{q}(t) = -\frac{\omega}{t_b}$$

### Comment retrouver la formule de $t_b$ le jour de l'examen ? (2,5 pts en Janvier 2025 !)
- **Ce qu'il faut connaître sur la trajectoire pour calculer $t_b$ :** la position initiale $q_0$, la position finale $q_f$, le temps final $t_f$, et la vitesse constante souhaitée $\omega$ (avec l'hypothèse départ et arrivée au repos : $\dot{q}_0 = \dot{q}_f = 0$).
- **Démonstration en 3 lignes :**
  Par symétrie entre l'accélération et le freinage, la distance parcourue pendant le freinage (Phase 3) est la même que pendant l'accélération (Phase 1), soit $(q_A - q_0) = \frac{1}{2}\omega t_b$.
  On additionne donc la position de départ + les 3 gains de position :
  $$q_f = q_0 + \underbrace{\frac{1}{2}\omega t_b}_{\text{Phase 1}} + \underbrace{\omega(t_f - 2t_b)}_{\text{Phase 2}} + \underbrace{\frac{1}{2}\omega t_b}_{\text{Phase 3}}$$
  Comme $\frac{1}{2}\omega t_b + \frac{1}{2}\omega t_b = \omega t_b$, on simplifie :
  $$q_f = q_0 + \omega t_b + \omega t_f - 2\omega t_b = q_0 + \omega t_f - \omega t_b$$
  On passe $\omega t_b$ à gauche et $q_f$ à droite, puis on divise par $\omega$ :
  $$\boxed{t_b = \frac{q_0 - q_f + \omega t_f}{\omega}}$$

### Les 3 pièges classiques à connaître absolument :
1. **Astuce pour ne JAMAIS oublier la formule de $t_b$ (3 phases) :**
   Remarque que :
   $$t_b = \frac{q_0 - q_f + \omega t_f}{\omega} = t_f - \frac{q_f - q_0}{\omega}$$
   *Sens physique immédiat :* $\frac{q_f - q_0}{\omega}$ est le temps qu'il faudrait si le robot roulait tout le temps à $\omega$. La différence avec $t_f$, c'est le "rab de temps" utilisé exactement pour accélérer et freiner ($t_b$) !
2. **Condition de validité physique de $t_b$ :**
   Il faut obligatoirement que **$0 < t_b \le \frac{t_f}{2}$** !
   - Si tu trouves $t_b \le 0$ : c'est **irréalisable** ! La vitesse $\omega$ est trop lente pour parcourir la distance $(q_f - q_0)$ dans le temps imparti $t_f$ (même sans prendre le temps d'accélérer).
   - Si tu trouves $t_b > \frac{t_f}{2}$ : c'est **irréalisable** ! Le robot devrait commencer à freiner avant même d'avoir fini d'accélérer ($t_f - t_b < t_b$).
3. **Et si l'énoncé impose une vitesse de départ $\dot{q}_0 \neq 0$ ou une vitesse finale $\dot{q}_f \neq 0$ ?** *(Piège de Janvier 2025, Q2d)*
   - Le *Parabolic Blending* classique du cours **suppose que le robot part du repos ($\dot{q}_0 = 0$) et s'arrête au repos ($\dot{q}_f = 0$)** avec deux paraboles symétriques de même durée $t_b$. Il **ne peut donc pas** satisfaire tel quel des contraintes avec vitesses initiale/finale quelconques non nulles !

### ATTENTION — Variante tombée en Juin 2024 (Question 2 — 4 pts) : le cas à **2 phases seulement** (sans freinage final) !
Regarde toujours bien la **figure** de l'énoncé ! En [Juin 2024](./annale/2406-mobRobNavExam_fr_text.pdf), le graphique ne contenait que **2 morceaux** :
1. **Parabole d'accélération** de $0$ à $t_b$ (point $A$) : $x_1(t) = a_0 + a_1 t + a_2 t^2$ (départ au repos $x_0 = 4\text{ m}$, $\dot{x}_0 = 0$).
2. **Segment droit $AB$** de $t_b$ directement jusqu'à la fin $t_f = 5\text{ s}$ à vitesse constante $\omega = 2\text{ m/s}$, arrivant en $x_f = 12\text{ m}$ (**sans freiner à la fin !**).

**Méthode pas-à-pas (corrigé complet de Juin 2024 Q2) :**
1. **Conditions initiales à $t=0$ :**
   - $x_1(0) = a_0 = 4$
   - $\dot{x}_1(0) = a_1 = 0$
   $\implies x_1(t) = 4 + a_2 t^2$ et $\dot{x}_1(t) = 2 a_2 t$.
2. **Continuité en vitesse au point $A$ ($t = t_b$) :**
   - À $t = t_b$, la vitesse atteint $\omega = 2\text{ m/s}$ :
     $$\dot{x}_1(t_b) = 2 a_2 t_b = 2 \implies a_2 t_b = 1 \implies a_2 = \frac{1}{t_b}$$
   - On remplace $a_2 = \frac{1}{t_b}$ dans $x_1(t_b)$ pour avoir la position au point $A$ :
     $$x_A = x_1(t_b) = 4 + \left(\frac{1}{t_b}\right) t_b^2 = 4 + t_b$$
3. **Équation du segment droit $AB$ ($t \in [t_b, t_f]$) :**
   - Il part de $x_A$ à l'instant $t_b$ avec la vitesse constante $2$ :
     $$x_2(t) = x_A + 2(t - t_b) = (4 + t_b) + 2(t - t_b) = 4 + 2t - t_b$$
4. **Condition finale à $t = t_f = 5\text{ s}$ ($x_f = 12\text{ m}$) :**
   $$x_2(5) = 4 + 2(5) - t_b = 12 \implies 14 - t_b = 12 \implies \mathbf{t_b = 2\text{ s}}$$
   Et donc $\mathbf{a_2} = \frac{1}{t_b} = \mathbf{0{,}5}$ ! *(Vérification : $0 < t_b = 2 \le t_f = 5$, donc parfaitement réalisable !)*
5. **Question 2(b) — Et si $t_f = 1\text{ s}$ ?**
   - On refait la même ligne avec $t_f = 1$ :
     $$x_2(1) = 4 + 2(1) - t_b = 12 \implies 6 - t_b = 12 \implies \mathbf{t_b = -6\text{ s}}$$
   - **Réponse attendue :** Mathématiquement il existe une solution ($t_b = -6\text{ s}$, $a_2 = -1/6$), **MAIS elle n'est pas réalisable physiquement** car un temps de mélange ne peut pas être négatif ($t_b$ doit être dans $]0, t_f]$). Intuitivement, en roulant au maximum à $2\text{ m/s}$ pendant $1\text{ s}$, on ne peut parcourir au plus que $2\text{ m}$ : impossible d'en parcourir $8\text{ m}$ !

---

## 3 bis. Le Bang-Coast-Bang (BCB) — Profil de vitesse trapézoïdal

*Source du cours : [MRN-03-det-planning-new.pdf, p. 41-46](./cours/MRN-03-det-planning-new.pdf) — Pas encore tombé dans les 3 annales, mais présent avec un exercice type dans les slides !*

### L'idée : c'est le jumeau du *Parabolic Blending* !
La forme des courbes est **exactement la même** (vitesse en trapèze, position en parabole–droite–parabole). Le nom **Bang-Coast-Bang** décrit simplement les 3 phases d'accélération du moteur :
1. **Bang ($t \in [0, T_s]$)** : accélération maximale constante **$+a_{\max}$** pour passer de $0$ à $v_{\max}$.
2. **Coast ($t \in [T_s, T - T_s]$)** : on « roule en croisière » à vitesse maximale constante **$v_{\max}$** (accélération $= 0$).
3. **Bang ($t \in [T - T_s, T]$)** : freinage maximal constant **$-a_{\max}$** pour revenir à $0$ à la position $L$.

### La seule différence avec le *Parabolic Blending* : ce qu'on connaît vs ce qu'on cherche !
- En **Parabolic Blending**, on te donne le temps total $t_f$ et la vitesse $\omega$, et tu cherches $t_b$ (et l'accélération $c$).
- En **Bang-Coast-Bang**, on te donne les limites du robot **$v_{\max}$**, **$a_{\max}$** et la distance **$L$**, et tu cherches le **temps d'accélération $T_s$** et la **durée totale $T$** :

$$\boxed{T_s = \frac{v_{\max}}{a_{\max}}} \qquad \text{et} \qquad v_{\max}(T - T_s) = L \implies \boxed{T = \frac{L}{v_{\max}} + T_s = \frac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}}}$$

### Les 3 équations de position $\sigma(t)$ (en partant de $\sigma(0)=0$, vitesse $0$) :
- **Phase 1 ($t \in [0, T_s]$) :** $\sigma(t) = \dfrac{a_{\max} t^2}{2}$
- **Phase 2 ($t \in [T_s, T - T_s]$) :** $\sigma(t) = v_{\max} t - \dfrac{v_{\max}^2}{2 a_{\max}}$
- **Phase 3 ($t \in [T - T_s, T]$) :** $\sigma(t) = -\dfrac{a_{\max}(t - T)^2}{2} + v_{\max} T - \dfrac{v_{\max}^2}{a_{\max}}$

### Exemple officiel du cours ([MRN-03-det-planning-new.pdf, p. 46](./cours/MRN-03-det-planning-new.pdf))
> **Énoncé :** On veut planifier une articulation en Bang-Coast-Bang avec $L = 2\text{ rad}$, $v_{\max} = 2\text{ rad/s}$ et $a_{\max} = 1\text{ rad/s}^2$. Trouver $T_s$ et $T$.
- $T_s = \dfrac{v_{\max}}{a_{\max}} = \dfrac{2}{1} = \mathbf{2\text{ s}}$
- $T = \dfrac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}} = \dfrac{2 \times 1 + 2^2}{1 \times 2} = \dfrac{6}{2} = \mathbf{3\text{ s}}$
*(Remarque physique bonus : ici $2T_s = 4\text{ s} > T = 3\text{ s}$, ce qui signifie en pratique que la distance $L$ est trop courte pour atteindre vraiment $v_{\max}$ — on passerait en « Bang-Bang » triangulaire sans phase Coast. Dans ses slides, le prof applique néanmoins directement les deux formules encadrées ci-dessus).*

---

## 4. Polynômes cubique et quintique (sur 1 seul segment) + Avantages / Inconvénients

*Utile si l'examen demande un seul segment au lieu de deux (exemples p. 18-24 et 47-54 de [MRN-03-det-planning-new.pdf](./cours/MRN-03-det-planning-new.pdf)) :*

- **Polynôme cubique (degré 3)** : $q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3$
  - **4 coefficients** $\implies$ permet d'imposer **4 contraintes** : position initiale, position finale, vitesse initiale, vitesse finale.
- **Polynôme quintique (degré 5)** : $q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3 + c_4 t^4 + c_5 t^5$
  - **6 coefficients** $\implies$ permet d'imposer **6 contraintes** : position, vitesse **et accélération** initiales et finales (continuité $C^2$).
  - *Cas particulier utile (départ et arrivée avec vitesse et accélération nulles, en posant $\tau = t/T \in [0,1]$) :*
    $$q(\tau) = q_0 + (q_f - q_0)\,(6\tau^5 - 15\tau^4 + 10\tau^3)$$
- **Avantage et inconvénients des trajectoires polynomiales (slide 24) :**
  - *Avantage :* méthode mathématiquement très simple et rapide à calculer.
  - *Inconvénients :*
    1. Les **limites articulaires / moteurs** (vitesse max, couple max) ne sont pas incluses (aucun contrôle direct dessus).
    2. Plus le **degré du polynôme** augmente, plus les **pics des dérivées** (vitesse/accélération) deviennent élevés.
    3. Les **obstacles ne sont pas pris en compte**.
- **Bonus théorique — Décomposition espace-temps (slide 11) :**
  Si un chemin géométrique est paramétré par $p(s)$ et qu'on applique une loi horaire $s = s(t)$ :
  $$\dot{p}(t) = \frac{dp}{ds}\dot{s}, \qquad \ddot{p}(t) = \frac{dp}{ds}\ddot{s} + \frac{d^2 p}{ds^2}\dot{s}^2$$

---

## 5. Checklist exhaustive de révision — Partie 1

- [ ] Définir la planification et expliquer pourquoi elle est importante en robotique.
- [ ] Distinguer *Path / Motion planning* (géométrie + obstacles, ex. RRT) vs *Trajectory planning* (chemin + loi horaire $q(t)$, ex. polynômes).
- [ ] Définir *Configuration*, *Espace de configuration* ($\mathcal{C}_{free}$ / $\mathcal{C}_{obs}$) et *Espace Cartésien* (+ avantages/inconvénients : IK, singularités, visualisation).
- [ ] Savoir trouver les coefficients d'un polynôme seul (**cubique** = 4 contraintes, **quintique** = 6 contraintes) et évaluer $q(t), \dot{q}(t), \ddot{q}(t)$ à un instant $t$ donné.
- [ ] Savoir raccorder **2 polynômes** (temps relatif $\tau = t - t_1$ ou temps absolu) avec contraintes de début, fin et continuité ($C^0$ position, $C^1$ vitesse).
- [ ] Connaître les avantages/inconvénients des trajectoires polynomiales.
- [ ] Maîtriser le **Parabolic Blending** : explication, cas d'usage, équations des 3 phases, démonstration de $t_b = \frac{q_0 - q_f + \omega t_f}{\omega}$, condition $0 < t_b \le t_f/2$, variante à 2 phases (Juin 2024), et limites (vitesses initiales/finales non nulles).
- [ ] Maîtriser le **Bang-Coast-Bang (BCB)** : explication des 3 phases ($+a_{\max}, 0, -a_{\max}$), formules de $T_s$ et $T$, et équations de $\sigma(t)$.

---

## 6. Mini-entraînement sur vraies annales (Partie 1)

Pour vérifier que tout est clair avant de passer à la **Partie 2 (RRT\* & PRM)**, essaie ces 3 questions :

1. **Question de cours ([Janvier 2024, Q1b](./annale/2401-mobRobNavExam_fr_text.pdf)) :** Dans l'exercice corrigé ci-dessus (planifier l'angle d'une articulation), est-on dans l'**espace de configuration** ou l'**espace Cartésien** ? Pourquoi ?
2. **Calcul de polynômes ([Janvier 2025, Q2a](./annale/2501-mobRobNavExam-fr-red-text.pdf) — 2 pts) :**
   - Segment 1 sur $[0, 1\text{ s}]$ : polynôme quadratique $q_1(t) = a_0 + a_1 t + a_2 t^2$
   - Segment 2 sur $[1\text{ s}, 2\text{ s}]$ (pose $\tau = t - 1 \in [0, 1]$) : polynôme linéaire $q_2(\tau) = b_0 + b_1 \tau$
   - Contraintes : $q_1(0) = 0^\circ$, $\dot{q}_1(0) = 1^\circ/\text{s}$, $q_2(1) = 3^\circ$, $\dot{q}_2(1) = 7^\circ/\text{s}$, et **continuité uniquement en position** à $t = 1\text{ s}$ ($q_1(1) = q_2(0)$).
   - *Que valent $a_0, a_1, a_2, b_0, b_1$ ?*
3. **Calcul de Parabolic Blending :** Un robot part de $q_0 = 30\text{ cm}$ au repos et doit s'arrêter à $q_f = 120\text{ cm}$ en $t_f = 4\text{ s}$ avec une vitesse constante $\omega = 30\text{ cm/s}$ au milieu.
   - *Que vaut $t_b$ avec la formule ? Est-ce réalisable (vérifie $0 < t_b \le t_f/2$) ?*
   - *Et si on lui demandait d'arriver en $t_f = 2\text{ s}$ toujours à $\omega = 30\text{ cm/s}$, que vaudrait $t_b$ et serait-ce réalisable ?*
