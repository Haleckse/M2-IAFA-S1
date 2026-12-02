# Cahier d'Exercices 01 — Planification de Trajectoire (12 exercices)

> **Fiche de cours associée :** [Fiche_01_Planification_Trajectoire.md](./Fiche_01_Planification_Trajectoire.md)  
> **Contenu :** **2 exercices progressifs pour chacun des 6 sous-thèmes** de la planification de trajectoire (soit 12 exercices complets, calibrés sur le niveau exact de l'examen de Marco Cognetti).  
> **Conseil d'utilisation :** Fais chaque exercice sur feuille **en écrivant toutes les étapes** avant de consulter les [Corrigés détaillés](#corrigés-détaillés-des-12-exercices) en seconde partie de ce fichier.

---

## Sommaire des exercices
- **Thème 1 — Concepts & Questions de cours** : Exercices 1.1 & 1.2
- **Thème 2 — Polynôme cubique (degré 3)** : Exercices 2.1 & 2.2
- **Thème 3 — Polynôme quintique (degré 5)** : Exercices 3.1 & 3.2
- **Thème 4 — Combinaison de deux polynômes (*Combine Poly*)** : Exercices 4.1 & 4.2
- **Thème 5 — Mélange Parabolique (*Parabolic Blending*)** : Exercices 5.1 & 5.2
- **Thème 6 — Bang-Coast-Bang (BCB)** : Exercices 6.1 & 6.2
- **[Corrigés détaillés des 12 exercices](#corrigés-détaillés-des-12-exercices)**

---

# ÉNONCÉS

## Thème 1 — Concepts & Questions de cours

### Exercice 1.1 — Espace de configuration vs Espace Cartésien
1. Définir en une phrase chacun des termes suivants : *configuration*, *espace de configuration $\mathcal{C}$*, *espace libre $\mathcal{C}_{free}$*, *espace des obstacles $\mathcal{C}_{obs}$* et *espace Cartésien*.
2. Pour chacune des 4 tâches ci-dessous, indiquer si la planification est définie dans l'**espace de configuration** ou l'**espace Cartésien**, et justifier brièvement :
   - (a) Planifier l'angle de rotation $q_1(t)$ du coude d'un bras manipulateur de $10^\circ$ à $60^\circ$.
   - (b) Faire suivre à la buse d'un robot peintre un cercle précis $(x(t), y(t))$ sur une carrosserie.
   - (c) Planifier la rotation $q(t)$ de la roue motrice d'un robot mobile.
   - (d) Faire voler un drone d'un point $(0, 0, 1)$ à un point $(5, 3, 2)$ dans un entrepôt.
3. Citer **un avantage** et **un inconvénient** de planifier dans l'espace Cartésien par rapport à l'espace de configuration.

### Exercice 1.2 — Planification de mouvement vs Trajectoire & Loi horaire
1. Expliquer ce qu'est le problème de la planification en robotique et pourquoi il est important.
2. Expliquer la différence entre **planification de chemin / mouvement** (ex : RRT) et **planification de trajectoire** (ex : polynômes), en donnant un avantage et une limite de chaque approche.
3. Qu'est-ce qu'une **loi horaire (*timing law*)** ? Citer 2 critères qui guident son choix.
4. Rappeler les formules de décomposition espace-temps de la vitesse $\dot{p}(t)$ et de l'accélération $\ddot{p}(t)$ pour un chemin paramétré $p(s)$ avec $s = s(t)$.

---

## Thème 2 — Polynôme cubique (degré 3)

### Exercice 2.1 — Cubique avec départ et arrêt au repos *(Guidé)*
Une articulation de robot doit passer de $q(0) = 10^\circ$ à $q(2) = 30^\circ$ en $t_f = 2\text{ s}$ à l'aide d'un polynôme cubique $q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3$. L'articulation part au repos ($\dot{q}(0) = 0$) et s'arrête au repos ($\dot{q}(2) = 0$).
1. Écrire les expressions de $\dot{q}(t)$ et $\ddot{q}(t)$.
2. Trouver les 4 coefficients $c_0, c_1, c_2, c_3$ en détaillant chaque étape.
3. Calculer la position, la vitesse et l'accélération à mi-parcours ($t = 1\text{ s}$).

### Exercice 2.2 — Cubique avec vitesses initiale et finale non nulles
Un robot mobile se déplace en 1D selon un polynôme cubique $q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3$ sur l'intervalle $[0, 2\text{ s}]$.
Il démarre à $q(0) = 0\text{ m}$ avec une vitesse initiale $\dot{q}(0) = 1\text{ m/s}$, et doit atteindre $q(2) = 10\text{ m}$ avec une vitesse finale $\dot{q}(2) = 5\text{ m/s}$.
1. Calculer les 4 coefficients $c_0, c_1, c_2, c_3$.
2. Évaluer la position $q(1)$, la vitesse $\dot{q}(1)$ et l'accélération $\ddot{q}(1)$ à $t = 1\text{ s}$.
3. Vérifier à la main que ta fonction $q(t)$ satisfait bien les 4 conditions de l'énoncé.

---

## Thème 3 — Polynôme quintique (degré 5)

### Exercice 3.1 — Quintique au repos complet (formule normalisée)
Un bras robotique doit déplacer un objet fragile le long d'un axe de $q_0 = 0\text{ m}$ à $q_f = 4\text{ m}$ en $T = 2\text{ s}$. Pour éviter toute secousse, les vitesses **et** les accélérations au départ ($t = 0$) et à l'arrivée ($t = 2$) doivent être nulles.
1. Pourquoi un polynôme cubique ne suffit-il pas ici ? Quel degré de polynôme faut-il choisir ?
2. En utilisant le temps normalisé $\tau = \dfrac{t}{T} \in [0, 1]$ et la formule du cours $q(\tau) = q_0 + \Delta q(6\tau^5 - 15\tau^4 + 10\tau^3)$, écrire $q(\tau)$ puis développer $q(t)$ en fonction de $t$.
3. Calculer la position, la vitesse et l'accélération à $t = 1\text{ s}$.

### Exercice 3.2 — Quintique avec conditions initiales non nulles
On souhaite planifier la trajectoire d'une articulation sur $t \in [0, 1\text{ s}]$ par un polynôme quintique $q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3 + c_4 t^4 + c_5 t^5$ respectant les 6 contraintes suivantes :
- À $t = 0$ : $q(0) = 2$, $\dot{q}(0) = 1$, $\ddot{q}(0) = 2$.
- À $t = 1$ : $q(1) = 5$, $\dot{q}(1) = 0$, $\ddot{q}(1) = 0$.
1. Trouver immédiatement $c_0, c_1, c_2$.
2. Écrire le système de 3 équations à 3 inconnues $(c_3, c_4, c_5)$ obtenu à $t = 1$ et le résoudre.
3. Citer **2 inconvénients** des polynômes de degré élevé en planification de trajectoire.

---

## Thème 4 — Combinaison de deux polynômes (*Combine Poly*)

### Exercice 4.1 — Quadratique + Linéaire (style Janvier 2025)
Une trajectoire composée de deux polynômes est planifiée pour une articulation :
- Segment 1 ($t \in [0, 1\text{ s}]$) : polynôme quadratique à coefficients $a_0, a_1, a_2$.
- Segment 2 ($t \in [1\text{ s}, 2\text{ s}]$) : polynôme linéaire à coefficients $b_0, b_1$.

Contraintes :
- Position initiale à $t = 0$ : $2^\circ$ ; position finale à $t = 2$ : $11^\circ$.
- Vitesse initiale à $t = 0$ : $3^\circ/\text{s}$ ; vitesse finale à $t = 2$ : $5^\circ/\text{s}$.
- Continuité **en position uniquement** à $t = 1\text{ s}$.

1. Définir proprement $q_1(t)$ sur $[0, 1]$ et $q_2(\tau)$ avec $\tau = t - 1 \in [0, 1]$.
2. Trouver les 5 coefficients $a_0, a_1, a_2, b_0, b_1$.
3. La trajectoire obtenue est-elle continue en vitesse à $t = 1\text{ s}$ ? Vérifier par le calcul.

### Exercice 4.2 — Cubique + Quadratique (style cours p. 26 / examen)
Une roue de robot suit :
- Segment 1 ($t \in [0, 1\text{ s}]$) : polynôme cubique $q_1(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$.
- Segment 2 ($t \in [1\text{ s}, 2\text{ s}]$, avec $\tau = t - 1 \in [0, 1]$) : polynôme quadratique $q_2(\tau) = b_0 + b_1 \tau + b_2 \tau^2$.

Contraintes :
- À $t = 0$ : position $0\text{ deg}$, vitesse $2\text{ deg/s}$, accélération $2\text{ deg/s}^2$.
- À $t = 2$ ($\tau = 1$) : position finale $10\text{ deg}$, vitesse finale $0\text{ deg/s}$ (arrêt).
- À $t = 1$ ($\tau = 0$) : **continuité en position ET en vitesse**.

1. Combien y a-t-il d'inconnues et combien de contraintes ?
2. Déterminer $a_0, a_1, a_2$, puis exprimer $b_0$ et $b_1$ en fonction de $a_3$.
3. Utiliser les conditions finales pour trouver $a_3, b_0, b_1, b_2$ et écrire les deux polynômes finaux.

---

## Thème 5 — Mélange Parabolique (*Parabolic Blending*)

### Exercice 5.1 — Parabolic Blending classique à 3 phases (style Janvier 2025)
Un chariot d'entrepôt doit se déplacer en ligne droite de $q_0 = 10\text{ cm}$ à $q_f = 70\text{ cm}$ en $t_f = 5\text{ s}$ en partant du repos et en s'arrêtant au repos, avec une vitesse de croisière constante $\omega = 20\text{ cm/s}$ sur le segment central $AB$.
1. Redémontrer rapidement la formule du temps de mélange $t_b$ et calculer sa valeur numérique. Vérifier qu'il satisfait la condition de faisabilité physique.
2. Calculer l'accélération $c$ sur la phase 1, ainsi que les positions $q_A$ (à $t = t_b$) et $q_B$ (à $t = t_f - t_b$).
3. Écrire explicitement les équations de position $q(t)$ et de vitesse $\dot{q}(t)$ sur chacune des **3 phases**.
4. **Étude de faisabilité :** La trajectoire reste-t-elle réalisable si l'on impose à la place :
   - (a) $t_f = 2\text{ s}$ (en gardant $\omega = 20\text{ cm/s}$) ?
   - (b) $\omega = 50\text{ cm/s}$ (en gardant $t_f = 5\text{ s}$) ?

### Exercice 5.2 — Parabolic Blending à 2 phases sans freinage (style Juin 2024)
Un robot mobile en 1D part de $x_0 = 2\text{ m}$ avec une vitesse initiale nulle, accélère selon une parabole $x_1(t) = a_0 + a_1 t + a_2 t^2$ jusqu'au point $A$ (à l'instant $t_b$), puis maintient une vitesse constante $\omega = 4\text{ m/s}$ sur le segment linéaire $AB$ jusqu'à arriver en $x_f = 14\text{ m}$ à $t_f = 4\text{ s}$ (pas de phase de freinage).
1. Définir les deux sous-trajectoires $x_1(t)$ (sur $[0, t_b]$) et $x_2(t)$ (sur $[t_b, t_f]$).
2. En imposant la continuité en position et en vitesse à $t = t_b$, trouver $a_0, a_1, a_2$ et le temps $t_b$. Vérifier la faisabilité.
3. Si l'on change le temps final à $t_f = 2\text{ s}$, existe-t-il une solution mathématique ? Est-elle physiquement réalisable ? Motiver la réponse.

---

## Thème 6 — Bang-Coast-Bang (BCB — Vitesse trapézoïdale)

### Exercice 6.1 — Calcul complet d'une loi horaire BCB
Un robot mobile doit parcourir une distance $L = 12\text{ m}$ en partant du repos et en s'arrêtant au repos, avec une approche *Bang-Coast-Bang*. Ses limites physiques sont $v_{\max} = 4\text{ m/s}$ et $a_{\max} = 2\text{ m/s}^2$.
1. Expliquer en quelques lignes en quoi consiste l'approche *Bang-Coast-Bang* (les 3 phases).
2. Calculer le temps de basculement $T_s$ et la durée totale minimale $T$. Vérifier que $T \ge 2T_s$.
3. Écrire les 3 équations de la position $\sigma(t)$ sur $[0, T_s]$, $[T_s, T - T_s]$ et $[T - T_s, T]$.
4. Vérifier la continuité de $\sigma(t)$ aux instants $t = T_s$ et $t = T - T_s$, ainsi que $\sigma(T) = 12\text{ m}$.

### Exercice 6.2 — BCB : Condition d'existence de la phase « Coast » & comparaison
Une articulation de robot doit effectuer une rotation de $L = 20\text{ rad}$ avec les limites $v_{\max} = 5\text{ rad/s}$ et $a_{\max} = 2{,}5\text{ rad/s}^2$.
1. Calculer $T_s$ et $T$. Quelle est la durée de la phase « Coast » (à vitesse constante) ?
2. Quelle est la distance minimale $L_{\min}$ pour que le robot ait juste le temps d'atteindre $v_{\max}$ avant de devoir freiner ($T = 2T_s$) ? Que se passerait-il si l'on demandait $L = 6\text{ rad}$ ?
3. Expliquer la différence entre les données d'entrée/sortie d'un *Parabolic Blending* et d'un *Bang-Coast-Bang*.

---
---

# CORRIGÉS DÉTAILLÉS DES 12 EXERCICES

## Corrigés — Thème 1

### Corrigé 1.1
1. **Définitions :**
   - **Configuration ($q$)** : ensemble des variables décrivant complètement la pose/géométrie du robot (ex. ses angles articulaires).
   - **Espace de configuration ($\mathcal{C}$)** : ensemble de toutes les configurations possibles du robot.
   - **Espace libre ($\mathcal{C}_{free}$)** : sous-ensemble de $\mathcal{C}$ sans collision avec les obstacles ni auto-collision.
   - **Espace des obstacles ($\mathcal{C}_{obs}$)** : complémentaire de $\mathcal{C}_{free}$, configurations où le robot touche un obstacle ou se percute lui-même.
   - **Espace Cartésien** : espace physique 2D/3D $(x, y, z)$ du monde dans lequel se déplace l'effecteur (ou le corps) du robot.
2. **Classification :**
   - (a) **Espace de configuration** : on planifie directement une variable articulaire ($q_1$).
   - (b) **Espace Cartésien** : on impose une courbe géométrique $(x, y)$ à l'effecteur dans l'espace de travail.
   - (c) **Espace de configuration** : on planifie l'angle d'une articulation/roue du robot.
   - (d) **Espace Cartésien** : on planifie la position 3D $(x, y, z)$ du robot dans le repère monde.
3. **Cartésien vs Configuration :**
   - *Avantage du Cartésien :* facile à visualiser / intuitif pour des tâches géométriques précises.
   - *Inconvénient du Cartésien :* nécessite un solveur de cinématique inverse (IK) coûteux et risque de rencontrer des singularités (plus choix parmi une infinité de solutions pour les robots redondants).

### Corrigé 1.2
1. **Problème de la planification :** trouver comment un robot peut atteindre un objectif depuis son état initial. C'est crucial pour l'autonomie, la sécurité (évitement d'obstacles) et le respect des contraintes physiques des moteurs.
2. **Mouvement (*Path/Motion planning*, ex. RRT) vs Trajectoire (*Trajectory planning*, ex. polynômes) :**
   - La planification de mouvement génère un **chemin géométrique sans collision** sans notion de temps. *Avantage :* gère très bien les obstacles. *Limite :* ne contrôle pas la vitesse/accélération (chemin souvent anguleux).
   - La planification de trajectoire associe au chemin une **loi horaire** ($q(t)$ ou $p(t)$). *Avantage :* mouvement fluide et exécutable par les moteurs. *Limite :* les polynômes ne gèrent pas les obstacles ni les limites articulaires.
3. **Loi horaire (*timing law*) :** fonction $s = s(t)$ qui décrit l'évolution temporelle le long d'un chemin géométrique $p(s)$. Choix guidé par : spécifications de tâche (arrêts, vitesse constante), critères d'optimalité (temps min, énergie min), contraintes des actionneurs/charge (vitesse max, couple max, accélération max).
4. **Décomposition espace-temps :**
   $$\dot{p}(t) = \frac{dp}{ds}\dot{s}, \qquad \ddot{p}(t) = \frac{dp}{ds}\ddot{s} + \frac{d^2 p}{ds^2}\dot{s}^2$$

---

## Corrigés — Thème 2 (Cubique)

### Corrigé 2.1
1. **Dérivées :**
   $$\dot{q}(t) = c_1 + 2c_2 t + 3c_3 t^2, \qquad \ddot{q}(t) = 2c_2 + 6c_3 t$$
2. **Conditions :**
   - $q(0) = 10 \implies \mathbf{c_0 = 10}$
   - $\dot{q}(0) = 0 \implies \mathbf{c_1 = 0}$
   - $q(2) = 10 + 4c_2 + 8c_3 = 30 \implies 4c_2 + 8c_3 = 20 \implies c_2 + 2c_3 = 5$ *(Éq. 1)*
   - $\dot{q}(2) = 4c_2 + 12c_3 = 0 \implies c_2 + 3c_3 = 0 \implies c_2 = -3c_3$ *(Éq. 2)*
   - On remplace dans (Éq. 1) : $-3c_3 + 2c_3 = 5 \implies -c_3 = 5 \implies \mathbf{c_3 = -5}$, puis $\mathbf{c_2} = -3(-5) = \mathbf{15}$.
   - **Trajectoire :** $q(t) = 10 + 15t^2 - 5t^3$, $\dot{q}(t) = 30t - 15t^2$, $\ddot{q}(t) = 30 - 30t$.
3. **À $t = 1\text{ s}$ :**
   - $q(1) = 10 + 15 - 5 = \mathbf{20^\circ}$
   - $\dot{q}(1) = 30 - 15 = \mathbf{15^\circ/\text{s}}$
   - $\ddot{q}(1) = 30 - 30 = \mathbf{0^\circ/\text{s}^2}$ *(point d'inflexion : vitesse maximale au milieu !)*.

### Corrigé 2.2
1. **Conditions :**
   - $q(0) = 0 \implies \mathbf{c_0 = 0}$
   - $\dot{q}(0) = 1 \implies \mathbf{c_1 = 1}$
   - $q(2) = 0 + 2 + 4c_2 + 8c_3 = 10 \implies 4c_2 + 8c_3 = 8 \implies c_2 + 2c_3 = 2$ *(Éq. 1)*
   - $\dot{q}(2) = 1 + 4c_2 + 12c_3 = 5 \implies 4c_2 + 12c_3 = 4 \implies c_2 + 3c_3 = 1$ *(Éq. 2)*
   - Soustraction (Éq. 2) $-$ (Éq. 1) : $\mathbf{c_3 = -1}$, puis $c_2 = 2 - 2(-1) = \mathbf{4}$.
   - **Trajectoire :** $q(t) = t + 4t^2 - t^3$, $\dot{q}(t) = 1 + 8t - 3t^2$, $\ddot{q}(t) = 8 - 6t$.
2. **À $t = 1\text{ s}$ :**
   - $q(1) = 1 + 4 - 1 = \mathbf{4\text{ m}}$
   - $\dot{q}(1) = 1 + 8 - 3 = \mathbf{6\text{ m/s}}$
   - $\ddot{q}(1) = 8 - 6 = \mathbf{2\text{ m/s}^2}$
3. **Vérification :** $q(0)=0$ $\checkmark$, $\dot{q}(0)=1$ $\checkmark$, $q(2)=2+16-8=10$ $\checkmark$, $\dot{q}(2)=1+16-12=5$ $\checkmark$.

---

## Corrigés — Thème 3 (Quintique)

### Corrigé 3.1
1. Il y a **6 contraintes** (positions, vitesses et accélérations initiales et finales). Un cubique n'a que 4 coefficients (insuffisant) : il faut un **polynôme quintique (degré 5)** qui possède 6 coefficients.
2. Avec $q_0 = 0$, $\Delta q = 4$ et $\tau = \dfrac{t}{2}$ :
   $$q(\tau) = 4(6\tau^5 - 15\tau^4 + 10\tau^3) = 24\tau^5 - 60\tau^4 + 40\tau^3$$
   En remplaçant $\tau = \frac{t}{2}$ ($\tau^5 = t^5/32$, $\tau^4 = t^4/16$, $\tau^3 = t^3/8$) :
   $$q(t) = \frac{24}{32}t^5 - \frac{60}{16}t^4 + \frac{40}{8}t^3 = \mathbf{\frac{3}{4}t^5 - \frac{15}{4}t^4 + 5t^3}$$
3. **Dérivées et valeurs à $t = 1\text{ s}$ :**
   - $q(1) = \frac{3}{4} - \frac{15}{4} + 5 = -3 + 5 = \mathbf{2\text{ m}}$
   - $\dot{q}(t) = \frac{15}{4}t^4 - 15t^3 + 15t^2 \implies \dot{q}(1) = \frac{15}{4} - 15 + 15 = \mathbf{\frac{15}{4} = 3{,}75\text{ m/s}}$
   - $\ddot{q}(t) = 15t^3 - 45t^2 + 30t \implies \ddot{q}(1) = 15 - 45 + 30 = \mathbf{0\text{ m/s}^2}$

### Corrigé 3.2
1. **À $t = 0$ :**
   - $q(0) = c_0 = 2 \implies \mathbf{c_0 = 2}$
   - $\dot{q}(0) = c_1 = 1 \implies \mathbf{c_1 = 1}$
   - $\ddot{q}(0) = 2c_2 = 2 \implies \mathbf{c_2 = 1}$
   Donc $q(t) = 2 + t + t^2 + c_3 t^3 + c_4 t^4 + c_5 t^5$.
2. **Système à $t = 1$ :**
   - $q(1) = 2 + 1 + 1 + c_3 + c_4 + c_5 = 5 \implies c_3 + c_4 + c_5 = 1$ *(Éq. 1)*
   - $\dot{q}(1) = 1 + 2 + 3c_3 + 4c_4 + 5c_5 = 0 \implies 3c_3 + 4c_4 + 5c_5 = -3$ *(Éq. 2)*
   - $\ddot{q}(1) = 2 + 6c_3 + 12c_4 + 20c_5 = 0 \implies 3c_3 + 6c_4 + 10c_5 = -1$ *(Éq. 3, divisée par 2)*
   - **(Éq. 2) $- 3 \times$(Éq. 1) :** $c_4 + 2c_5 = -6 \implies c_4 = -6 - 2c_5$.
   - **(Éq. 3) $- 3 \times$(Éq. 1) :** $3c_4 + 7c_5 = -4$.
   - On substitue $c_4$ : $3(-6 - 2c_5) + 7c_5 = -4 \implies -18 + c_5 = -4 \implies \mathbf{c_5 = 14}$.
   - Puis $\mathbf{c_4} = -6 - 28 = \mathbf{-34}$, et $\mathbf{c_3} = 1 - (-34) - 14 = \mathbf{21}$.
   - **Conclusion :** $q(t) = 2 + t + t^2 + 21t^3 - 34t^4 + 14t^5$.
3. **2 inconvénients :**
   - Plus le degré est élevé, plus les **pics de vitesse et d'accélération** (dérivées) deviennent grands.
   - Absence de contrôle des **limites articulaires/moteurs** (et pas de prise en compte des obstacles).

---

## Corrigés — Thème 4 (*Combine Poly*)

### Corrigé 4.1
1. **Définition des segments :**
   - $q_1(t) = a_0 + a_1 t + a_2 t^2$, $\dot{q}_1(t) = a_1 + 2a_2 t$ pour $t \in [0, 1]$.
   - $q_2(\tau) = b_0 + b_1 \tau$, $\dot{q}_2(\tau) = b_1$ pour $\tau = t - 1 \in [0, 1]$.
2. **Calcul des coefficients :**
   - Début ($t = 0$) : $q_1(0) = \mathbf{a_0 = 2}$, $\dot{q}_1(0) = \mathbf{a_1 = 3}$.
   - Fin ($\tau = 1$) : $\dot{q}_2(1) = \mathbf{b_1 = 5}$, puis $q_2(1) = b_0 + 5 = 11 \implies \mathbf{b_0 = 6}$.
   - Continuité position au raccord ($t = 1 \iff \tau = 0$) : $q_1(1) = q_2(0) \implies 2 + 3 + a_2 = 6 \implies \mathbf{a_2 = 1}$.
   - **Trajectoires :** $q_1(t) = 2 + 3t + t^2$ et $q_2(\tau) = 6 + 5\tau$.
3. **Continuité en vitesse à $t = 1$ ?**
   - $\dot{q}_1(1) = 3 + 2(1)(1) = 5^\circ/\text{s}$ et $\dot{q}_2(0) = b_1 = 5^\circ/\text{s}$.
   - **Oui !** Par coïncidence des données numériques, elle se trouve être aussi continue en vitesse ($5 = 5$) !

### Corrigé 4.2
1. **7 inconnues** ($a_0, a_1, a_2, a_3, b_0, b_1, b_2$) pour **7 contraintes** (3 initiales + 2 continuités + 2 finales) $\implies$ solution unique.
2. **Conditions initiales ($t = 0$) et raccord ($t = 1 \iff \tau = 0$) :**
   - $q_1(0) = \mathbf{a_0 = 0}$, $\dot{q}_1(0) = \mathbf{a_1 = 2}$, $\ddot{q}_1(0) = 2a_2 = 2 \implies \mathbf{a_2 = 1}$.
   - Donc $q_1(t) = 2t + t^2 + a_3 t^3$ et $\dot{q}_1(t) = 2 + 2t + 3a_3 t^2$.
   - Raccord ($\tau = 0$) :
     $$b_0 = q_1(1) = 2 + 1 + a_3 = 3 + a_3$$
     $$b_1 = \dot{q}_1(1) = 2 + 2 + 3a_3 = 4 + 3a_3$$
3. **Conditions finales ($\tau = 1$) :**
   - Vitesse finale : $\dot{q}_2(1) = b_1 + 2b_2 = 0 \implies b_2 = -\dfrac{b_1}{2}$.
   - Position finale : $q_2(1) = b_0 + b_1 + b_2 = 10 \implies b_0 + b_1 - \dfrac{b_1}{2} = 10 \implies b_0 + \dfrac{b_1}{2} = 10 \implies 2b_0 + b_1 = 20$.
   - On remplace $b_0$ et $b_1$ en fonction de $a_3$ :
     $$2(3 + a_3) + (4 + 3a_3) = 20 \implies 6 + 2a_3 + 4 + 3a_3 = 20 \implies 5a_3 = 10 \implies \mathbf{a_3 = 2}$$
   - On en déduit : $\mathbf{b_0} = 3 + 2 = \mathbf{5}$, $\mathbf{b_1} = 4 + 3(2) = \mathbf{10}$, $\mathbf{b_2} = -\frac{10}{2} = \mathbf{-5}$.
   - **Trajectoires :** $q_1(t) = 2t + t^2 + 2t^3$ ($t \in [0, 1]$) et $q_2(\tau) = 5 + 10\tau - 5\tau^2$ ($\tau = t - 1 \in [0, 1]$).

---

## Corrigés — Thème 5 (*Parabolic Blending*)

### Corrigé 5.1
1. **Formule et calcul de $t_b$ :**
   Par symétrie des 2 paraboles (chacune parcourt $\frac{1}{2}\omega t_b$) et la phase linéaire (qui parcourt $\omega(t_f - 2t_b)$) :
   $$q_f = q_0 + \frac{1}{2}\omega t_b + \omega(t_f - 2t_b) + \frac{1}{2}\omega t_b = q_0 + \omega t_f - \omega t_b \implies t_b = \frac{q_0 - q_f + \omega t_f}{\omega}$$
   Application numérique : $t_b = \dfrac{10 - 70 + 20 \times 5}{20} = \dfrac{40}{20} = \mathbf{2\text{ s}}$.
   Vérification : $0 < t_b = 2 \le \frac{t_f}{2} = 2{,}5\text{ s}$ $\implies$ **parfaitement réalisable !**
2. **Grandeurs intermédiaires :**
   - Accélération : $c = \dfrac{\omega}{t_b} = \dfrac{20}{2} = \mathbf{10\text{ cm/s}^2}$.
   - $q_A = q_0 + \frac{1}{2}\omega t_b = 10 + \frac{1}{2}(20)(2) = \mathbf{30\text{ cm}}$ (à $t = 2\text{ s}$).
   - $q_B = q_A + \omega(t_f - 2t_b) = 30 + 20(5 - 4) = \mathbf{50\text{ cm}}$ (à $t = 3\text{ s}$).
3. **Les 3 phases :**
   - **Phase 1 ($t \in [0, 2]$) :** $q(t) = 10 + 5t^2$, $\quad \dot{q}(t) = 10t$.
   - **Phase 2 ($t \in [2, 3]$) :** $q(t) = 30 + 20(t - 2)$, $\quad \dot{q}(t) = 20$.
   - **Phase 3 ($t \in [3, 5]$) :** $q(t) = 70 - 5(5 - t)^2$, $\quad \dot{q}(t) = 10(5 - t)$.
4. **Étude de faisabilité :**
   - (a) Si $t_f = 2\text{ s}$ : $t_b = \dfrac{10 - 70 + 20(2)}{20} = \dfrac{-20}{20} = -1\text{ s} < 0$ $\implies$ **Irréalisable !** (À $20\text{ cm/s}$ max pendant $2\text{ s}$, on parcourt au plus $40\text{ cm}$, impossible de faire $60\text{ cm}$).
   - (b) Si $\omega = 50\text{ cm/s}$ (et $t_f = 5\text{ s}$) : $t_b = \dfrac{10 - 70 + 50(5)}{50} = \dfrac{190}{50} = 3{,}8\text{ s}$. Or $\frac{t_f}{2} = 2{,}5\text{ s}$ : comme **$t_b = 3{,}8 > 2{,}5$**, les phases d'accélération et de freinage se chevauchent $\implies$ **Irréalisable** (la vitesse $\omega$ demandée est trop grande par rapport à la distance et au temps total).

### Corrigé 5.2
1. **Sous-trajectoires :**
   - Segment 1 ($t \in [0, t_b]$) : $x_1(t) = a_0 + a_1 t + a_2 t^2$, $\quad \dot{x}_1(t) = a_1 + 2a_2 t$.
   - Segment 2 ($t \in [t_b, t_f]$) : $x_2(t) = x_A + 4(t - t_b)$, $\quad \dot{x}_2(t) = 4$.
2. **Résolution :**
   - À $t = 0$ : $x_1(0) = 2 \implies \mathbf{a_0 = 2}$ et $\dot{x}_1(0) = 0 \implies \mathbf{a_1 = 0}$.
   - Continuité vitesse en $t_b$ : $\dot{x}_1(t_b) = 2a_2 t_b = 4 \implies a_2 = \dfrac{2}{t_b}$.
   - Continuité position en $t_b$ : $x_A = x_1(t_b) = 2 + \dfrac{2}{t_b} t_b^2 = 2 + 2t_b$.
   - Donc $x_2(t) = (2 + 2t_b) + 4(t - t_b) = 2 + 4t - 2t_b$.
   - Condition finale à $t_f = 4\text{ s}$ : $x_2(4) = 2 + 16 - 2t_b = 14 \implies 2t_b = 4 \implies \mathbf{t_b = 2\text{ s}}$.
   - On en déduit $\mathbf{a_2} = \frac{2}{2} = \mathbf{1}$.
   - **Trajectoires :** $x_1(t) = 2 + t^2$ sur $[0, 2]$ et $x_2(t) = 4t - 2$ sur $[2, 4]$. *(Vérification : $0 < t_b = 2 \le t_f = 4$, réalisable !)*
3. **Si $t_f = 2\text{ s}$ :**
   - $x_2(2) = 2 + 8 - 2t_b = 14 \implies -2t_b = 4 \implies \mathbf{t_b = -2\text{ s}}$.
   - Une solution mathématique existe ($t_b = -2\text{ s}, a_2 = -1$), **mais elle est physiquement irréalisable** ($t_b < 0$ : en $2\text{ s}$ à $4\text{ m/s}$ max, on ne parcourt que $8\text{ m}$ au lieu des $12\text{ m}$ requis).

---

## Corrigés — Thème 6 (*Bang-Coast-Bang*)

### Corrigé 6.1
1. **Principe du BCB :** profil de vitesse trapézoïdal en 3 phases : accélération constante maximale $+a_{\max}$ de $0$ à $T_s$ (*Bang*), vitesse de croisière maximale constante $v_{\max}$ de $T_s$ à $T - T_s$ (*Coast*), puis freinage constant maximal $-a_{\max}$ de $T - T_s$ à $T$ (*Bang*).
2. **Calcul de $T_s$ et $T$ :**
   $$T_s = \frac{v_{\max}}{a_{\max}} = \frac{4}{2} = \mathbf{2\text{ s}}$$
   $$T = \frac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}} = \frac{12 \times 2 + 4^2}{2 \times 4} = \frac{24 + 16}{8} = \mathbf{5\text{ s}}$$
   Vérification : $2T_s = 4\text{ s} \le T = 5\text{ s}$ $\implies$ **la phase Coast existe bien** (elle dure $5 - 4 = 1\text{ s}$, de $t=2$ à $t=3$).
3. **Équations de $\sigma(t)$ :**
   - Phase 1 ($t \in [0, 2]$) : $\sigma(t) = \dfrac{2 t^2}{2} = \mathbf{t^2}$
   - Phase 2 ($t \in [2, 3]$) : $\sigma(t) = 4t - \dfrac{4^2}{2 \times 2} = \mathbf{4t - 4}$
   - Phase 3 ($t \in [3, 5]$) : $\sigma(t) = -\dfrac{2(t - 5)^2}{2} + 4(5) - \dfrac{4^2}{2} = \mathbf{-(t - 5)^2 + 12}$
4. **Vérifications :**
   - En $t = 2$ : Phase 1 donne $2^2 = 4\text{ m}$, Phase 2 donne $4(2) - 4 = 4\text{ m}$ $\checkmark$.
   - En $t = 3$ : Phase 2 donne $4(3) - 4 = 8\text{ m}$, Phase 3 donne $-(3 - 5)^2 + 12 = -4 + 12 = 8\text{ m}$ $\checkmark$.
   - En $t = 5$ : Phase 3 donne $-(0)^2 + 12 = \mathbf{12\text{ m}} = L$ $\checkmark$.

### Corrigé 6.2
1. **Calcul de $T_s$ et $T$ :**
   - $T_s = \dfrac{5}{2{,}5} = \mathbf{2\text{ s}}$.
   - $T = \dfrac{20 \times 2{,}5 + 5^2}{2{,}5 \times 5} = \dfrac{50 + 25}{12{,}5} = \mathbf{6\text{ s}}$.
   - Durée de la phase « Coast » : $T - 2T_s = 6 - 4 = \mathbf{2\text{ s}}$ (de $t = 2\text{ s}$ à $t = 4\text{ s}$).
2. **Distance minimale $L_{\min}$ pour avoir une phase « Coast » :**
   - Elle correspond au cas limite $T = 2T_s$, soit :
     $$L_{\min} = v_{\max}(2T_s - T_s) = v_{\max} T_s = \frac{v_{\max}^2}{a_{\max}} = \frac{25}{2{,}5} = \mathbf{10\text{ rad}}$$
   - Si $L = 6\text{ rad} < 10\text{ rad}$, le robot **n'a pas la place d'atteindre $v_{\max}$** avant de devoir freiner : il n'y a plus de phase « Coast », la vitesse suit un **profil triangulaire** (*Bang-Bang* pur : accélération $+a_{\max}$ jusqu'à mi-distance puis freinage $-a_{\max}$).
3. **Parabolic Blending vs BCB :**
   - En **Parabolic Blending**, on impose le **temps total $t_f$** et la vitesse de croisière $\omega$ (plus $q_0, q_f$), et on en déduit le temps de mélange $t_b$ et l'accélération $c = \omega/t_b$.
   - En **Bang-Coast-Bang**, on impose les **limites physiques du moteur** ($v_{\max}, a_{\max}$) et la distance $L$, et on en déduit le temps d'accélération $T_s$ et la **durée totale minimale $T$**.
