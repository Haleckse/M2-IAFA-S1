# Fiche Complète 01 — Planification de Trajectoire

> **Cours associé :** [MRN-03-det-planning-new.pdf](./cours/MRN-03-det-planning-new.pdf) (Marco Cognetti — M2 IAFA)  
> **Poids à l'examen :** **3,5 à 8 points / 20** (tombé à 100 % des annales : Jan 2024, Juin 2024, Jan 2025)  
> **Cahier d'exercices associé :** [Exercices_01_Planification_Trajectoire.md](./Exercices_01_Planification_Trajectoire.md)

---

## Table des matières
1. [Rappels mathématiques « Zéro Panique »](#1-rappels-mathématiques--zéro-panique-)
2. [Notions théoriques (questions de cours d'examen)](#2-notions-théoriques-questions-de-cours-dexamen)
3. [Méthode 1 : Polynôme unique (Cubique & Quintique)](#3-méthode-1--polynôme-unique-cubique--quintique)
4. [Méthode 2 : Combinaison de deux polynômes (*Combine Poly*)](#4-méthode-2--combinaison-de-deux-polynômes-combine-poly)
5. [Méthode 3 : Mélange Parabolique (*Parabolic Blending*) — 3 phases & 2 phases](#5-méthode-3--mélange-parabolique-parabolic-blending)
6. [Méthode 4 : Bang-Coast-Bang (BCB) — Profil de vitesse trapézoïdal](#6-méthode-4--bang-coast-bang-bcb--profil-de-vitesse-trapézoïdal)
7. [Mémo express « Le Jour J »](#7-mémo-express--le-jour-j-)

---

## 1. Rappels mathématiques « Zéro Panique »

### Position, Vitesse, Accélération
En robotique, le temps est noté $t$ (en secondes). On note une coordonnée ou un angle de moteur par $q(t)$ :
- **$q(t)$** : **Position** à l'instant $t$ (en $\text{m}$, $\text{cm}$, $\text{deg}$ ou $\text{rad}$).
- **$\dot{q}(t)$** *(un point au-dessus)* : **Vitesse** = dérivée première de $q(t)$ par rapport au temps $t$.
  - *« Le robot part/s'arrête au repos »* signifie **$\dot{q} = 0$**.
- **$\ddot{q}(t)$** *(deux points au-dessus)* : **Accélération** = dérivée de la vitesse (dérivée seconde de $q(t)$).
  - *« Le robot roule à vitesse constante »* signifie **$\ddot{q} = 0$**.

### Dériver un polynôme en 10 secondes
Règle unique : une constante seule devient $0$, et $(t^n)' = n\,t^{n-1}$.

| Degré | Nom | Position $q(t)$ | Vitesse $\dot{q}(t)$ | Accélération $\ddot{q}(t)$ | Nb de coefficients (= nb de contraintes) |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | Linéaire | $a_0 + a_1 t$ | $a_1$ | $0$ | **2** |
| **2** | Quadratique (parabole) | $a_0 + a_1 t + a_2 t^2$ | $a_1 + 2a_2 t$ | $2a_2$ | **3** |
| **3** | Cubique | $a_0 + a_1 t + a_2 t^2 + a_3 t^3$ | $a_1 + 2a_2 t + 3a_3 t^2$ | $2a_2 + 6a_3 t$ | **4** |
| **5** | Quintique | $a_0 + a_1 t + \dots + a_5 t^5$ | $a_1 + 2a_2 t + \dots + 5a_5 t^4$ | $2a_2 + 6a_3 t + \dots + 20a_5 t^3$ | **6** |

> **Réflexe magique à $t = 0$ :** Tous les termes contenant $t$ s'annulent !
> $$q(0) = a_0, \qquad \dot{q}(0) = a_1, \qquad \ddot{q}(0) = 2 a_2$$

---

## 2. Notions théoriques (questions de cours d'examen)

### A. Pourquoi la planification est-elle importante en robotique ?
La planification répond à la question : **« Comment un robot peut-il atteindre un objectif ? »**
Elle est indispensable pour permettre à un robot autonome de se déplacer d'une configuration initiale à une configuration finale :
- en évitant les collisions avec les obstacles (et les auto-collisions),
- en générant un mouvement fluide et réalisable qui respecte les limites physiques des moteurs (vitesse, accélération, couple maximum),
- et en optimisant si besoin un critère (temps de transfert minimal, énergie minimale).

**Chaîne fonctionnelle d'un robot (slide 6) :**
```text
[Task Planner] ---> [Trajectory Planner] ---> [Control] ---> [Robot]
 (donne A et B)       (génère q(t) ou p(t))     (calcule u)    (bouge)
```

---

### B. Planification de chemin / mouvement vs Planification de trajectoire

| Critère | Planification de chemin / mouvement (*Path / Motion Planning*) | Planification de trajectoire (*Trajectory Planning*) |
| :--- | :--- | :--- |
| **Exemples d'algorithmes** | PRM, RRT, RRT\*, Champs de potentiel | Polynômes (cubique, quintique...), *Parabolic Blending*, BCB |
| **Ce qu'elle produit** | Un **chemin géométrique** pur $p(s)$ (une courbe reliant A à B) | Un **chemin géométrique + une loi horaire (*timing law*)** $s = s(t)$, donc $p(t)$ ou $q(t)$ |
| **Notion de temps** | **Non** (ne précise ni vitesse ni accélération) | **Oui** (donne position, vitesse et accélération à chaque instant $t$) |
| **Avantage principal** | Très efficace pour **éviter les obstacles** dans des environnements complexes | Mouvement **lisse et contrôlable** respectant des vitesses/accélérations voulues |
| **Inconvénient / conséquence** | Le chemin brut peut avoir des angles brusques (non directement suivable par les moteurs sans lissage) | Les polynômes seuls **ne prennent pas en compte les obstacles** |

#### La loi horaire (*Timing Law*) et la décomposition espace-temps (slide 11)
Si l'on a d'abord un chemin géométrique $p(s)$ (paramétré par l'abscisse curviligne $s$), choisir la **loi horaire $s = s(t)$** transforme ce chemin en trajectoire $p(s(t))$.
- Elle dépend des **spécifications de la tâche** (s'arrêter en un point, vitesse constante), des **critères d'optimalité** (temps min, énergie min) et des **contraintes actionneurs/tâche** (couple max, vitesse max, accélération max sur un objet fragile).
- **Décomposition espace-temps** (par dérivation composée) :
  $$\dot{p}(t) = \frac{dp}{ds}\dot{s}, \qquad \ddot{p}(t) = \frac{dp}{ds}\ddot{s} + \frac{d^2 p}{ds^2}\dot{s}^2$$

---

### C. Espace de configuration vs Espace Cartésien (slides 12–16)

- **Configuration ($q$)** : ensemble minimal de variables qui décrivent entièrement la géométrie du robot (ex : les angles $[q_1, q_2]^T$ d'un bras, ou $[x, y, \theta]^T$ pour un robot mobile au sol).
- **Espace de configuration ($\mathcal{C}$)** : espace de toutes les configurations possibles du robot. Il est partitionné en deux sous-espaces complémentaires :
  - **Espace libre ($\mathcal{C}_{free}$)** : ensemble des configurations sans aucune collision.
  - **Espace des obstacles ($\mathcal{C}_{obs}$)** : ensemble des configurations où le robot entre en collision avec un obstacle ou avec lui-même (**auto-collision**).
- **Espace Cartésien (ou opérationnel)** : l'espace physique 2D/3D $(x, y, z)$ dans lequel évolue l'effecteur (outil, pince) ou le corps du robot.

| Espace | Avantages | Inconvénients | Exemples concrets |
| :--- | :--- | :--- | :--- |
| **Espace de configuration** | - Pas de **singularités** si bien planifié<br>- **Pas besoin de solveur de cinématique inverse (IK)** en ligne | - Difficile à visualiser (haute dimension)<br>- Le mouvement des articulations peut être coûteux à calculer et le bout du robot ne va pas en ligne droite | Planifier l'angle $q_1(t)$ d'une articulation ou d'une roue d'un robot |
| **Espace Cartésien** | - **Facile à visualiser** dans le monde réel<br>- Trajectoires naturelles pour des tâches géométriques | - Nécessite un **solveur de cinématique inverse (IK)** (pour robots redondants : infinité de solutions)<br>- Difficile de vérifier l'absence de **singularités**<br>- Planification hors-ligne pas toujours faisable | Faire souder une ligne droite en $(x, y, z)$ par une pince, ou faire voler un drone d'un point $(x_A, y_A, z_A)$ à $(x_B, y_B, z_B)$ |

---

## 3. Méthode 1 : Polynôme unique (Cubique & Quintique)

### A. Polynôme Cubique (degré 3 $\to$ 4 contraintes)
On écrit :
$$q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3, \qquad \dot{q}(t) = c_1 + 2c_2 t + 3c_3 t^2, \qquad \ddot{q}(t) = 2c_2 + 6c_3 t$$
Il possède **4 coefficients** $(c_0, c_1, c_2, c_3)$, ce qui permet d'imposer exactement **4 contraintes** :
1. Position initiale $q(0)$
2. Vitesse initiale $\dot{q}(0)$
3. Position finale $q(t_f)$
4. Vitesse finale $\dot{q}(t_f)$

#### Exemple 1 (corrigé — issu des slides p. 47–50)
> **Énoncé :** Un robot doit déplacer sa coordonnée $x$ de $50\text{ m}$ à $80\text{ m}$ en $t_f = 3\text{ s}$ avec un polynôme cubique. Il part du repos et s'arrête au repos. Trouver les coefficients et calculer $x, \dot{x}, \ddot{x}$ à $t = 1\text{ s}$.

1. **Conditions initiales ($t = 0$) :**
   - $q(0) = c_0 = 50 \implies \mathbf{c_0 = 50}$
   - $\dot{q}(0) = c_1 = 0 \implies \mathbf{c_1 = 0}$
2. **Conditions finales ($t = 3$) :**
   - Position : $q(3) = 50 + 9c_2 + 27c_3 = 80 \implies 9c_2 + 27c_3 = 30 \implies c_2 + 3c_3 = \frac{10}{3}$ *(Éq. 1)*
   - Vitesse : $\dot{q}(3) = 6c_2 + 27c_3 = 0 \implies 2c_2 + 9c_3 = 0$ *(Éq. 2)*
3. **Résolution :**
   - De (Éq. 1) : $c_2 = \frac{10}{3} - 3c_3$.
   - Dans (Éq. 2) : $2\left(\frac{10}{3} - 3c_3\right) + 9c_3 = 0 \implies \frac{20}{3} + 3c_3 = 0 \implies \mathbf{c_3 = -\frac{20}{9} \approx -2{,}22}$.
   - Puis $\mathbf{c_2} = \frac{10}{3} - 3\left(-\frac{20}{9}\right) = \frac{10}{3} + \frac{20}{3} = \mathbf{10}$.
4. **Trajectoire complète et valeurs à $t = 1\text{ s}$ :**
   - $q(t) = 50 + 10t^2 - 2{,}22t^3 \implies q(1) = 50 + 10 - 2{,}22 = \mathbf{57{,}78\text{ m}}$
   - $\dot{q}(t) = 20t - 6{,}67t^2 \implies \dot{q}(1) = 20 - 6{,}67 = \mathbf{13{,}33\text{ m/s}}$
   - $\ddot{q}(t) = 20 - 13{,}33t \implies \ddot{q}(1) = 20 - 13{,}33 = \mathbf{6{,}67\text{ m/s}^2}$

---

### B. Polynôme Quintique (degré 5 $\to$ 6 contraintes)
On écrit :
$$q(t) = c_0 + c_1 t + c_2 t^2 + c_3 t^3 + c_4 t^4 + c_5 t^5$$
Il possède **6 coefficients**, permettant d'imposer **6 contraintes** : position, vitesse **et accélération** initiales et finales (trajectoire de classe $C^2$, encore plus douce).

> **Formule rapide du cours (slide 23) pour le cas particulier repos complet** ($\dot{q}(0) = \dot{q}(T) = 0$ et $\ddot{q}(0) = \ddot{q}(T) = 0$) :
> En posant le temps normalisé $\tau = \frac{t}{T} \in [0, 1]$ et $\Delta q = q_f - q_0$ :
> $$\boxed{q(\tau) = q_0 + \Delta q\,(6\tau^5 - 15\tau^4 + 10\tau^3)}$$
> *(Attention en dérivant par rapport à $t$ : comme $\tau = t/T$, il faut diviser par $T$ à chaque dérivation : $\dot{q}(t) = \frac{1}{T}\frac{dq}{d\tau}$ !)*

#### Exemple 2 (corrigé — quintique au repos complet)
> **Énoncé :** Aller de $q_0 = 0^\circ$ à $q_f = 10^\circ$ en $T = 2\text{ s}$, avec vitesses et accélérations nulles au début et à la fin. Calculer la position et la vitesse à mi-parcours ($t = 1\text{ s}$).

- Ici $\Delta q = 10 - 0 = 10$ et $\tau = \frac{t}{2}$.
- $q(\tau) = 10(6\tau^5 - 15\tau^4 + 10\tau^3)$.
- À $t = 1\text{ s}$, on a $\tau = \frac{1}{2} = 0{,}5$ :
  - $q(0{,}5) = 10\left(6 \cdot \frac{1}{32} - 15 \cdot \frac{1}{16} + 10 \cdot \frac{1}{8}\right) = 10 \cdot \frac{6 - 30 + 40}{32} = 10 \cdot \frac{16}{32} = \mathbf{5^\circ}$ *(exactement la moitié par symétrie !)*.
  - Dérivée : $\dot{q}(t) = \frac{1}{T}\frac{dq}{d\tau} = \frac{10}{2}(30\tau^4 - 60\tau^3 + 30\tau^2) = 150(\tau^4 - 2\tau^3 + \tau^2)$.
  - En $\tau = 0{,}5$ : $\dot{q}(1) = 150\left(\frac{1}{16} - \frac{2}{8} + \frac{1}{4}\right) = 150 \cdot \frac{1}{16} = \mathbf{9{,}375^\circ/\text{s}}$.

### C. Avantages et inconvénients des trajectoires polynomiales (slide 24)
- **Avantage :** approche **très simple** à formuler et calculer (un simple système linéaire).
- **Inconvénients :**
  1. Les **limites articulaires / moteurs** ne sont pas incluses (aucun contrôle direct sur $v_{\max}$ ou $a_{\max}$).
  2. Plus le **degré du polynôme est élevé**, plus les **pics de dérivées** (vitesse, accélération) atteignent des valeurs importantes.
  3. Les **obstacles ne sont pas pris en compte**.

---

## 4. Méthode 2 : Combinaison de deux polynômes (*Combine Poly*)

*Tombé en Janvier 2024 (2,5 pts) et Janvier 2025 (2 pts) !*

### La méthode systématique en 5 étapes
On raccorde un segment 1 sur $[0, t_1]$ et un segment 2 sur $[t_1, t_f]$ :
1. **Astuce officielle du cours (le temps relatif $\tau$) :** Pour le 2ème polynôme, pose toujours :
   $$\tau = t - t_1 \in [0, t_f - t_1]$$
   Ainsi, au point de raccord $t = t_1$, on a **$\tau = 0$** (donc $q_2(0) = b_0$ et $\dot{q}_2(0) = b_1$ immédiatement !).
   *(Tu peux aussi garder le temps absolu en écrivant $q_2(t) = b_0 + b_1(t - t_1) + b_2(t - t_1)^2 + \dots$, cela donne exactement les mêmes coefficients $b_k$ !)*
2. **Compter les inconnues et les équations :** il y a toujours autant d'équations que de coefficients inconnus.
3. **Écrire les conditions initiales** à $t = 0$ sur $q_1$ (et $\dot{q}_1, \ddot{q}_1$ si demandé).
4. **Écrire les conditions de continuité au raccord** ($t = t_1 \iff \tau = 0$) :
   - Continuité en position ($C^0$) : $q_1(t_1) = q_2(0)$
   - Continuité en vitesse ($C^1$, si demandée !) : $\dot{q}_1(t_1) = \dot{q}_2(0)$
5. **Écrire les conditions finales** à $t = t_f$ ($\tau = t_f - t_1$) sur $q_2$ et résoudre.
   > **Réflexe clé :** Si tu bloques au milieu parce qu'il reste une inconnue dans $q_1(t_1)$, va écrire les équations de la **fin ($t = t_f$)** : elles débloquent $b_k$, puis tu remontes au milieu !

---

### Exemple 3 (corrigé — Annale Janvier 2024, Q1a) : Linéaire + Cubique (continuité pos + vit)
> **Énoncé :** Segment 1 linéaire $(a_0, a_1)$ sur $[0, 1\text{ s}]$, segment 2 cubique $(b_0, b_1, b_2, b_3)$ sur $[1, 2\text{ s}]$. Position : $6^\circ$ à $t=0 \to 7^\circ$ à $t=2$. Vitesse : $2$ à $t=0 \to -2$ à $t=2$. Continuité en position et en vitesse à $t=1$.

- **Modèles :**
  - $q_1(t) = a_0 + a_1 t$, $\dot{q}_1(t) = a_1$ pour $t \in [0, 1]$
  - $q_2(\tau) = b_0 + b_1 \tau + b_2 \tau^2 + b_3 \tau^3$, $\dot{q}_2(\tau) = b_1 + 2b_2 \tau + 3b_3 \tau^2$ pour $\tau = t - 1 \in [0, 1]$
- **Début ($t = 0$) :** $a_0 = 6$ et $a_1 = 2 \implies q_1(t) = 6 + 2t$.
- **Raccord ($t = 1 \iff \tau = 0$) :**
  - $b_0 = q_1(1) = 6 + 2 = \mathbf{8}$
  - $b_1 = \dot{q}_1(1) = \mathbf{2}$
- **Fin ($t = 2 \iff \tau = 1$) :**
  - $q_2(1) = 8 + 2 + b_2 + b_3 = 7 \implies b_2 + b_3 = -3 \implies b_2 = -3 - b_3$
  - $\dot{q}_2(1) = 2 + 2b_2 + 3b_3 = -2 \implies 2b_2 + 3b_3 = -4$
  - Substitution : $2(-3 - b_3) + 3b_3 = -4 \implies -6 + b_3 = -4 \implies \mathbf{b_3 = 2}$, et $\mathbf{b_2 = -5}$.
- **Résultat :** $a_0 = 6, \; a_1 = 2, \; b_0 = 8, \; b_1 = 2, \; b_2 = -5, \; b_3 = 2$.

---

### Exemple 4 (corrigé — Annale Janvier 2025, Q2a) : Quadratique + Linéaire (continuité pos seule)
> **Énoncé :** Segment 1 quadratique $(a_0, a_1, a_2)$ sur $[0, 1\text{ s}]$, segment 2 linéaire $(b_0, b_1)$ sur $[1, 2\text{ s}]$. Position : $0^\circ \to 3^\circ$. Vitesse : $1^\circ/\text{s} \to 7^\circ/\text{s}$. Continuité **en position uniquement** à $t=1$.

- **Modèles :**
  - $q_1(t) = a_0 + a_1 t + a_2 t^2$, $\dot{q}_1(t) = a_1 + 2a_2 t$ pour $t \in [0, 1]$
  - $q_2(\tau) = b_0 + b_1 \tau$, $\dot{q}_2(\tau) = b_1$ pour $\tau = t - 1 \in [0, 1]$
- **Début ($t = 0$) :** $q_1(0) = \mathbf{a_0 = 0}$, $\dot{q}_1(0) = \mathbf{a_1 = 1}$.
- **On part de la fin ($\tau = 1$) :**
  - Vitesse finale : $\dot{q}_2(1) = \mathbf{b_1 = 7}$.
  - Position finale : $q_2(1) = b_0 + 7(1) = 3 \implies \mathbf{b_0 = -4}$.
- **On revient au raccord ($t = 1 \iff \tau = 0$) :**
  - Continuité en position : $q_1(1) = q_2(0) \implies 0 + 1 + a_2 = -4 \implies \mathbf{a_2 = -5}$.
- **Résultat :** $a_0 = 0, \; a_1 = 1, \; a_2 = -5, \; b_0 = -4, \; b_1 = 7$.

---

## 5. Méthode 3 : Mélange Parabolique (*Parabolic Blending*)

*Tombé en Juin 2024 (4 pts) et Janvier 2025 (4,5 pts) !*

### A. Pourquoi ça existe ? (L'analogie de l'autoroute)
On veut aller de $q_0$ à $q_f$ en $t_f$ secondes en roulant à **vitesse constante $\omega$** pendant la croisière (entre les points $A$ et $B$).
Un simple polynôme linéaire $q(t) = q_0 + \omega t$ ne marche pas car passer de $0$ à $\omega$ instantanément exige une **accélération infinie** !
On « arrondit » donc le démarrage (et l'arrêt) avec des **paraboles** (accélération constante finie).

---

### B. Version classique à 3 phases (départ et arrêt au repos — Cours & Janvier 2025)

```text
Position q(t)                                 Vitesse q_point(t) (trapèze)
  q_f |                 . - - B---              w |       A-----------B
      |               /                         |      /             \
      |             /  (droite vitesse w)       |     /               \
      |           A                             |    /                 \
  q_0 |   _ . - '                               0 +-----------------------> Temps t
      +-----------------------> Temps t           0      t_b       t_f-t_b  t_f
      0      t_b       t_f-t_b  t_f
        (parabole)          (parabole)
```

**Données à connaître sur la trajectoire :** position initiale $q_0$, position finale $q_f$, durée totale $t_f$, vitesse de croisière $\omega$ (avec hypothèse de repos : $\dot{q}(0) = 0$ et $\dot{q}(t_f) = 0$).

1. **Phase 1 — Accélération parabolique ($t \in [0, t_b]$, jusqu'à $A$) :**
   Accélération constante $c = \dfrac{\omega}{t_b}$ :
   $$q(t) = q_0 + \frac{1}{2} c t^2, \qquad \dot{q}(t) = c t, \qquad \ddot{q}(t) = c$$
   Au point $A$ ($t = t_b$) : $q_A = q_0 + \dfrac{1}{2}\omega t_b$ et $\dot{q}_A = \omega$.

2. **Phase 2 — Croisière linéaire ($t \in [t_b, t_f - t_b]$, de $A$ à $B$) :**
   Durée $= t_f - 2t_b$ :
   $$q(t) = q_A + \omega(t - t_b), \qquad \dot{q}(t) = \omega, \qquad \ddot{q}(t) = 0$$
   Au point $B$ ($t = t_f - t_b$) : $q_B = q_A + \omega(t_f - 2t_b)$.

3. **Phase 3 — Freinage parabolique symétrique ($t \in [t_f - t_b, t_f]$, de $B$ à la fin) :**
   Accélération $-c = -\dfrac{\omega}{t_b}$ :
   $$q(t) = q_f - \frac{\omega}{2t_b}(t_f - t)^2, \qquad \dot{q}(t) = \frac{\omega}{t_b}(t_f - t), \qquad \ddot{q}(t) = -\frac{\omega}{t_b}$$

#### Démonstration de la formule de $t_b$ (à savoir refaire à l'examen !)
Par symétrie entre la Phase 1 et la Phase 3, la distance parcourue pendant le freinage vaut $(q_A - q_0) = \frac{1}{2}\omega t_b$.
Donc la position finale vaut :
$$q_f = q_0 + \underbrace{\frac{1}{2}\omega t_b}_{\text{Phase 1}} + \underbrace{\omega(t_f - 2t_b)}_{\text{Phase 2}} + \underbrace{\frac{1}{2}\omega t_b}_{\text{Phase 3}} = q_0 + \omega t_b + \omega t_f - 2\omega t_b = q_0 + \omega t_f - \omega t_b$$
On isole $t_b$ :
$$\boxed{t_b = \frac{q_0 - q_f + \omega t_f}{\omega} = t_f - \frac{q_f - q_0}{\omega}}$$

#### Conditions de validité et limites
- **Faisabilité physique :** Il faut impérativement **$0 < t_b \le \dfrac{t_f}{2}$** !
  - Si $t_b \le 0$ : vitesse $\omega$ trop faible pour parcourir $q_f - q_0$ en $t_f$ secondes.
  - Si $t_b > \frac{t_f}{2}$ : l'accélération et le freinage se chevauchent ($2t_b > t_f$).
- **Limite (question d'annale Janvier 2025 Q2d) :** Le modèle standard impose **$\dot{q}(0) = 0$ et $\dot{q}(t_f) = 0$** ; il ne peut donc pas satisfaire tel quel des vitesses initiale/finale arbitraires non nulles.

#### Exemple 5 (corrigé — 3 phases, exemple du cours p. 36–39)
> **Énoncé :** Un robot va de $q_0 = 30\text{ cm}$ à $q_f = 120\text{ cm}$ en $t_f = 4\text{ s}$ (repos au début et à la fin) avec $\omega = 30\text{ cm/s}$. Trouver $t_b$ et les 3 segments.

- $t_b = \dfrac{30 - 120 + 30 \times 4}{30} = \dfrac{30}{30} = \mathbf{1\text{ s}}$. Vérification : $0 < 1 \le \frac{4}{2} = 2$ $\implies$ **réalisable !**
- Accélération : $c = \dfrac{\omega}{t_b} = \dfrac{30}{1} = \mathbf{30\text{ cm/s}^2}$.
- **Phase 1 ($t \in [0, 1]$) :** $q(t) = 30 + 15t^2$, $\dot{q}(t) = 30t$, $\ddot{q}(t) = 30 \implies q_A = q(1) = \mathbf{45\text{ cm}}$.
- **Phase 2 ($t \in [1, 3]$) :** $q(t) = 45 + 30(t - 1)$, $\dot{q}(t) = 30$, $\ddot{q}(t) = 0 \implies q_B = q(3) = \mathbf{105\text{ cm}}$.
- **Phase 3 ($t \in [3, 4]$) :** $q(t) = 120 - 15(4 - t)^2$, $\dot{q}(t) = 30(4 - t)$, $\ddot{q}(t) = -30$.

---

### C. Variante à 2 phases SANS freinage final (Annale Juin 2024, Q2)
Si le schéma de l'énoncé ne montre **que 2 morceaux** (une parabole $0 \to t_b$, puis une droite $AB$ de $t_b$ jusqu'à $t_f$ sans arrêt final), **n'applique pas la formule à 3 phases !** Pose directement les 2 équations :

#### Exemple 6 (corrigé — Annale Juin 2024, Q2a & Q2b)
> **Énoncé :** Partir de $x_0 = 4\text{ m}$ avec vitesse nulle, atteindre $x_f = 12\text{ m}$ à $t_f = 5\text{ s}$ en maintenant $\omega = 2\text{ m/s}$ sur le segment $AB$ (de $t_b$ à $t_f$). Trouver $a_0, a_1, a_2$ de la parabole, l'équation de $AB$, et $t_b$. Puis que se passe-t-il si $t_f = 1\text{ s}$ ?

1. **Parabole sur $[0, t_b]$ :** $x_1(t) = a_0 + a_1 t + a_2 t^2 \implies \dot{x}_1(t) = a_1 + 2a_2 t$.
   - À $t = 0$ : $x_1(0) = 4 \implies \mathbf{a_0 = 4}$ et $\dot{x}_1(0) = 0 \implies \mathbf{a_1 = 0}$.
2. **Raccord au point $A$ ($t = t_b$) :**
   - Continuité vitesse : $\dot{x}_1(t_b) = 2a_2 t_b = 2 \implies a_2 = \dfrac{1}{t_b}$.
   - Position $x_A$ : $x_A = x_1(t_b) = 4 + \dfrac{1}{t_b} t_b^2 = 4 + t_b$.
3. **Droite $AB$ sur $[t_b, t_f]$ :**
   - $x_2(t) = x_A + 2(t - t_b) = 4 + t_b + 2t - 2t_b = 4 + 2t - t_b$.
4. **Condition finale à $t_f = 5\text{ s}$ :**
   - $x_2(5) = 4 + 10 - t_b = 12 \implies \mathbf{t_b = 2\text{ s}}$, donc $\mathbf{a_2} = \frac{1}{2} = \mathbf{0{,}5}$.
   - Trajectoires : $x_1(t) = 4 + 0{,}5 t^2$ sur $[0, 2]$ et $x_2(t) = 2 + 2t$ sur $[2, 5]$.
5. **Si $t_f = 1\text{ s}$ :**
   - $x_2(1) = 4 + 2(1) - t_b = 12 \implies t_b = -6\text{ s}$.
   - Une solution mathématique existe ($t_b = -6, a_2 = -1/6$), **mais elle est physiquement irréalisable** ($t_b < 0$ : en $1\text{ s}$ à maximum $2\text{ m/s}$, on parcourt au plus $2\text{ m}$, impossible d'en parcourir $8\text{ m}$).

---

## 6. Méthode 4 : Bang-Coast-Bang (BCB) — Profil de vitesse trapézoïdal

*Source du cours : [MRN-03-det-planning-new.pdf, p. 41–46](./cours/MRN-03-det-planning-new.pdf)*

### A. Principe et différence avec le *Parabolic Blending*
La courbe de position et de vitesse est **identique** au *Parabolic Blending* à 3 phases :
1. **Bang** ($[0, T_s]$) : accélération max $+a_{\max}$ jusqu'à $v_{\max}$.
2. **Coast** ($[T_s, T - T_s]$) : vitesse constante $v_{\max}$ (accélération nulle).
3. **Bang** ($[T - T_s, T]$) : freinage max $-a_{\max}$ jusqu'à l'arrêt à la distance $L$.

| | **Parabolic Blending** | **Bang-Coast-Bang (BCB)** |
| :--- | :--- | :--- |
| **Données connues** | $q_0, q_f$ (distance $L$), vitesse $\omega$, **temps total $t_f$** | Distance **$L$**, limites moteur **$v_{\max}$** et **$a_{\max}$** |
| **Inconnues cherchées** | Temps de mélange **$t_b$** (et accélération $c = \omega/t_b$) | Temps d'accélération **$T_s$** et **temps total minimal $T$** |

### B. Formules officielles du BCB
$$\boxed{T_s = \frac{v_{\max}}{a_{\max}}} \qquad \text{et} \qquad v_{\max}(T - T_s) = L \implies \boxed{T = \frac{L}{v_{\max}} + T_s = \frac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}}}$$

**Distance minimale $L_{\min}$ pour avoir une phase « Coast »** *(cas limite $T = 2T_s$, où le robot atteint tout juste $v_{\max}$ avant de freiner)* :
$$\boxed{L_{\min} = v_{\max} T_s = \frac{v_{\max}^2}{a_{\max}}}$$
- Si **$L \ge L_{\min}$** (équivalent à $T \ge 2T_s$) : le profil trapézoïdal **Bang-Coast-Bang** est valide (la phase Coast dure $T - 2T_s$).
- Si **$L < L_{\min}$** (équivalent à $T < 2T_s$) : la distance est trop courte pour atteindre $v_{\max}$ ; il n'y a plus de phase Coast, le profil de vitesse devient **triangulaire** (*Bang-Bang* pur).

**Équations de position $\sigma(t)$** (en partant de $\sigma(0) = 0, \dot{\sigma}(0) = 0$) :
$$\sigma(t) = \begin{cases} \dfrac{a_{\max} t^2}{2}, & t \in [0, T_s] \\[10pt] v_{\max} t - \dfrac{v_{\max}^2}{2 a_{\max}}, & t \in [T_s, T - T_s] \\[10pt] -\dfrac{a_{\max}(t - T)^2}{2} + v_{\max} T - \dfrac{v_{\max}^2}{a_{\max}}, & t \in [T - T_s, T] \end{cases}$$

### Exemple 7 (corrigé — BCB complet)
> **Énoncé :** Un robot doit parcourir $L = 16\text{ m}$ avec $v_{\max} = 4\text{ m/s}$ et $a_{\max} = 2\text{ m/s}^2$. Trouver $T_s$, $T$ et les 3 équations de $\sigma(t)$.

1. $T_s = \dfrac{v_{\max}}{a_{\max}} = \dfrac{4}{2} = \mathbf{2\text{ s}}$.
2. $T = \dfrac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}} = \dfrac{16 \times 2 + 4^2}{2 \times 4} = \dfrac{48}{8} = \mathbf{6\text{ s}}$. *(Vérification : $2T_s = 4 \le T = 6$ $\implies$ phase Coast valide de $2\text{ s}$ à $4\text{ s}$ !)*
3. **Équations de position :**
   - Phase 1 ($t \in [0, 2]$) : $\sigma(t) = \dfrac{2t^2}{2} = \mathbf{t^2}$ *(en $t=2$ : $\sigma(2) = 4\text{ m}$)*.
   - Phase 2 ($t \in [2, 4]$) : $\sigma(t) = 4t - \dfrac{16}{4} = \mathbf{4t - 4}$ *(en $t=2$ : $4\text{ m}$ ; en $t=4$ : $12\text{ m}$)*.
   - Phase 3 ($t \in [4, 6]$) : $\sigma(t) = -\dfrac{2(t - 6)^2}{2} + 4(6) - \dfrac{16}{2} = \mathbf{-(t - 6)^2 + 16}$ *(en $t=4$ : $12\text{ m}$ ; en $t=6$ : $16\text{ m} = L$ $\checkmark$)*.

*(Note : dans les slides p. 46, l'exemple numérique donne $L = 2\text{ rad}, v_{\max} = 2\text{ rad/s}, a_{\max} = 1\text{ rad/s}^2 \implies T_s = 2\text{ s}, T = 3\text{ s}$ en appliquant directement les deux formules encadrées).*

---

## 7. Mémo express « Le Jour J »

- **Dérivation :** $q(0) = a_0$, $\dot{q}(0) = a_1$, $\ddot{q}(0) = 2a_2$.
- **2 polynômes :** poser $\tau = t - t_1$ sur le 2ème segment ; si bloqué au milieu, **partir de la fin** !
- **Parabolic Blending (3 phases) :** $t_b = \dfrac{q_0 - q_f + \omega t_f}{\omega} = t_f - \dfrac{q_f - q_0}{\omega}$, valide ssi **$0 < t_b \le t_f/2$**.
- **Parabolic Blending (2 phases sans freinage) :** regarder la figure ! Ne pas utiliser la formule à 3 phases, écrire $x_1(t)$ et $x_2(t)$ avec raccord en $t_b$.
- **BCB :** $T_s = \dfrac{v_{\max}}{a_{\max}}$, $T = \dfrac{L\,a_{\max} + v_{\max}^2}{a_{\max}\,v_{\max}}$, et distance minimale pour la phase Coast : **$L_{\min} = \dfrac{v_{\max}^2}{a_{\max}}$** *(valide ssi $L \ge L_{\min} \iff T \ge 2T_s$)*.
- **Rédaction :** toujours définir ses variables, montrer les dérivées, et conclure sur la faisabilité physique !
