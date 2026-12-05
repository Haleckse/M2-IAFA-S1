# Exercices 03 — Localisation : KF, EKF & EKF-SLAM

> **Mode d'emploi :** 12 exercices progressifs (**2 par sous-thème**), calibrés sur les annales 2024 et 2025.
> Essaie de faire chaque exercice **sans regarder les corrigés** (tous les corrigés détaillés sont en bas du fichier).
> Tu peux aussi m'envoyer tes réponses dans le chat pour qu'on les corrige ensemble !

---

## ÉNONCÉS

### Sous-thème 3.1 — Localisation, État, Gaussienne et Sortie $(\hat{x}, \hat{\Sigma})$

#### Exercice 1.1 — Questions de cours (type Annale 2024 / 2025)
1. Explique le problème de la **localisation** en robotique mobile et donne **deux raisons** pour lesquelles il est fondamental.
2. Qu'est-ce qu'un **observateur d'état** ? Pourquoi un simple modèle mathématique (sans boucle de retour) ne suffit-il pas en pratique ?
3. Définis ce qu'est l'**état** d'un robot. Donne **deux exemples concrets** de vecteurs d'état pour deux robots différents (autres que le drone planaire).

#### Exercice 1.2 — Lire et interpréter une sortie $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$
Un robot mobile unicycle tourne dans une pièce et l'algorithme EKF renvoie à l'instant $k+1$ :
$$\hat{x}_{k+1} = \begin{bmatrix} 3.0 \\ -1.5 \\ 0.5 \end{bmatrix}, \qquad \hat{\Sigma}_{k+1} = \begin{bmatrix} 0.04 & 0.01 & 0 \\ 0.01 & 0.25 & 0 \\ 0 & 0 & 0.01 \end{bmatrix}$$
où l'état est $x = [q_x, q_y, q_\theta]^T$ (en mètres, mètres et radians).
1. Pourquoi la sortie de l'EKF est-elle constituée de **deux objets** $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ ? Quelle information donne chacun d'eux individuellement ?
2. Quelle est la position la plus probable du robot ?
3. Sur quelle coordonnée ($q_x$, $q_y$ ou $q_\theta$) le robot est-il le **moins certain** ? Donne l'écart-type $\sigma$ de chaque variable et l'intervalle à $68\%$ de confiance pour $q_y$.
4. Que signifie la valeur $0.01$ en ligne 1, colonne 2 de $\hat{\Sigma}_{k+1}$ ? Et que signifie le $0$ en ligne 1, colonne 3 ?

---

### Sous-thème 3.2 — Filtre de Kalman Linéaire (KF) : Calcul 1D & Hypothèses

#### Exercice 2.1 — Exécuter 2 itérations du KF à la main (en 1D)
Un petit robot se déplace en ligne droite sur un rail (1D). Son état est sa position $x_k \in \mathbb{R}$, sa commande est sa vitesse $u_k \in \mathbb{R}$, et le pas de temps est $\Delta t = 1\text{ s}$.
Modèle linéaire :
$$x_{k+1} = x_k + u_k \cdot 1 + \delta_k \quad (A = 1,\; B = 1), \qquad z_k = x_k + \epsilon_k \quad (C = 1)$$
À l'instant $k = 0$, on connaît : $\hat{x}_0 = 2\text{ m}$ et $\hat{\Sigma}_0 = 1\text{ m}^2$.
1. **Itération $k = 0 \to 1$ :** on applique la commande $u_0 = 3\text{ m/s}$ (bruit de processus $R_0 = 1$), puis le capteur mesure $z_1 = 6\text{ m}$ (bruit de mesure $Q_1 = 2$).
   Calcule étape par étape : $\hat{x}_{1|0}$, $\hat{\Sigma}_{1|0}$, le résidu $s_1$, le gain de Kalman $K_1$, puis $\hat{x}_1 = \hat{x}_{1|1}$ et $\hat{\Sigma}_1 = \hat{\Sigma}_{1|1}$.
2. **Itération $k = 1 \to 2$ :** on applique $u_1 = 2\text{ m/s}$ ($R_1 = 1$), puis un nouveau capteur plus précis mesure $z_2 = 8\text{ m}$ ($Q_2 = 1$).
   Calcule $\hat{x}_{2|1}$, $\hat{\Sigma}_{2|1}$, $s_2$, $K_2$, $\hat{x}_2$ et $\hat{\Sigma}_2$.
3. Que remarques-tu sur l'évolution de la variance $\hat{\Sigma}$ entre la prédiction et la correction ?

#### Exercice 2.2 — Hypothèses, rôle de $R_k$ / $Q_k$ et comparaison KF vs EKF
1. Dans les notations du cours, que représentent **$R_k$** et **$Q_k$** ?
2. Reprends le gain de Kalman 1D $K_{k+1} = \dfrac{\hat{\Sigma}_{k+1|k}}{\hat{\Sigma}_{k+1|k} + Q_{k+1}}$ :
   - Que devient $K_{k+1}$ si le capteur est **parfait** ($Q_{k+1} \to 0$) ? Que vaut alors $\hat{x}_{k+1|k+1}$ ?
   - Que devient $K_{k+1}$ si le capteur est **cassé / infiniment bruité** ($Q_{k+1} \to +\infty$) ? Que vaut alors $\hat{x}_{k+1|k+1}$ ?
3. Cite les **3 principales hypothèses** du Filtre de Kalman (KF) et explique les **principales différences** entre le KF et l'EKF.

---

### Sous-thème 3.3 — Écrire les modèles d'état $f(x_k, u_k)$ et de mesure $h(x_k)$

#### Exercice 3.1 — Discrétiser un modèle continu (méthode d'Euler)
Un robot mobile à 4 états (voiture 2D dont on commande l'accélération $a$ et la vitesse de rotation $\omega$) est décrit en temps continu par :
$$\dot{x} = v\cos\theta, \qquad \dot{y} = v\sin\theta, \qquad \dot{v} = a, \qquad \dot{\theta} = \omega$$
1. Définis le vecteur d'état $x_k \in \mathbb{R}^4$ et le vecteur d'entrée (commandes) $u_k \in \mathbb{R}^2$.
2. En utilisant l'intégration d'Euler ($q_{k+1} = q_k + \dot{q}_k \Delta t$), écris la fonction d'état discrète $f(x_k, u_k)$ telle que $x_{k+1} = f(x_k, u_k) + \delta_k$.
3. Ce système est-il linéaire ou non linéaire ? Pourquoi ? Quel filtre (KF ou EKF) faut-il utiliser ?

#### Exercice 3.2 — Modèles de mesure $h(x_k)$ selon le capteur
Un unicycle d'état $x_k = [q_{x,k}, q_{y,k}, q_{\theta,k}]^T$ évolue dans une pièce contenant deux amers fixes **connus** : $L_1 = (x_{L1}, y_{L1})$ et $L_2 = (x_{L2}, y_{L2})$.
Écris le modèle de mesure $z_k = h(x_k) + \epsilon_k$ (et précise la taille du vecteur $z_k$) dans chacun des 3 cas suivants :
1. **Sonar (distance)** : le robot mesure la distance vers $L_1$ et $L_2$ (donne la version exacte **et** la version simplifiée distance au carré vue en cours).
2. **Caméra (angle relatif / *bearing*)** : le robot mesure l'angle entre son axe avant ($q_{\theta,k}$) et la direction de $L_1$.
3. **Lidar (position relative cartésienne)** : le robot mesure le vecteur $(x_{L1} - q_{x,k},\; y_{L1} - q_{y,k})^T$ vers $L_1$. Ce modèle de mesure est-il linéaire en $x_k$ ?

---

### Sous-thème 3.4 — Dériver la Jacobienne d'état $A_k = \frac{\partial f}{\partial x}$

#### Exercice 4.1 — Jacobienne $A_k$ de la voiture 2D (4 états) + évaluation numérique
On reprend le modèle discret de la voiture de l'Exercice 3.1 :
$$x_k = \begin{bmatrix} x_k \\ y_k \\ v_k \\ \theta_k \end{bmatrix}, \qquad u_k = \begin{bmatrix} a_k \\ \omega_k \end{bmatrix}, \qquad f(x_k, u_k) = \begin{bmatrix} x_k + v_k\cos(\theta_k)\Delta t \\ y_k + v_k\sin(\theta_k)\Delta t \\ v_k + a_k\Delta t \\ \theta_k + \omega_k\Delta t \end{bmatrix}$$
1. Quelle est la taille de la matrice Jacobienne $A_k = \left.\dfrac{\partial f(x_k, u_k)}{\partial x_k}\right|_{\hat{x}_{k|k}}$ ?
2. Calcule **chaque ligne** de $A_k$ en détaillant les dérivées partielles.
3. Évalue numériquement $A_k$ au point $\hat{x}_{k|k} = [1, 3, 2, \pi/2]^T$, avec $\Delta t = 0.5\text{ s}$, $a_k = 4\text{ m/s}^2$, $\omega_k = 1\text{ rad/s}$. *(Attention : $a_k$ et $\omega_k$ interviennent-ils dans $A_k$ ?)*

#### Exercice 4.2 — Jacobienne $A_k$ du quadrirotor planaire (type Annale 2024 / 2025)
Sans regarder la fiche de cours, refais la dérivation complète pour le quadrirotor planaire dans le plan $X$-$Z$ :
- État : $x_k = [p_{x,k}, p_{z,k}, v_{x,k}, v_{z,k}, \theta_k, \omega_k]^T$, entrées : $u_k = [T_k, \tau_k]^T$.
- Dynamique :
  $$f(x_k, u_k) = \begin{bmatrix} p_{x,k} + v_{x,k}\Delta t \\ p_{z,k} + v_{z,k}\Delta t \\ v_{x,k} - \sin(\theta_k)\frac{T_k}{m}\Delta t \\ v_{z,k} - g\Delta t + \frac{T_k}{m}\cos(\theta_k)\Delta t \\ \theta_k + \omega_k\Delta t \\ \omega_k + \frac{\tau_k}{I}\Delta t \end{bmatrix}$$
1. Explique en une phrase ce que représente $A_k$ dans le pseudocode de l'EKF.
2. Calcule la matrice $A_k$ ($6 \times 6$) ligne par ligne.
3. Pourquoi ni la gravité $g$ ni le couple $\tau_k$ n'apparaissent dans $A_k$ ?

---

### Sous-thème 3.5 — Dériver la Jacobienne de mesure $C_k = \frac{\partial h}{\partial x}$

#### Exercice 5.1 — Jacobienne $C_k$ pour 2 amers (distance au carré vs distance euclidienne)
Un unicycle d'état $x_k = [q_{x,k}, q_{y,k}, q_{\theta,k}]^T$ mesure sa distance à deux amers connus :
$$L_1 = (4, 6), \qquad L_2 = (1, -1)$$
On se trouve à l'estimation prédite $\hat{x}_{k+1|k} = [1, 2, 0]^T$.
1. **Version distance au carré** ($h_i(x) = (x_{Li} - q_x)^2 + (y_{Li} - q_y)^2$) :
   - Donne la formule littérale de $C_{k+1}$ (taille $2 \times 3$).
   - Calcule la matrice numérique $C_{k+1}$ au point $\hat{x}_{k+1|k} = [1, 2, 0]^T$.
2. **Version distance euclidienne exacte** ($h_i(x) = \sqrt{(x_{Li} - q_x)^2 + (y_{Li} - q_y)^2}$) :
   - Donne la formule littérale de $C_{k+1}$.
   - Calcule la matrice numérique $C_{k+1}$ au même point $\hat{x}_{k+1|k} = [1, 2, 0]^T$. *(Indice : les distances valent $d_1 = 5$ et $d_2 = 3$ !)*

#### Exercice 5.2 — Jacobienne $C_k$ pour un capteur d'angle (*bearing*)
Un unicycle d'état $x_k = [q_{x,k}, q_{y,k}, q_{\theta,k}]^T$ utilise une caméra pour mesurer l'angle relatif vers un amer connu $(l_x, l_y)$ :
$$h(x_k) = \operatorname{atan2}(l_y - q_{y,k},\; l_x - q_{x,k}) - q_{\theta,k}$$
*(Rappel mathématique : $\dfrac{d}{du}\arctan(u) = \dfrac{1}{1 + u^2}$, et pour $u = \dfrac{Y}{X}$, on a $\dfrac{\partial}{\partial X}\arctan\left(\dfrac{Y}{X}\right) = \dfrac{-Y}{X^2 + Y^2}$ et $\dfrac{\partial}{\partial Y}\arctan\left(\dfrac{Y}{X}\right) = \dfrac{X}{X^2 + Y^2}$.)*
1. En posant $X = l_x - q_{x,k}$ et $Y = l_y - q_{y,k}$ (attention au signe de $\frac{\partial X}{\partial q_{x,k}} = -1$ et $\frac{\partial Y}{\partial q_{y,k}} = -1$ !), calcule les 3 composantes de la Jacobienne $C_k = \frac{\partial h}{\partial x_k}$ (taille $1 \times 3$).
2. Pourquoi la 3e colonne de $C_k$ vaut-elle $-1$ ici alors qu'elle valait $0$ pour un capteur de distance ?

---

### Sous-thème 3.6 — Passer de l'EKF à l'EKF-SLAM

#### Exercice 6.1 — Unicycle : de l'EKF à l'EKF-SLAM avec 1 amer (type Annale Janv. 2024 Q4f)
On reprend l'unicycle avec 1 amer $(l_x, l_y)$ dont la position est maintenant **INCONNUE** :
$$q_{x,k+1} = q_{x,k} + v_k\cos(q_{\theta,k})\Delta t, \qquad q_{y,k+1} = q_{y,k} + v_k\sin(q_{\theta,k})\Delta t, \qquad q_{\theta,k+1} = q_{\theta,k} + \omega_k\Delta t$$
1. Définis le **nouveau vecteur d'état** $x_k$ (et précise sa dimension).
2. Définis le **nouveau modèle d'état** $f(x_k, u_k)$ en justifiant les équations ajoutées.
3. Le **modèle de mesure** $h(x_k)$ (distance au carré vers l'amer) change-t-il ? Explique précisément ce qui change.
4. Écris explicitement les nouvelles matrices Jacobiennes **$A_k$** ($5 \times 5$) et **$C_k$** ($1 \times 5$). Quelle est maintenant la taille de la matrice de covariance $\hat{\Sigma}_k$ ?

#### Exercice 6.2 — Quadrirotor planaire en EKF-SLAM avec 2 amers (variante Annale 2024 / 2025)
On reprend le quadrirotor planaire dans le plan $X$-$Z$ (état robot $q_k = [p_{x,k}, p_{z,k}, v_{x,k}, v_{z,k}, \theta_k, \omega_k]^T \in \mathbb{R}^6$). Le drone observe maintenant **2 amers de positions inconnues** $m_1 = (m_{1,x}, m_{1,z})$ et $m_2 = (m_{2,x}, m_{2,z})$ via un capteur mesurant la distance au carré vers chaque amer.
1. Quel est le nouveau vecteur d'état $x_k$ et quelle est sa dimension ?
2. Donne la structure par blocs de la nouvelle matrice $A_k$ (précise la dimension de chaque bloc).
3. Écris la nouvelle matrice $C_k$ (taille $2 \times 10$).
4. **Question de compréhension :** Pourquoi dans EKF-SLAM la matrice $A_k$ a-t-elle une simple matrice identité $I$ sur le bloc des amers (et des zéros hors blocs), alors que $C_k$ relie le robot et les amers par des termes non nuls ? Comment le filtre arrive-t-il alors à améliorer l'estimation de la position des amers ?

---
---

## CORRIGÉS DÉTAILLÉS

### Corrigé 1.1
1. **Localisation & importance :**
   - La **localisation** consiste à déterminer la position (et l'orientation / l'état) la plus probable d'un robot mobile dans une **carte connue** de l'environnement, à partir de ses commandes (odométrie) et de ses mesures capteurs bruitées (*« Où suis-je ? »*).
   - Elle est fondamentale pour :
     1. **Le contrôle (commande) :** les contrôleurs (ex. retour d'état, *feedback linearization*) ont besoin de l'état réel du robot pour calculer les commandes qui le stabilisent.
     2. **La planification de trajectoire / suivi de chemin :** le robot doit connaître sa position courante pour suivre un chemin planifié ou éviter les obstacles.
2. **Observateur d'état :**
   - C'est un algorithme (bloc) qui reconstruit une estimation $\hat{x}$ de l'état interne non mesurable (ou bruité) $x$ à partir des entrées $u$, des mesures $z$ et d'un modèle mathématique du système.
   - Un modèle seul (en boucle ouverte) ne suffit pas car tout modèle est imparfait et soumis à des incertitudes (glissement, vent, erreur d'initialisation) : l'estimation dérive indéfiniment si on ne la corrige pas avec l'erreur de sortie $e = z - \hat{z}$.
3. **État d'un robot :**
   - C'est l'**ensemble minimal de variables qui décrit le système de manière unique**.
   - **Exemples :**
     - Un **robot unicycle 2D** : $x = [q_x, q_y, q_\theta]^T$ (position $(x,y)$ et orientation $\theta$).
     - Un **bras robotique à 2 articulations** : $x = [q_1, q_2, \dot{q}_1, \dot{q}_2]^T$ (angles et vitesses articulaires). *(Ou encore : une voiture 1D $x = [p, v]^T$.)*

### Corrigé 1.2
1. **Sortie $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ :**
   - L'EKF suppose que l'état suit une **distribution Gaussienne**, entièrement décrite par sa moyenne et sa covariance (de plus, le filtre étant récursif, les deux sont nécessaires pour l'itération suivante).
   - $\hat{x}_{k+1}$ donne la **moyenne** = l'estimation la plus probable de l'état du robot.
   - $\hat{\Sigma}_{k+1}$ donne la **matrice de covariance** = l'incertitude sur chaque composante (diagonale) et les corrélations entre erreurs (hors diagonale).
2. Position/pose la plus probable : $q_x = 3.0\text{ m}$, $q_y = -1.5\text{ m}$, $q_\theta = 0.5\text{ rad}$.
3. On regarde la **diagonale** de $\hat{\Sigma}_{k+1}$ (les variances $\sigma^2$) et on prend leur racine carrée pour avoir l'écart-type $\sigma$ :
   - $\sigma_x^2 = 0.04 \implies \sigma_x = \sqrt{0.04} = 0.2\text{ m}$.
   - $\sigma_y^2 = 0.25 \implies \sigma_y = \sqrt{0.25} = 0.5\text{ m}$ (**la plus grande incertitude !**).
   - $\sigma_\theta^2 = 0.01 \implies \sigma_\theta = \sqrt{0.01} = 0.1\text{ rad}$.
   - Intervalle à $68\%$ ($\mu \pm 1\sigma$) pour $q_y$ : $[-1.5 - 0.5,\; -1.5 + 0.5] = [-2.0\text{ m},\; -1.0\text{ m}]$.
4. $\Sigma_{1,2} = 0.01 > 0$ signifie que les erreurs d'estimation sur $q_x$ et $q_y$ sont **positivement corrélées** (si $q_x$ est surestimé, $q_y$ a tendance à l'être aussi). $\Sigma_{1,3} = 0$ signifie que l'erreur sur $q_x$ et l'erreur sur $q_\theta$ sont **non corrélées**.

---

### Corrigé 2.1
Rappel des matrices 1D : $A = 1$, $B = 1$, $C = 1$.

**1. Itération $k = 0 \to 1$** ($\hat{x}_0 = 2$, $\hat{\Sigma}_0 = 1$, $u_0 = 3$, $R_0 = 1$, $z_1 = 6$, $Q_1 = 2$) :
- **Prédiction :**
  - $\hat{x}_{1|0} = A\hat{x}_0 + Bu_0 = 1 \times 2 + 1 \times 3 = \mathbf{5\text{ m}}$
  - $\hat{\Sigma}_{1|0} = A\hat{\Sigma}_0 A^T + R_0 = 1 \times 1 \times 1 + 1 = \mathbf{2\text{ m}^2}$ *(l'incertitude a doublé !)*
- **Correction :**
  - Résidu : $s_1 = z_1 - C\hat{x}_{1|0} = 6 - 5 = \mathbf{1\text{ m}}$
  - Gain de Kalman : $K_1 = \dfrac{\hat{\Sigma}_{1|0} C}{C\hat{\Sigma}_{1|0} C + Q_1} = \dfrac{2}{2 + 2} = \mathbf{\dfrac{1}{2} = 0.5}$ *(on fait autant confiance à la prédiction qu'au capteur car $\hat{\Sigma}_{1|0} = Q_1 = 2$)*
  - État mis à jour : $\hat{x}_1 = \hat{x}_{1|1} = \hat{x}_{1|0} + K_1 s_1 = 5 + 0.5 \times 1 = \mathbf{5.5\text{ m}}$ *(pile au milieu entre $5$ et $6$ !)*
  - Covariance mise à jour : $\hat{\Sigma}_1 = \hat{\Sigma}_{1|1} = (1 - K_1 C)\hat{\Sigma}_{1|0} = (1 - 0.5) \times 2 = \mathbf{1\text{ m}^2}$

**2. Itération $k = 1 \to 2$** ($\hat{x}_1 = 5.5$, $\hat{\Sigma}_1 = 1$, $u_1 = 2$, $R_1 = 1$, $z_2 = 8$, $Q_2 = 1$) :
- **Prédiction :**
  - $\hat{x}_{2|1} = 5.5 + 2 = \mathbf{7.5\text{ m}}$
  - $\hat{\Sigma}_{2|1} = 1 + 1 = \mathbf{2\text{ m}^2}$
- **Correction :**
  - Résidu : $s_2 = 8 - 7.5 = \mathbf{0.5\text{ m}}$
  - Gain de Kalman : $K_2 = \dfrac{2}{2 + 1} = \mathbf{\dfrac{2}{3} \approx 0.667}$ *(le capteur est plus précis que notre prédiction, donc il pèse $2/3$ !)*
  - État mis à jour : $\hat{x}_2 = 7.5 + \dfrac{2}{3} \times 0.5 = \dfrac{15}{2} + \dfrac{1}{3} = \mathbf{\dfrac{47}{6} \approx 7.833\text{ m}}$
  - Covariance mise à jour : $\hat{\Sigma}_2 = \left(1 - \dfrac{2}{3}\right) \times 2 = \mathbf{\dfrac{2}{3} \approx 0.667\text{ m}^2}$

**3. Observation :** À chaque **prédiction**, la variance $\hat{\Sigma}$ **augmente** (à cause du bruit de processus $+R_k$). À chaque **correction**, la variance $\hat{\Sigma}$ **diminue** (grâce à l'information apportée par la mesure $z$, multipliée par $1 - K < 1$).

### Corrigé 2.2
1. **$R_k$** = covariance du **bruit de processus** $\delta_k$ (modèle de mouvement). **$Q_k$** = covariance du **bruit de mesure** $\epsilon_k$ (capteur).
2. Cas limites :
   - Si $Q_{k+1} \to 0$ (capteur parfait) : $K_{k+1} \to \dfrac{\hat{\Sigma}_{k+1|k}}{\hat{\Sigma}_{k+1|k} + 0} = \mathbf{1}$. Alors $\hat{x}_{k+1|k+1} = \hat{x}_{k+1|k} + 1\cdot(z_{k+1} - \hat{x}_{k+1|k}) = \mathbf{z_{k+1}}$ (on croit le capteur à 100% et $\hat{\Sigma}_{k+1|k+1} \to 0$).
   - Si $Q_{k+1} \to +\infty$ (capteur totalement bruité) : $K_{k+1} \to \mathbf{0}$. Alors $\hat{x}_{k+1|k+1} = \mathbf{\hat{x}_{k+1|k}}$ (on ignore complètement la mesure et on garde la prédiction !).
3. **3 hypothèses du KF :** (1) système linéaire, (2) bruits de processus et de mesure Gaussiens de moyenne nulle, (3) état initial/courant Gaussien.
   **Différences KF vs EKF :**
   - KF s'applique aux systèmes **linéaires** et est **optimal exact**.
   - EKF s'applique aux systèmes **non linéaires** : il remplace les équations linéaires de prédiction d'état et de mesure par les fonctions non linéaires $f(\hat{x}_{k|k}, u_k)$ et $h(\hat{x}_{k+1|k})$, et **linéarise localement** la dynamique et le capteur à chaque itération via les matrices Jacobiennes $A_k = \frac{\partial f}{\partial x}$ et $C_{k+1} = \frac{\partial h}{\partial x}$ pour propager la covariance et calculer le gain $K_{k+1}$. Il est donc approximatif (sous-optimal).

---

### Corrigé 3.1
1. Vecteur d'état : $x_k = \begin{bmatrix} x_k & y_k & v_k & \theta_k \end{bmatrix}^T \in \mathbb{R}^4$. Vecteur d'entrées : $u_k = \begin{bmatrix} a_k & \omega_k \end{bmatrix}^T \in \mathbb{R}^2$.
2. Par intégration d'Euler ($q_{k+1} = q_k + \dot{q}_k \Delta t$) :
   $$f(x_k, u_k) = \begin{bmatrix} x_k + v_k \cos(\theta_k)\Delta t \\ y_k + v_k \sin(\theta_k)\Delta t \\ v_k + a_k \Delta t \\ \theta_k + \omega_k \Delta t \end{bmatrix}$$
3. Le système est **non linéaire** à cause des produits $v_k\cos(\theta_k)$ et $v_k\sin(\theta_k)$ (fonctions trigonométriques de $\theta_k$ multipliées par la variable d'état $v_k$). Il faut donc utiliser un **EKF** (et non un KF linéaire).

### Corrigé 3.2
1. **Sonar (2 amers $\implies z_k \in \mathbb{R}^2$) :**
   - Version distance euclidienne exacte :
     $$h(x_k) = \begin{bmatrix} \sqrt{(x_{L1} - q_{x,k})^2 + (y_{L1} - q_{y,k})^2} \\ \sqrt{(x_{L2} - q_{x,k})^2 + (y_{L2} - q_{y,k})^2} \end{bmatrix}$$
   - Version simplifiée du cours (distance au carré) :
     $$h(x_k) = \begin{bmatrix} (x_{L1} - q_{x,k})^2 + (y_{L1} - q_{y,k})^2 \\ (x_{L2} - q_{x,k})^2 + (y_{L2} - q_{y,k})^2 \end{bmatrix}$$
2. **Caméra (*bearing*, 1 amer $\implies z_k \in \mathbb{R}^1$) :**
   $$h(x_k) = \operatorname{atan2}(y_{L1} - q_{y,k},\; x_{L1} - q_{x,k}) - q_{\theta,k}$$
   *(Note : la slide 12 du cours écrit parfois l'angle global $\operatorname{atan2}(y_{L1} - q_{y,k}, x_{L1} - q_{x,k})$ ; si l'angle est mesuré par rapport à l'avant du robot, on retranche $q_{\theta,k}$.)*
3. **Lidar (position relative cartésienne, 1 amer $\implies z_k \in \mathbb{R}^2$) :**
   $$h(x_k) = \begin{bmatrix} x_{L1} - q_{x,k} \\ y_{L1} - q_{y,k} \end{bmatrix}$$
   **Oui**, ce modèle de mesure est **linéaire** (affine) en $x_k$ ! On peut même écrire $h(x_k) = \begin{bmatrix} x_{L1} \\ y_{L1} \end{bmatrix} + \begin{bmatrix} -1 & 0 & 0 \\ 0 & -1 & 0 \end{bmatrix} x_k$ (sa Jacobienne $C_k = \begin{bmatrix} -1 & 0 & 0 \\ 0 & -1 & 0 \end{bmatrix}$ est constante !).

---

### Corrigé 4.1
1. $x_k \in \mathbb{R}^4$ et $f \in \mathbb{R}^4$, donc $A_k$ est de taille **$4 \times 4$**.
2. Colonnes dans l'ordre $(x_k, y_k, v_k, \theta_k)$ :
   - Ligne 1 ($f_1 = x_k + v_k\cos\theta_k\Delta t$) : $\big[\; 1,\;\; 0,\;\; \Delta t\cos\theta_k,\;\; -v_k\Delta t\sin\theta_k \;\big]$
   - Ligne 2 ($f_2 = y_k + v_k\sin\theta_k\Delta t$) : $\big[\; 0,\;\; 1,\;\; \Delta t\sin\theta_k,\;\; v_k\Delta t\cos\theta_k \;\big]$
   - Ligne 3 ($f_3 = v_k + a_k\Delta t$) : $\big[\; 0,\;\; 0,\;\; 1,\;\; 0 \;\big]$ *(car $a_k$ est une commande, pas dans $x_k$ !)*
   - Ligne 4 ($f_4 = \theta_k + \omega_k\Delta t$) : $\big[\; 0,\;\; 0,\;\; 0,\;\; 1 \;\big]$ *(car $\omega_k$ est une commande !)*
   $$A_k = \begin{bmatrix} 1 & 0 & \Delta t\cos(\theta_k) & -v_k\Delta t\sin(\theta_k) \\ 0 & 1 & \Delta t\sin(\theta_k) & v_k\Delta t\cos(\theta_k) \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}_{x_k = \hat{x}_{k|k}}$$
3. Au point $v_k = 2$, $\theta_k = \pi/2$ ($\cos(\pi/2) = 0$, $\sin(\pi/2) = 1$), $\Delta t = 0.5$ :
   - $\Delta t\cos(\pi/2) = 0$, $\quad -v_k\Delta t\sin(\pi/2) = -2 \times 0.5 \times 1 = -1$
   - $\Delta t\sin(\pi/2) = 0.5$, $\quad v_k\Delta t\cos(\pi/2) = 0$
   $$A_k = \begin{bmatrix} 1 & 0 & 0 & -1 \\ 0 & 1 & 0.5 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
   Les commandes $a_k$ et $\omega_k$ **n'interviennent pas** dans $A_k$ car elles apparaissent de façon purement additive (et non multipliées par une variable d'état).

### Corrigé 4.2
1. $A_k = \left.\frac{\partial f(x_k, u_k)}{\partial x_k}\right|_{\hat{x}_{k|k}}$ est la **matrice Jacobienne du modèle d'état $f$** par rapport à l'état $x_k$, évaluée à l'estimation courante $\hat{x}_{k|k}$. Elle sert à **linéariser localement la dynamique** du drone afin de propager la matrice de covariance $\hat{\Sigma}_{k+1|k} = A_k \hat{\Sigma}_{k|k} A_k^T + R_k$.
2. Colonnes dans l'ordre $(p_{x,k}, p_{z,k}, v_{x,k}, v_{z,k}, \theta_k, \omega_k)$ :
   $$A_k = \begin{bmatrix}
   1 & 0 & \Delta t & 0 & 0 & 0 \\
   0 & 1 & 0 & \Delta t & 0 & 0 \\
   0 & 0 & 1 & 0 & -\dfrac{T_k}{m}\Delta t\cos(\hat{\theta}_{k|k}) & 0 \\
   0 & 0 & 0 & 1 & -\dfrac{T_k}{m}\Delta t\sin(\hat{\theta}_{k|k}) & 0 \\
   0 & 0 & 0 & 0 & 1 & \Delta t \\
   0 & 0 & 0 & 0 & 0 & 1
   \end{bmatrix}$$
3. Ni $g$ (constante physique) ni $\tau_k$ (entrée / commande du système) ne dépendent d'aucune variable de l'état $x_k$ : les termes $-g\Delta t$ et $+\frac{\tau_k}{I}\Delta t$ ont donc une dérivée partielle **nulle** par rapport à toutes les composantes de $x_k$. *(En revanche, $T_k$ reste présent dans $A_k$ parce qu'il est multiplié par $\sin\theta_k$ et $\cos\theta_k$ !)*

---

### Corrigé 5.1
1. **Version distance au carré :**
   - Formule littérale ($2 \times 3$, colonnes $q_x, q_y, q_\theta$) :
     $$C_{k+1} = \begin{bmatrix} -2(x_{L1} - q_x) & -2(y_{L1} - q_y) & 0 \\ -2(x_{L2} - q_x) & -2(y_{L2} - q_y) & 0 \end{bmatrix}_{\hat{x}_{k+1|k}}$$
   - Évaluation numérique en $(q_x, q_y, q_\theta) = (1, 2, 0)$ avec $L_1 = (4, 6)$ et $L_2 = (1, -1)$ :
     - $x_{L1} - q_x = 4 - 1 = 3 \implies -2(3) = -6$ ; $\quad y_{L1} - q_y = 6 - 2 = 4 \implies -2(4) = -8$.
     - $x_{L2} - q_x = 1 - 1 = 0 \implies -2(0) = 0$ ; $\quad y_{L2} - q_y = -1 - 2 = -3 \implies -2(-3) = +6$.
     $$C_{k+1} = \begin{bmatrix} -6 & -8 & 0 \\ 0 & 6 & 0 \end{bmatrix}$$
2. **Version distance euclidienne exacte :**
   - En posant $d_i = \sqrt{(x_{Li} - q_x)^2 + (y_{Li} - q_y)^2}$ :
     $$C_{k+1} = \begin{bmatrix} \dfrac{-(x_{L1} - q_x)}{d_1} & \dfrac{-(y_{L1} - q_y)}{d_1} & 0 \\[8pt] \dfrac{-(x_{L2} - q_x)}{d_2} & \dfrac{-(y_{L2} - q_y)}{d_2} & 0 \end{bmatrix}_{\hat{x}_{k+1|k}}$$
   - Évaluation numérique : $d_1 = \sqrt{3^2 + 4^2} = 5$, $d_2 = \sqrt{0^2 + (-3)^2} = 3$ :
     $$C_{k+1} = \begin{bmatrix} -3/5 & -4/5 & 0 \\ 0 & 3/3 & 0 \end{bmatrix} = \begin{bmatrix} -0.6 & -0.8 & 0 \\ 0 & 1 & 0 \end{bmatrix}$$

### Corrigé 5.2
1. On pose $X = l_x - q_{x,k}$ et $Y = l_y - q_{y,k}$, avec $\frac{\partial X}{\partial q_{x,k}} = -1$ et $\frac{\partial Y}{\partial q_{y,k}} = -1$ :
   - $\dfrac{\partial h}{\partial q_{x,k}} = \dfrac{\partial h}{\partial X} \cdot \dfrac{\partial X}{\partial q_{x,k}} = \dfrac{-Y}{X^2 + Y^2} \cdot (-1) = \dfrac{l_y - q_{y,k}}{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2}$
   - $\dfrac{\partial h}{\partial q_{y,k}} = \dfrac{\partial h}{\partial Y} \cdot \dfrac{\partial Y}{\partial q_{y,k}} = \dfrac{X}{X^2 + Y^2} \cdot (-1) = \dfrac{-(l_x - q_{x,k})}{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2}$
   - $\dfrac{\partial h}{\partial q_{\theta,k}} = -1$
   $$C_k = \begin{bmatrix} \dfrac{l_y - q_{y,k}}{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2} & \dfrac{-(l_x - q_{x,k})}{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2} & -1 \end{bmatrix}_{x_k = \hat{x}_{k|k-1}}$$
2. Parce que l'angle mesuré par la caméra dépend directement de l'orientation $q_{\theta,k}$ du robot (si le robot tourne de $+10^\circ$, l'amer apparaît déplacé de $-10^\circ$ dans son champ de vision !), contrairement à la distance qui ne dépend pas de l'orientation du robot.

---

### Corrigé 6.1
1. **Nouveau vecteur d'état** (dimension $5 = 3\text{ robot} + 2\text{ amer}$) :
   $$x_k = \begin{bmatrix} q_{x,k} & q_{y,k} & q_{\theta,k} & l_{x,k} & l_{y,k} \end{bmatrix}^T \in \mathbb{R}^5$$
2. **Nouveau modèle d'état** : l'amer étant fixe (statique), sa dynamique est nulle ($l_{x,k+1} = l_{x,k}$, $l_{y,k+1} = l_{y,k}$) :
   $$f(x_k, u_k) = \begin{bmatrix} q_{x,k} + v_k\cos(q_{\theta,k})\Delta t \\ q_{y,k} + v_k\sin(q_{\theta,k})\Delta t \\ q_{\theta,k} + \omega_k\Delta t \\ l_{x,k} \\ l_{y,k} \end{bmatrix}$$
3. **Modèle de mesure :** la formule algébrique reste $h(x_k) = (l_{x,k} - q_{x,k})^2 + (l_{y,k} - q_{y,k})^2$ (ou $\sqrt{\dots}$), **mais** $(l_{x,k}, l_{y,k})$ ne sont plus des constantes connues : ce sont désormais des **variables d'état** estimées par le filtre ! Par conséquent, la Jacobienne $C_k$ gagne 2 nouvelles colonnes non nulles correspondant aux dérivées par rapport à $l_{x,k}$ et $l_{y,k}$.
4. **Nouvelles Jacobiennes et taille de $\hat{\Sigma}_k$ :**
   $$A_k = \begin{bmatrix} 1 & 0 & -v_k\Delta t\sin(q_{\theta,k}) & 0 & 0 \\ 0 & 1 & v_k\Delta t\cos(q_{\theta,k}) & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{bmatrix} \quad (5 \times 5)$$
   $$C_k = \begin{bmatrix} -2(l_{x,k} - q_{x,k}) & -2(l_{y,k} - q_{y,k}) & 0 & +2(l_{x,k} - q_{x,k}) & +2(l_{y,k} - q_{y,k}) \end{bmatrix} \quad (1 \times 5)$$
   *(Ou en version distance euclidienne : diviser chaque terme par $d = \sqrt{(l_{x,k} - q_{x,k})^2 + (l_{y,k} - q_{y,k})^2}$ et retirer les facteurs $2$.)*
   La matrice de covariance $\hat{\Sigma}_k$ passe de taille $3 \times 3$ à **$5 \times 5$**.

### Corrigé 6.2
1. **Nouveau vecteur d'état** (dimension $6 + 2 \times 2 = \mathbf{10}$) :
   $$x_k = \begin{bmatrix} p_{x,k} & p_{z,k} & v_{x,k} & v_{z,k} & \theta_k & \omega_k & m_{1,x} & m_{1,z} & m_{2,x} & m_{2,z} \end{bmatrix}^T \in \mathbb{R}^{10}$$
2. **Structure par blocs de $A_k$ ($10 \times 10$) :**
   $$A_k = \begin{bmatrix} A_{\text{drone},k} & 0_{6 \times 4} \\ 0_{4 \times 6} & I_{4} \end{bmatrix}$$
   où $A_{\text{drone},k}$ ($6 \times 6$) est la Jacobienne du quadrirotor de l'Exercice 4.2, $0_{6\times 4}$ et $0_{4\times 6}$ sont des blocs nuls, et $I_4$ est la matrice identité $4 \times 4$ (amers statiques).
3. **Nouvelle matrice $C_k$ ($2 \times 10$, distance au carré) :**
   $$C_k = \begin{bmatrix}
   -2(m_{1,x} - p_{x,k}) & -2(m_{1,z} - p_{z,k}) & 0 & 0 & 0 & 0 & +2(m_{1,x} - p_{x,k}) & +2(m_{1,z} - p_{z,k}) & 0 & 0 \\
   -2(m_{2,x} - p_{x,k}) & -2(m_{2,z} - p_{z,k}) & 0 & 0 & 0 & 0 & 0 & 0 & +2(m_{2,x} - p_{x,k}) & +2(m_{2,z} - p_{z,k})
   \end{bmatrix}$$
4. **Compréhension :**
   - Dans la **prédiction** ($A_k$), le déplacement du robot ne fait pas bouger physiquement les amers (et les amers ne déplacent pas le robot) $\implies$ les blocs hors diagonale de $A_k$ sont nuls et le bloc des amers est $I$.
   - En revanche, dans la **correction** ($C_k$), chaque mesure de distance dépend à la fois de la position du robot **et** de celle de l'amer observé. Cela crée des **termes non nuls dans $C_k$**, qui génèrent des **corrélations (termes hors diagonale) dans $\hat{\Sigma}_k$** et des poids non nuls dans le gain de Kalman $K_{k+1}$ pour les amers : ainsi, chaque nouvelle observation corrige simultanément la position estimée du robot **et** celle des amers !
