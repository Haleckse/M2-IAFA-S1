# Fiche 03 — Localisation : Filtre de Kalman (KF), EKF & EKF-SLAM

> **Poids à l'examen : 5 à 9 points sur 20 !** (le plus gros bloc de l'examen : **5/20** en janv. 2024, **9/20** en juin 2024, **7/20** en janv. 2025).
> **Bonne nouvelle :** le pseudocode de l'EKF est **IMPRIMÉ** sur le sujet d'examen ! Ce qu'on attend de toi, c'est de comprendre ce qu'il fait, d'expliquer les concepts, de dériver $A_k$ et $C_k$, et de savoir passer à l'EKF-SLAM.
> **Supports de cours couverts :** `MRN-06-Kalman.pdf` (100% des slides) et `MRN-07-SLAM_new.pdf` (slides 1 à 15 : EKF-SLAM).

---

## 0. Boîte à outils « Zéro Panique » (avant de commencer)

Si tu n'as jamais vu (ou si tu as oublié) les **Gaussiennes**, la **covariance** et les **matrices Jacobiennes**, lis ces 3 minutes d'explication. Tout le reste de la fiche deviendra limpide.

### A. Pourquoi des probabilités ? (La Gaussienne)
Dans la vraie vie, un robot ne connaît **jamais** sa position au millimètre près : ses roues glissent, ses capteurs (GPS, sonar, lidar) ont du **bruit**.
Au lieu de dire *« Je suis exactement à $x = 5\text{ m}$ »*, le robot dit :
> *« Ma position la plus probable est $\mu = 5\text{ m}$, avec une incertitude (variance) $\sigma^2 = 0.25\text{ m}^2$ (soit un écart-type $\sigma = 0.5\text{ m}$). »*

Cette incertitude est modélisée par une **loi Gaussienne** (courbe en cloche) :
- **En 1D :** notée $\mathcal{N}(\mu, \sigma^2)$, de densité :
  $$f_X(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$$
  - $\mu = E[X]$ est la **moyenne** (le sommet de la cloche = meilleure estimation).
  - $\sigma^2$ est la **variance** (largeur de la cloche : petite = confiant, grande = flou).
  - *Exemple du cours (radar routier)* : vitesse mesurée $= 70\text{ mph}$, écart-type $\sigma = 5\text{ mph} \implies$ la probabilité d'être dans $[\mu - \sigma, \mu + \sigma] = [65, 75]\text{ mph}$ est de **$68{,}26\%$**.
- **En $n$ dimensions** (ex. un robot décrit par $x = [q_x, q_y, q_\theta]^T \in \mathbb{R}^3$) : notée $\mathcal{N}(\mu, \Sigma_X)$, de densité :
  $$f_X(x) = \frac{1}{\sqrt{(2\pi)^n |\Sigma_X|}} \exp\left(-\frac{1}{2}(x - \mu)^T \Sigma_X^{-1} (x - \mu)\right)$$
  - $\mu \in \mathbb{R}^n$ est le **vecteur moyen** (l'état estimé $\hat{x}$).
  - $\Sigma_X = E\big[(X - \mu)(X - \mu)^T\big] \in \mathbb{R}^{n \times n}$ est la **matrice de covariance** (symétrique, de taille $n \times n$) :
    - **Sur la diagonale** $\Sigma_{ii}$ : la **variance** (= incertitude au carré) de la $i$-ème variable (ex. $\sigma_{x}^2, \sigma_{y}^2, \sigma_{\theta}^2$).
    - **Hors diagonale** $\Sigma_{ij}$ ($i \neq j$) : la **covariance** (= corrélation entre l'erreur de la variable $i$ et l'erreur de la variable $j$). Si $\Sigma_{ij} = 0$, les deux erreurs sont non corrélées.

### B. Qu'est-ce qu'une dérivée partielle $\frac{\partial f}{\partial x}$ ?
C'est une dérivée **toute simple** où une seule variable bouge et **toutes les autres lettres sont traitées comme des constantes** (comme si c'était le nombre $5$).

**Exemples ultra-rapides :**
Soit $g(x, y, \theta) = x + v \Delta t \cos\theta$ (où $v$ et $\Delta t$ sont des entrées/constantes) :
- $\dfrac{\partial g}{\partial x} = 1$ (car $x$ se dérive en $1$, et $v\Delta t \cos\theta$ ne contient pas $x \implies$ dérivée $= 0$).
- $\dfrac{\partial g}{\partial y} = 0$ (il n'y a pas de $y$ dans la formule !).
- $\dfrac{\partial g}{\partial \theta} = -v\Delta t \sin\theta$ (car $(\cos\theta)' = -\sin\theta$ et $v\Delta t$ reste devant comme une constante).

**Rappels de dérivées indispensables pour l'examen :**

| Fonction de $x$ | Dérivée par rapport à $x$ |
| :--- | :--- |
| $c$ (constante, ou autre variable $y, \theta, u_k, g, m, \Delta t\dots$) | $0$ |
| $a \cdot x$ | $a$ |
| $\sin(\theta)$ par rapport à $\theta$ | $+\cos(\theta)$ |
| $\cos(\theta)$ par rapport à $\theta$ | $-\sin(\theta)$ |
| $(x_L - x)^2$ par rapport à $x$ | $-2(x_L - x) = 2(x - x_L)$ |
| $(x_L - x)^2$ par rapport à $x_L$ | $+2(x_L - x)$ |
| $\sqrt{(x_L - x)^2 + (y_L - y)^2}$ par rapport à $x$ | $\dfrac{-(x_L - x)}{\sqrt{(x_L - x)^2 + (y_L - y)^2}} = \dfrac{x - x_L}{\sqrt{(x_L - x)^2 + (y_L - y)^2}}$ |
| $\sqrt{(x_L - x)^2 + (y_L - y)^2}$ par rapport à $x_L$ | $\dfrac{+(x_L - x)}{\sqrt{(x_L - x)^2 + (y_L - y)^2}}$ |

> **Astuce signe :** Dans $(x_L - x)^2$, le « $-$ » devant $x$ sort toujours par la règle de la chaîne : $\big((x_L - x)^2\big)'_x = 2(x_L - x) \times (-1) = -2(x_L - x)$.
> Et pour la racine carrée : $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$, donc le $2$ du numérateur et le $2$ du dénominateur se simplifient !

### C. Qu'est-ce qu'une matrice Jacobienne ?
Si une fonction vectorielle $f(x)$ possède **$p$ lignes** (sorties $f_1, \dots, f_p$) et dépend d'un vecteur d'état $x$ à **$n$ variables** ($x_1, \dots, x_n$), sa **matrice Jacobienne** est simplement le **tableau de taille $p \times n$** de toutes les dérivées partielles :
$$J = \frac{\partial f}{\partial x} = \begin{bmatrix} \dfrac{\partial f_1}{\partial x_1} & \dfrac{\partial f_1}{\partial x_2} & \cdots & \dfrac{\partial f_1}{\partial x_n} \\[8pt] \dfrac{\partial f_2}{\partial x_1} & \dfrac{\partial f_2}{\partial x_2} & \cdots & \dfrac{\partial f_2}{\partial x_n} \\[4pt] \vdots & \vdots & \ddots & \vdots \\[4pt] \dfrac{\partial f_p}{\partial x_1} & \dfrac{\partial f_p}{\partial x_2} & \cdots & \dfrac{\partial f_p}{\partial x_n} \end{bmatrix}$$

> **Règle d'or anti-erreur :**
> - **Chaque LIGNE** correspond à **une équation** ($f_1, f_2, \dots$ ou $h_1, h_2, \dots$).
> - **Chaque COLONNE** correspond à **une variable de l'état** ($x_1, x_2, \dots, x_n$), **dans l'ordre exact** où tu as écrit le vecteur $x_k$ !
> - On dérive **UNIQUEMENT par rapport aux variables de l'état $x_k$**, **JAMAIS** par rapport aux commandes $u_k$ (comme $v_k, \omega_k, T_k, \tau_k$ si elles ne sont pas dans $x_k$).

### D. Tableau récapitulatif de TOUTES les variables & notations

*(Notations : $n$ = nombre de variables dans l'état $x_k$, $r$ = nombre de commandes dans $u_k$, $p$ = nombre de mesures capteur dans $z_k$, $M$ = nombre d'amers en EKF-SLAM.)*

| Symbole | Nom & Signification | Taille | Où il apparaît |
| :--- | :--- | :---: | :--- |
| **$k$** | Indice du pas de temps discret ($k = 0, 1, 2, \dots$) | scalaire | Partout |
| **$\Delta t$** | Pas de temps d'intégration / d'échantillonnage ($t_{k+1} - t_k$) | scalaire | Modèle discret $f$ |
| **$x_k$** | **Vecteur d'état réel** du système à l'instant $k$ (inconnu, à estimer) | $n \times 1$ | KF, EKF, EKF-SLAM |
| **$u_k$** | **Vecteur de commandes / entrées** envoyées aux moteurs (connu) | $r \times 1$ | Prédiction |
| **$z_k$** | **Vecteur de mesures** renvoyées par les capteurs (GPS, sonar, lidar...) | $p \times 1$ | Correction |
| **$\hat{x}_k$** (ou $\hat{x}_{k\|k}$) | **État estimé** (moyenne de la Gaussienne) à $k$ après mesure $z_k$ | $n \times 1$ | Entrée / Sortie |
| **$\hat{x}_{k+1\|k}$** | **État prédit** à $k+1$ (avant d'avoir intégré la mesure $z_{k+1}$) | $n \times 1$ | Prédiction |
| **$\hat{x}_{k+1\|k+1}$** | **État corrigé** à $k+1$ (après intégration de $z_{k+1}$) $= \hat{x}_{k+1}$ | $n \times 1$ | Correction / Sortie |
| **$\hat{\Sigma}_k$** (ou $\hat{\Sigma}_{k\|k}$) | **Matrice de covariance estimée** (incertitude sur $\hat{x}_k$) | $n \times n$ | Entrée / Sortie |
| **$\hat{\Sigma}_{k+1\|k}$** | **Covariance prédite** (augmente à cause de $+R_k$) | $n \times n$ | Prédiction |
| **$\hat{\Sigma}_{k+1\|k+1}$** | **Covariance corrigée** (diminue après mesure) $= \hat{\Sigma}_{k+1}$ | $n \times n$ | Correction / Sortie |
| **$f(x_k, u_k)$** | **Modèle d'état** (dynamique non linéaire : prédit $x_{k+1}$ sans bruit) | $n \times 1$ | EKF (Prédiction) |
| **$h(x_k)$** | **Modèle de mesure** (capteur non linéaire : prédit $z_k$ sans bruit) | $p \times 1$ | EKF (Correction) |
| **$\delta_k$** | **Bruit de processus** (glissement, vent...), $\delta_k \sim \mathcal{N}(0, R_k)$ | $n \times 1$ | Modèle d'état |
| **$\epsilon_k$** | **Bruit de mesure** (imprécision capteur), $\epsilon_k \sim \mathcal{N}(0, Q_k)$ | $p \times 1$ | Modèle de mesure |
| **$R_k$** | **Covariance du bruit de processus** (**R**obot / mouvement) | $n \times n$ | Prédiction |
| **$Q_k$** | **Covariance du bruit de mesure** (**Q**apteur) | $p \times p$ | Correction |
| **$A_k$** | **KF :** matrice de transition linéaire. **EKF :** Jacobienne $\frac{\partial f}{\partial x_k}\big\|_{\hat{x}_{k\|k}}$ | $n \times n$ | Prédiction |
| **$B_k$** | **KF uniquement :** matrice de commande devant $u_k$ (absente en EKF) | $n \times r$ | KF (Prédiction) |
| **$C_k$** (ou $C_{k+1}$) | **KF :** matrice de mesure linéaire. **EKF :** Jacobienne $\frac{\partial h}{\partial x_k}\big\|_{\hat{x}_{k+1\|k}}$ | $p \times n$ | Correction |
| **$s_{k+1}$** | **Résidu de mesure** (innovation) : $z_{k+1} - h(\hat{x}_{k+1\|k})$ | $p \times 1$ | Correction |
| **$K_{k+1}$** | **Gain de Kalman** : poids optimal entre prédiction et mesure | $n \times p$ | Correction |
| **$I$** | **Matrice identité** ($1$ sur la diagonale, $0$ ailleurs) | $n \times n$ | Correction / SLAM |
| **$q_k$** | **État (pose) du robot seul** (quand on le distingue de la carte) | $N \times 1$ | EKF-SLAM |
| **$m_k$** (ou $l_x, l_y$ / $x_L, y_L$) | **Coordonnées des amers (*landmarks*)** — constantes en EKF, **dans $x_k$** en EKF-SLAM | $2M \times 1$ | EKF / EKF-SLAM |
| **$\mathcal{W}$** | **Repère inertiel** (repère fixe du monde) | — | Énoncés d'examen |

---

## 1. Problème de la localisation, État & Observateur (Questions de cours récurrentes)

### 1.1 Qu'est-ce que la localisation ? Pourquoi est-elle importante ?
*(Tombé en Juin 2024 Q1a [1 pt] et Janvier 2025 Q1a [1 pt])*

- **Définition :** La **localisation** répond à la question **« Où suis-je ? »** (*Where am I?*). Étant donnée une **carte connue** de l'environnement (la position des amers / *landmarks* est connue), le robot doit estimer sa propre position (et orientation / état) la plus probable à partir de ses commandes (odométrie, encodeurs) et de ses mesures capteurs bruitées $z$.
- **Formellement (Filtre de Bayes) :** On cherche à estimer de manière récursive la distribution de probabilité a posteriori (*belief*) de l'état sachant les données : $\text{bel}(x) = P(x \mid z)$.
- **Pourquoi est-ce fondamental en robotique ?**
  1. **Contrôle (Commande) :** De nombreux contrôleurs (ex. retour d'état, linéarisation par retour d'état / *feedback linearization*) ont besoin de connaître l'état actuel du robot pour calculer les commandes $u$ qui le stabilisent.
  2. **Planification de chemin / trajectoire :** Pour suivre un chemin planifié jusqu'à un objectif (ou replanifier autour d'obstacles), le robot doit savoir d'où il part et où il se trouve à chaque instant.
  3. **Raisonnement spatial :** Quasiment tous les algorithmes de robotique mobile reposent sur une estimation fiable de l'état du robot et de son environnement.

### 1.2 Qu'est-ce que l'état d'un robot ?
*(Tombé en Janvier 2025 Q1b [1 pt] : « Définir ce qu'est un état pour un robot, en donnant un exemple différent de celui proposé dans cet examen »)*

- **Définition exacte du cours :** L'**état** $x$ d'un système est l'**ensemble minimal de variables qui décrit le système de manière unique** (et permet, avec les entrées $u$, de prédire son évolution future).
- **Exemples prêts à ressortir à l'examen :**
  1. **Robot mobile unicycle (robot à roues en 2D) :** sa pose $x = [q_x, q_y, q_\theta]^T \in \mathbb{R}^3$ (position 2D $(q_x, q_y)$ et orientation $q_\theta$ dans un repère inertiel $\mathcal{W}$).
  2. **Bras manipulateur à $n$ articulations :** les angles (et éventuellement vitesses angulaires) de ses articulations $x = [q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n]^T$.
  3. **Voiture autonome en 1D :** position et vitesse $x = [p, v]^T$.
  4. **Fusée (exemple du cours) :** pose (position et orientation) ou température interne $T_{in}$ du moteur.

### 1.3 Qu'est-ce qu'un observateur d'état ? (L'intuition derrière Kalman)
Dans le cours (`MRN-06-Kalman.pdf`, slides 13–34), le prof introduit Kalman via l'exemple d'une **fusée** : on veut connaître la température interne $T_{in}$ du moteur, mais un capteur fondrait à l'intérieur ! On mesure donc la température externe $T_{ext}$ ($z$) et on connaît le débit de carburant ($u$).
- **Observateur d'état :** Bloc algorithmique qui reconstruit une estimation $\hat{x}$ de l'état interne réel $x$ à partir des entrées $u$, des mesures $z$ et d'un **modèle mathématique** du système.
- **Pourquoi le modèle seul ne suffit pas ?** Parce que tout modèle est imparfait et soumis à des incertitudes : en boucle ouverte, $\hat{x}$ dérive de $x$ et $\hat{z} \neq z$.
- **Idée de la boucle fermée (Luenberger) :** On mesure l'erreur de sortie $e = z - \hat{z}$ et on corrige l'état estimé avec un **gain $K$** :
  $$\dot{\hat{x}} = A\hat{x} + Bu + K(z - \hat{z}) \quad \Longrightarrow \quad \dot{e}_{obs} = (A - KC)e_{obs}$$
  Si $A - KC < 0$, l'erreur $e_{obs} = x - \hat{x}$ converge exponentiellement vers $0$.
- **Transition vers Kalman :** *Comment choisir le gain $K$ de manière **optimale** quand le système et les capteurs sont bruités ?* $\longrightarrow$ **Le Filtre de Kalman !**

---

## 2. Le Filtre de Kalman Linéaire (KF)

### 2.1 Modèle mathématique et hypothèses
Le Filtre de Kalman (KF) est un **estimateur d'état optimal et récursif (itératif)** pour les systèmes **linéaires**.

> [!CAUTION]
> **ATTENTION AUX NOTATIONS DE MARCO COGNETTI (CRUCIAL !)**
> Contrairement à certains manuels américains ou à Wikipédia, dans **TOUT** ce cours et dans **TOUS** les examens :
> - **$R_k$** = matrice de covariance du **bruit de processus** $\delta_k$ (modèle de mouvement / prédiction).
> - **$Q_k$** = matrice de covariance du **bruit de mesure** $\epsilon_k$ (capteurs / correction).
> **Moyen mnémotechnique :** **$R$** = **R**obot (mouvement / processus) ; **$Q$** = **Q**apteur (mesure). Ne les inverse jamais !

**Modèle linéaire discret :**
$$\begin{cases} x_{k+1} = A_k x_k + B_k u_k + \delta_k & \text{(modèle d'état / dynamique)} \\ z_k = C_k x_k + \epsilon_k & \text{(modèle de mesure / capteur)} \end{cases}$$

où :
- $x_k$ : état du robot à l'instant $k$.
- $u_k$ : commande / entrée appliquée à l'instant $k$.
- $z_k$ : mesure du capteur à l'instant $k$.
- $\delta_k \sim \mathcal{N}(0, R_k)$ : **bruit de processus** (dynamiques non modélisées, glissement, vent...), Gaussien de moyenne nulle et de covariance $R_k = E[\delta_k \delta_k^T]$.
- $\epsilon_k \sim \mathcal{N}(0, Q_k)$ : **bruit de mesure** (imprécision du capteur GPS, sonar...), Gaussien de moyenne nulle et de covariance $Q_k = E[\epsilon_k \epsilon_k^T]$.

**Les 3 hypothèses fondamentales du KF :**
1. Le **système est linéaire** (modèle d'état et modèle de mesure linéaires).
2. Les **bruits de processus ($\delta_k$) et de mesure ($\epsilon_k$) sont Gaussiens** de moyenne nulle (et indépendants/blancs).
3. L'**état initial** (et donc la densité de probabilité de l'état à tout instant) suit une **distribution Gaussienne**, entièrement résumée par deux grandeurs : sa moyenne $\hat{x}_k$ et sa covariance $\hat{\Sigma}_k$.

### 2.2 Les 2 grandes étapes (boucle récursive)

À chaque pas de temps $k$, le KF exécute **2 étapes** :

```
  (x̂_k, Σ̂_k) + commande u_k
        │
        ▼
  ┌───────────────────────────────────────────────────────────┐
  │ 1. ÉTAPE DE PRÉDICTION (Prediction step)                  │
  │    On fait avancer le robot avec le modèle et u_k.        │
  │    → L'incertitude Σ̂ AUGMENTE (à cause du bruit R_k).     │
  │    Sortie : (x̂_{k+1|k}, Σ̂_{k+1|k})                        │
  └───────────────────────────────────────────────────────────┘
        │
        ▼  + mesure capteur z_{k+1}
  ┌───────────────────────────────────────────────────────────┐
  │ 2. ÉTAPE DE CORRECTION / MESURE (Measurement/Update step) │
  │    On compare z_{k+1} à la mesure attendue (résidu s).    │
  │    On fusionne prédiction et mesure via le gain K_{k+1}.  │
  │    → L'incertitude Σ̂ DIMINUE (le capteur apporte info).   │
  │    Sortie : (x̂_{k+1|k+1}, Σ̂_{k+1|k+1}) = (x̂_{k+1}, Σ̂_{k+1})│
  └───────────────────────────────────────────────────────────┘
        │
        └─────────► Devient l'entrée de l'itération k+1 !
```

**Comprendre la notation $k+1 \mid k$ vs $k+1 \mid k+1$ :**
- $\hat{x}_{k+1|k}$ : estimation de l'état à l'instant $k+1$, sachant les mesures jusqu'à l'instant $k$ (**avant** la mesure $z_{k+1}$ = **a priori / prédiction**).
- $\hat{x}_{k+1|k+1}$ : estimation de l'état à l'instant $k+1$, sachant les mesures jusqu'à l'instant $k+1$ (**après** intégration de $z_{k+1}$ = **a posteriori / correction**).

### 2.3 Pseudocode commenté du KF (linéaire)

$$(\hat{x}_{k+1}, \hat{\Sigma}_{k+1}) = \text{KF}(\hat{x}_k, \hat{\Sigma}_k, u_k, z_{k+1})$$

| Étape | Ligne | Formule | Rôle en français simple |
| :--- | :---: | :--- | :--- |
| **Prédiction** | 1 | $\hat{x}_{k+1\|k} = A_k \hat{x}_{k\|k} + B_k u_k$ | Propage l'état moyen grâce au modèle linéaire et à la commande $u_k$. |
| | 2 | $\hat{\Sigma}_{k+1\|k} = A_k \hat{\Sigma}_{k\|k} A_k^T + R_k$ | Propage l'incertitude et **ajoute** le bruit de processus $R_k$ (la cloche s'aplatit). |
| **Correction** | 3 | $s_{k+1} = z_{k+1} - C_{k+1}\hat{x}_{k+1\|k}$ | **Résidu de mesure** (innovation) : écart entre ce que le capteur mesure et ce qu'on attendait. |
| | 4 | $K_{k+1} = \hat{\Sigma}_{k+1\|k} C_{k+1}^T \big(C_{k+1}\hat{\Sigma}_{k+1\|k} C_{k+1}^T + Q_{k+1}\big)^{-1}$ | **Gain de Kalman** : poids optimal accordé à la mesure par rapport à la prédiction. |
| | 5 | $\hat{x}_{k+1\|k+1} = \hat{x}_{k+1\|k} + K_{k+1} s_{k+1}$ | Corrige l'état prédit en ajoutant le résidu pondéré par $K_{k+1}$. |
| | 6 | $\hat{\Sigma}_{k+1\|k+1} = (I - K_{k+1} C_{k+1})\hat{\Sigma}_{k+1\|k}$ | Met à jour (réduit) l'incertitude après avoir reçu la mesure (la cloche se resserre). |
| **Retour** | 7-9 | $\hat{x}_{k+1} = \hat{x}_{k+1\|k+1}, \;\; \hat{\Sigma}_{k+1} = \hat{\Sigma}_{k+1\|k+1}$, RETURN | Renvoie la nouvelle moyenne et covariance pour l'itération suivante. |

**Intuition magique du Gain de Kalman $K_{k+1}$ (en 1D avec $C = 1$) :**
$$K_{k+1} = \frac{\hat{\Sigma}_{k+1|k}}{\hat{\Sigma}_{k+1|k} + Q_{k+1}}$$
- Si le capteur est **très précis** ($Q_{k+1} \to 0$) : $K_{k+1} \to 1 \implies \hat{x}_{k+1|k+1} \approx z_{k+1}$ (on fait confiance à 100% au capteur !).
- Si le capteur est **très bruité** ($Q_{k+1} \to \infty$) : $K_{k+1} \to 0 \implies \hat{x}_{k+1|k+1} \approx \hat{x}_{k+1|k}$ (on ignore le capteur et on garde la prédiction !).

---

## 3. Le Filtre de Kalman Étendu (EKF)

### 3.1 Pourquoi l'EKF ? (Systèmes non linéaires)
En robotique mobile, les systèmes ne sont presque **jamais linéaires** !
- Le mouvement d'un unicycle contient $\cos\theta$ et $\sin\theta$.
- Le mouvement d'un drone contient $\sin\theta \frac{T}{m}$ et $\cos\theta \frac{T}{m}$.
- La mesure de distance à un amer contient des carrés $(x_L - x)^2 + (y_L - y)^2$ ou une racine carrée $\sqrt{\dots}$.

On écrit donc un **modèle non linéaire** général :
$$\begin{cases} x_{k+1} = f(x_k, u_k) + \delta_k, & \delta_k \sim \mathcal{N}(0, R_k) \\ z_k = h(x_k) + \epsilon_k, & \epsilon_k \sim \mathcal{N}(0, Q_k) \end{cases}$$

**Problème :** si on fait passer une Gaussienne dans une fonction non linéaire $f$ ou $h$, le résultat n'est plus Gaussien !
**Solution de l'EKF :**
1. Pour **propager l'état moyen** et **prédire la mesure**, on utilise directement les **fonctions non linéaires** $f$ et $h$.
2. Pour **propager la covariance** et **calculer le gain de Kalman**, on **linéarise localement** $f$ et $h$ autour de l'estimation courante (développement de Taylor au 1er ordre) grâce aux **matrices Jacobiennes** :
   $$A_k = A(\hat{x}_{k|k}) = \left.\frac{\partial f(x_k, u_k)}{\partial x_k}\right|_{x_k = \hat{x}_{k|k}} \qquad \text{et} \qquad C_{k+1} = C(\hat{x}_{k+1|k}) = \left.\frac{\partial h(x_k)}{\partial x_k}\right|_{x_k = \hat{x}_{k+1|k}}$$

### 3.2 Pseudocode officiel de l'EKF (commenté ligne par ligne)

$$(\hat{x}_{k+1}, \hat{\Sigma}_{k+1}) = \text{EKF}(\hat{x}_k, \hat{\Sigma}_k, u_k, z_k)$$

| Étape | Ligne | Formule | Rôle en français simple |
| :--- | :---: | :--- | :--- |
| **Prédiction** | 1 | $\hat{x}_{k+1\|k} = f(\hat{x}_{k\|k}, u_k), \;\; \hat{x}_{k\|k} = \hat{x}_k$ | Propage l'état moyen avec la **fonction non linéaire $f$** et la commande $u_k$. |
| | 2 | $A_k = A(\hat{x}_{k\|k}) = \left.\dfrac{\partial f(x, u)}{\partial x}\right\|_{x = \hat{x}_{k\|k}}$ | **Jacobienne de $f$** : linéarise localement la dynamique autour de $\hat{x}_{k\|k}$. |
| | 3 | $\hat{\Sigma}_{k+1\|k} = A_k \hat{\Sigma}_{k\|k} A_k^T + R_k, \;\; \hat{\Sigma}_{k\|k} = \hat{\Sigma}_k$ | Propage l'incertitude via $A_k$ et **ajoute** le bruit de processus $R_k$ (la cloche s'aplatit). |
| **Correction** | 4 | $s_{k+1} = z_{k+1} - h(\hat{x}_{k+1\|k})$ | **Résidu de mesure** (innovation) : écart entre la mesure réelle $z_{k+1}$ et la mesure prédite via la **fonction non linéaire $h$**. |
| | 5 | $C_{k+1} = C(\hat{x}_{k+1\|k}) = \left.\dfrac{\partial h(x_k)}{\partial x_k}\right\|_{x_k = \hat{x}_{k+1\|k}}$ | **Jacobienne de $h$** : linéarise localement le capteur autour de l'état prédit $\hat{x}_{k+1\|k}$. |
| | 6 | $K_{k+1} = \hat{\Sigma}_{k+1\|k} C_{k+1}^T \big(C_{k+1}\hat{\Sigma}_{k+1\|k} C_{k+1}^T + Q_{k+1}\big)^{-1}$ | **Gain de Kalman** : poids optimal accordé à la mesure par rapport à la prédiction. |
| | 7 | $\hat{x}_{k+1\|k+1} = \hat{x}_{k+1\|k} + K_{k+1} s_{k+1}$ | Corrige l'état prédit en ajoutant le résidu pondéré par $K_{k+1}$. |
| | 8 | $\hat{\Sigma}_{k+1\|k+1} = (I - K_{k+1} C_{k+1})\hat{\Sigma}_{k+1\|k}$ | Met à jour (réduit) l'incertitude après avoir reçu la mesure (la cloche se resserre). |
| **Retour** | 9-11 | $\hat{x}_{k+1} = \hat{x}_{k+1\|k+1}, \;\; \hat{\Sigma}_{k+1} = \hat{\Sigma}_{k+1\|k+1}$, RETURN $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ | Renvoie la nouvelle moyenne et covariance pour l'itération suivante. |

> [!NOTE]
> **Détail à connaître sur le sujet d'examen :**
> 1. Sur le sujet imprimé (`Fig. 1(b)` / `Fig. 2`), le prof omet volontairement les lignes 2 et 5 (les définitions de $A_k$ et $C_{k+1}$) parce qu'il te demande en question d'expliquer ce que sont $A_k$ et $C_k$ !
> 2. Le sujet imprimé contient une petite coquille d'indice à la ligne 4 : il écrit $s_{k+1} = z_{k+1} - h(\hat{x}_{k|k-1})$ au lieu de $h(\hat{x}_{k+1|k})$. Ne te laisse pas perturber : conceptuellement, c'est bien la mesure prédite à partir de l'état prédit $\hat{x}_{k+1|k}$ !

### 3.3 Réponses-types aux questions théoriques qui tombent TOUS LES ANS

#### Question A : « Quelles sont les principales hypothèses de l'EKF ? » *(Janv. 2024 Q4b — 1 pt)*
1. Les **bruits de processus $\delta_k \sim \mathcal{N}(0, R_k)$ et de mesure $\epsilon_k \sim \mathcal{N}(0, Q_k)$ sont Gaussiens** de moyenne nulle (et blancs / indépendants).
2. La **distribution de probabilité de l'état** est approximée par une **Gaussienne** $\mathcal{N}(\hat{x}_k, \hat{\Sigma}_k)$.
3. Les fonctions non linéaires $f$ et $h$ sont **différentiables** et suffisamment **lisses** pour qu'une **linéarisation locale du 1er ordre** (Taylor via les Jacobiennes $A_k$ et $C_k$) soit une bonne approximation autour de l'estimation courante. *(En conséquence, contrairement au KF, l'EKF n'est plus garanti globalement optimal et peut diverger si la linéarisation est mauvaise ou l'initialisation trop loin).*
4. **Hypothèse de Markov** (implicite) : l'état $x_{k+1}$ ne dépend que de $x_k$ et $u_k$ (pas de tout le passé).

#### Question B : « Pourquoi la sortie est $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ ? Que donne chaque terme individuellement ? » *(Tombé dans 100% des annales ! 0.5–1 pt)*
- **Pourquoi deux termes en sortie ?** Parce que l'EKF suppose que la distribution de probabilité (pdf) de l'état du robot est **Gaussienne**. Or une Gaussienne multivariée est **entièrement caractérisée** par deux paramètres : sa moyenne et sa matrice de covariance. De plus, l'algorithme étant **itératif**, ces deux sorties deviennent les entrées de l'itération suivante.
- **Ce que fournit $\hat{x}_{k+1}$ (vecteur moyen) :** C'est l'**estimation la plus probable de l'état du robot** à l'instant $k+1$ (ex. sa position, vitesse et orientation estimées).
- **Ce que fournit $\hat{\Sigma}_{k+1}$ (matrice de covariance) :** Elle quantifie l'**incertitude (la confiance)** associée à cette estimation :
  - Ses **éléments diagonaux** donnent la **variance** (incertitude au carré) sur chaque variable d'état individuellement.
  - Ses **éléments hors diagonale** donnent les **corrélations (covariances)** entre les erreurs des différentes variables d'état.

#### Question C : « Quelles sont les principales différences entre le Filtre de Kalman (KF) et l'EKF ? » *(Juin 2024 Q1i & Janv. 2025 Q1h — 1 pt)*

**Version synthétique (à retenir en 3 points) :**

| | **KF (Kalman)** | **EKF (Kalman Étendu)** |
| :--- | :--- | :--- |
| **1. Type de système** | **Linéaire** uniquement ($A_k x_k + B_k u_k$ et $C_k x_k$). | **Non linéaire** ($f(x_k, u_k)$ et $h(x_k)$). |
| **2. Prédiction d'état & mesure** | Utilise les matrices linéaires $A_k, B_k, C_k$. | Utilise directement les **fonctions non linéaires $f$ et $h$** *(et $B_k$ disparaît)*. |
| **3. Matrices $A_k, C_k$ & Optimalité** | $A_k$ et $C_k$ sont données par le modèle. **Optimal exact.** | On **linéarise** $f$ et $h$ à chaque étape via les **Jacobiennes** $A_k = \frac{\partial f}{\partial x}$ et $C_{k+1} = \frac{\partial h}{\partial x}$. **Approximatif** *(peut diverger)*. |

**Version détaillée :**

| Critère | Filtre de Kalman (KF) | Filtre de Kalman Étendu (EKF) |
| :--- | :--- | :--- |
| **Type de système** | **Linéaire** uniquement : $x_{k+1} = A_k x_k + B_k u_k + \delta_k$, $z_k = C_k x_k + \epsilon_k$. | **Non linéaire** : $x_{k+1} = f(x_k, u_k) + \delta_k$, $z_k = h(x_k) + \epsilon_k$. |
| **Prédiction de l'état et de la mesure** | Utilise les matrices linéaires $A_k \hat{x}_k + B_k u_k$ et $C_{k+1}\hat{x}_{k+1\|k}$. | Utilise directement les **fonctions non linéaires** $f(\hat{x}_{k\|k}, u_k)$ et $h(\hat{x}_{k+1\|k})$. |
| **Matrices $A_k$ et $C_{k+1}$** | Données directement par le modèle linéaire (constantes ou indépendantes de $\hat{x}$). | **Recalculées à chaque itération par linéarisation** (Jacobiennes $A_k = \frac{\partial f}{\partial x}\big\|_{\hat{x}_{k\|k}}$ et $C_{k+1} = \frac{\partial h}{\partial x}\big\|_{\hat{x}_{k+1\|k}}$). |
| **Optimalité / Convergence** | **Estimateur optimal exact** (la Gaussienne reste exactement Gaussienne). | **Sous-optimal / approximatif** (la linéarisation introduit une approximation ; peut diverger si forte non-linéarité ou mauvaise initialisation). |

---

## 4. Les 2 Exemples d'Annales Corrigés de A à Z

> [!TIP]
> **Distance euclidienne $\sqrt{\cdot}$ vs Distance au carré $d^2$ — Quelle formule écrire à l'examen ?**
> - Dans les slides du cours (`MRN-06-Kalman.pdf` slide 75 et `MRN-07-SLAM_new.pdf` slide 12–14), le prof écrit explicitement : *« For simplicity, we will consider the distance squared $d^2 = (x_L - q_x)^2 + (y_L - q_y)^2$ »*.
> - À l'examen, si l'énoncé dit *« mesure la distance par rapport à un repère $(x_L, y_L)$ »*, **les deux choix sont acceptés** à condition d'être cohérent entre ton $h(x_k)$ et ta Jacobienne $C_k$ !
>   - **Option 1 (exacte, zéro ambiguïté) :** distance euclidienne $h(x_k) = \sqrt{(x_L - x)^2 + (y_L - y)^2}$.
>   - **Option 2 (celle des slides, calcul plus simple) :** préciser en une phrase *« Pour simplifier les calculs comme en cours, on considère la distance au carré $h(x_k) = (x_L - x)^2 + (y_L - y)^2$ »*.
> Ci-dessous, on te montre **les deux versions** pour que tu sois 100% à l'aise !

### Exemple 1 — L'Unicycle (Annale Janvier 2024, Question 4c)

**Énoncé :**
- État : $x_k = \begin{bmatrix} q_{x,k} \\ q_{y,k} \\ q_{\theta,k} \end{bmatrix} \in \mathbb{R}^3$, commandes : $u_k = \begin{bmatrix} v_k \\ \omega_k \end{bmatrix} \in \mathbb{R}^2$, pas de temps $\Delta t$.
- Équations discrètes :
  $$q_{x,k+1} = q_{x,k} + v_k \cos(q_{\theta,k})\Delta t, \qquad q_{y,k+1} = q_{y,k} + v_k \sin(q_{\theta,k})\Delta t, \qquad q_{\theta,k+1} = q_{\theta,k} + \omega_k \Delta t$$
- Mesure : distance à un amer fixe $(l_x, l_y)$ connu dans $\mathcal{W}$. Bruits $\delta_k \sim \mathcal{N}(0, R_k)$ et $\epsilon_k \sim \mathcal{N}(0, Q_k)$.

**1. Modèle d'état $x_{k+1} = f(x_k, u_k) + \delta_k$ :**
$$f(x_k, u_k) = \begin{bmatrix} f_1(x_k, u_k) \\ f_2(x_k, u_k) \\ f_3(x_k, u_k) \end{bmatrix} = \begin{bmatrix} q_{x,k} + v_k \cos(q_{\theta,k})\Delta t \\ q_{y,k} + v_k \sin(q_{\theta,k})\Delta t \\ q_{\theta,k} + \omega_k \Delta t \end{bmatrix}$$

**2. Calcul de la Jacobienne $A_k = \left.\frac{\partial f(x_k, u_k)}{\partial x_k}\right|_{x_k = \hat{x}_{k|k}}$ (taille $3 \times 3$) :**
On dérive chaque ligne $f_1, f_2, f_3$ par rapport aux 3 colonnes $(q_{x,k}, \; q_{y,k}, \; q_{\theta,k})$ :
- **Ligne 1 ($f_1 = q_{x,k} + v_k\Delta t\cos q_{\theta,k}$)** :
  - $\frac{\partial f_1}{\partial q_{x,k}} = 1$, $\quad \frac{\partial f_1}{\partial q_{y,k}} = 0$, $\quad \frac{\partial f_1}{\partial q_{\theta,k}} = -v_k \Delta t \sin(q_{\theta,k})$
- **Ligne 2 ($f_2 = q_{y,k} + v_k\Delta t\sin q_{\theta,k}$)** :
  - $\frac{\partial f_2}{\partial q_{x,k}} = 0$, $\quad \frac{\partial f_2}{\partial q_{y,k}} = 1$, $\quad \frac{\partial f_2}{\partial q_{\theta,k}} = +v_k \Delta t \cos(q_{\theta,k})$
- **Ligne 3 ($f_3 = q_{\theta,k} + \omega_k \Delta t$)** :
  - $\frac{\partial f_3}{\partial q_{x,k}} = 0$, $\quad \frac{\partial f_3}{\partial q_{y,k}} = 0$, $\quad \frac{\partial f_3}{\partial q_{\theta,k}} = 1$ (car $\omega_k$ est une entrée, pas une variable d'état !)

$$A_k = \begin{bmatrix} 1 & 0 & -v_k \Delta t \sin(\hat{q}_{\theta,k|k}) \\ 0 & 1 & v_k \Delta t \cos(\hat{q}_{\theta,k|k}) \\ 0 & 0 & 1 \end{bmatrix}$$

**3. Modèle de mesure $z_k = h(x_k) + \epsilon_k$ et Jacobienne $C_k = \left.\frac{\partial h(x_k)}{\partial x_k}\right|_{\hat{x}_{k|k-1}}$ (taille $1 \times 3$) :**

- **Version 1 — Distance euclidienne exacte :**
  $$h(x_k) = \sqrt{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2}$$
  En posant $d = \sqrt{(l_x - q_{x,k})^2 + (l_y - q_{y,k})^2}$ :
  $$C_k = \begin{bmatrix} \dfrac{-(l_x - q_{x,k})}{d} & \dfrac{-(l_y - q_{y,k})}{d} & 0 \end{bmatrix}_{x_k = \hat{x}_{k|k-1}}$$
  *(Note : la 3e colonne vaut $0$ car $q_{\theta,k}$ n'apparaît pas dans la formule de distance !)*

- **Version 2 — Distance au carré (comme dans les slides du prof) :**
  $$h(x_k) = (l_x - q_{x,k})^2 + (l_y - q_{y,k})^2$$
  $$C_k = \begin{bmatrix} -2(l_x - q_{x,k}) & -2(l_y - q_{y,k}) & 0 \end{bmatrix}_{x_k = \hat{x}_{k|k-1}}$$

---

### Exemple 2 — Le Quadrirotor / Drone Planaire (Annales Juin 2024 Q1 & Janvier 2025 Q1)

**Énoncé :** Un drone évolue dans le plan $X$-$Z$ :
- État : $x_k = \begin{bmatrix} p_{x,k} & p_{z,k} & v_{x,k} & v_{z,k} & \theta_k & \omega_k \end{bmatrix}^T \in \mathbb{R}^6$
- Entrées (commandes) : $u_k = \begin{bmatrix} T_k \\ \tau_k \end{bmatrix} \in \mathbb{R}^2$ (poussée et couple)
- Constantes physiques : masse $m$, inertie $I$, gravité $g$, pas de temps $\Delta t$.

> [!WARNING]
> **Deux petites coquilles récurrentes dans les sujets 2024/2025 (à connaître pour ne pas paniquer !) :**
> 1. L'énoncé écrit $p_{x,k+1} = p_{x,k} + v_k \Delta t$ et $p_{z,k+1} = p_{z,k} + v_k \Delta t$, alors que juste en dessous il définit $v_k = (v_{x,k}, v_{z,k})^T$. Il faut bien sûr lire **$v_{x,k}\Delta t$** pour $p_x$ et **$v_{z,k}\Delta t$** pour $p_z$ !
> 2. L'énoncé place le drone dans le plan **$X$-$Z$** mais appelle les coordonnées du repère $(x_L, y_L)$. Précise simplement sur ta copie : *« le drone évoluant dans le plan $X$-$Z$, la deuxième coordonnée $y_L$ du repère correspond à son altitude $z_L$ »* (et utilise $y_L$ ou $z_L$ de manière cohérente).

**1. Fonction d'état $f(x_k, u_k)$ :**
Elle représente la **dynamique discrète (non linéaire) du drone**, qui permet de prédire l'état à l'instant $k+1$ à partir de l'état $x_k$ et de la commande $u_k$ (sans bruit) :
$$x_{k+1} = f(x_k, u_k) + \delta_k, \qquad f(x_k, u_k) = \begin{bmatrix} p_{x,k} + v_{x,k}\Delta t \\ p_{z,k} + v_{z,k}\Delta t \\ v_{x,k} - \sin(\theta_k)\dfrac{T_k}{m}\Delta t \\ v_{z,k} - g\Delta t + \dfrac{T_k}{m}\cos(\theta_k)\Delta t \\ \theta_k + \omega_k\Delta t \\ \omega_k + \dfrac{\tau_k}{I}\Delta t \end{bmatrix}$$

**2. Calcul détaillé de la Jacobienne $A_k = \left.\frac{\partial f(x_k, u_k)}{\partial x_k}\right|_{x_k = \hat{x}_{k|k}}$ (taille $6 \times 6$) :**
Les 6 colonnes sont dans l'ordre exact de $x_k$ : $(p_{x,k},\; p_{z,k},\; v_{x,k},\; v_{z,k},\; \theta_k,\; \omega_k)$.
- **Ligne 1** ($p_{x,k} + v_{x,k}\Delta t$) : dérive en $1$ selon $p_{x,k}$, en $\Delta t$ selon $v_{x,k}$, et $0$ ailleurs.
- **Ligne 2** ($p_{z,k} + v_{z,k}\Delta t$) : dérive en $1$ selon $p_{z,k}$, en $\Delta t$ selon $v_{z,k}$, et $0$ ailleurs.
- **Ligne 3** ($v_{x,k} - \frac{T_k}{m}\Delta t \sin\theta_k$) : dérive en $1$ selon $v_{x,k}$, et en **$-\frac{T_k}{m}\Delta t \cos\theta_k$** selon $\theta_k$ (rappel : $(\sin\theta)' = +\cos\theta$, donc avec le « $-$ » devant, on garde « $-$ » !).
- **Ligne 4** ($v_{z,k} - g\Delta t + \frac{T_k}{m}\Delta t \cos\theta_k$) : dérive en $1$ selon $v_{z,k}$, $-g\Delta t$ est constant (dérivée $= 0$), et selon $\theta_k$ on obtient **$-\frac{T_k}{m}\Delta t \sin\theta_k$** (rappel : $(\cos\theta)' = -\sin\theta$ !).
- **Ligne 5** ($\theta_k + \omega_k\Delta t$) : dérive en $1$ selon $\theta_k$, en $\Delta t$ selon $\omega_k$, et $0$ ailleurs.
- **Ligne 6** ($\omega_k + \frac{\tau_k}{I}\Delta t$) : dérive en $1$ selon $\omega_k$, et $0$ partout ailleurs (car $\tau_k$ est une commande, pas dans $x_k$ !).

$$A_k = \begin{bmatrix}
1 & 0 & \Delta t & 0 & 0 & 0 \\
0 & 1 & 0 & \Delta t & 0 & 0 \\
0 & 0 & 1 & 0 & -\dfrac{T_k}{m}\Delta t \cos(\hat{\theta}_{k|k}) & 0 \\
0 & 0 & 0 & 1 & -\dfrac{T_k}{m}\Delta t \sin(\hat{\theta}_{k|k}) & 0 \\
0 & 0 & 0 & 0 & 1 & \Delta t \\
0 & 0 & 0 & 0 & 0 & 1
\end{bmatrix}$$

> **Vérification rapide (réflexe Jour J) :**
> - La diagonale principale est toute égale à **$1$** (car chaque équation est de la forme $x_{i,k+1} = x_{i,k} + \dots$).
> - Il y a un signe **moins** sur les DEUX termes en $\theta_k$ (lignes 3 et 4) !
> - Aucune entrée $T_k$ ou $\tau_k$ n'a été dérivée.

**3. Modèle de mesure $h(x_k)$ et Jacobienne $C_k = \left.\frac{\partial h(x_k)}{\partial x_k}\right|_{\hat{x}_{k|k-1}}$ (taille $1 \times 6$) :**
*(On note $(x_L, z_L)$ les coordonnées du repère dans le plan $X$-$Z$, avec $z_L = y_L$ dans la notation de l'énoncé.)*

- **Version 1 — Distance euclidienne :**
  $$h(x_k) = \sqrt{(x_L - p_{x,k})^2 + (z_L - p_{z,k})^2} \quad (= d)$$
  $$C_k = \begin{bmatrix} \dfrac{-(x_L - p_{x,k})}{d} & \dfrac{-(z_L - p_{z,k})}{d} & 0 & 0 & 0 & 0 \end{bmatrix}_{x_k = \hat{x}_{k|k-1}}$$

- **Version 2 — Distance au carré (comme en cours) :**
  $$h(x_k) = (x_L - p_{x,k})^2 + (z_L - p_{z,k})^2$$
  $$C_k = \begin{bmatrix} -2(x_L - p_{x,k}) & -2(z_L - p_{z,k}) & 0 & 0 & 0 & 0 \end{bmatrix}_{x_k = \hat{x}_{k|k-1}}$$

*(Les 4 dernières colonnes correspondant à $v_x, v_z, \theta, \omega$ valent toutes $0$, car la distance au repère ne dépend que de la position $(p_x, p_z)$ du drone !)*

---

## 5. Passer de l'EKF à l'EKF-SLAM (Question garantie à 1 pt chaque année !)

### 5.1 Différence entre EKF (Localisation) et EKF-SLAM
- **SLAM** = **Simultaneous Localization And Mapping** (Localisation et Cartographie Simultanées).
- **EKF (Localisation pure) :** la carte (les positions des amers $m$) est **CONNUE** à l'avance ; on estime **uniquement** l'état du robot $q_k$.
- **EKF-SLAM :** la carte est **INCONNUE** ; le robot doit **simultanément** estimer sa propre pose $q_k$ **et** la position des amers $m_1, \dots, m_M$ qu'il observe dans l'environnement.

### 5.2 Comment transformer un EKF en EKF-SLAM ? (La recette en 4 points)

**1. Augmenter le vecteur d'état $x_k$ :**
On empile l'état du robot $q_k \in \mathbb{R}^N$ et les coordonnées de tous les $M$ amers $m_k \in \mathbb{R}^{2M}$ (en 2D) dans un **unique vecteur d'état augmenté** :
$$x_k = \begin{bmatrix} q_k \\ m_k \end{bmatrix} \in \mathbb{R}^{N + 2M}, \qquad \text{avec } m_k = \begin{bmatrix} m_{1,x} \\ m_{1,y} \\ \vdots \\ m_{M,x} \\ m_{M,y} \end{bmatrix}$$
*(La matrice de covariance $\hat{\Sigma}_k$ passe donc de taille $N \times N$ à taille **$(N + 2M) \times (N + 2M)$**, contenant en plus les corrélations entre le robot et les amers !)*

**2. Modifier le modèle d'état $f(x_k, u_k)$ :**
Les amers sont **statiques** (ils ne bougent pas dans l'environnement) : leur dynamique est nulle, donc **$m_{k+1} = m_k$** !
$$x_{k+1} = f(x_k, u_k) = \begin{bmatrix} f_r(q_k, u_k) \\ m_k \end{bmatrix}$$

**3. Nouvelle Jacobienne d'état $A_k$ (structure par blocs ultra-facile !) :**
$$A_k = \left.\frac{\partial f(x_k, u_k)}{\partial x_k}\right|_{\hat{x}_{k|k}} = \begin{bmatrix} \left.\dfrac{\partial f_r(q_k, u_k)}{\partial q_k}\right| & 0_{N \times 2M} \\[10pt] 0_{2M \times N} & I_{2M} \end{bmatrix}$$
- En haut à gauche : l'ancienne Jacobienne du robot $A_{r,k}$ (taille $N \times N$).
- En bas à droite : la **matrice identité** $I_{2M}$ (car $\frac{\partial m_k}{\partial m_k} = I_{2M}$).
- Les deux autres blocs sont **nuls** (le robot n'influence pas la position physique des amers, et les amers ne font pas bouger le robot).

**4. Modèle de mesure $h(x_k)$ et nouvelle Jacobienne $C_k$ :**
- **Est-ce que la formule de $h(x_k)$ change ?**
  - L'**expression mathématique** reste la même (ex. distance entre le robot et l'amer : $(m_{1,x} - q_{x,k})^2 + (m_{1,y} - q_{y,k})^2$), **MAIS** les coordonnées $(m_{1,x}, m_{1,y})$ ne sont plus des **constantes connues** : ce sont désormais des **variables de l'état $x_k$** !
  - Conséquence directe : dans la Jacobienne $C_k = \frac{\partial h}{\partial x_k}$ (maintenant de taille $M \times (N + 2M)$), les colonnes correspondant aux amers **ne sont plus ignorées** — elles ont désormais des dérivées partielles **non nulles** !
- **Et le pseudocode EKF ?** Il reste **STRICTEMENT IDENTIQUE** ! On applique exactement le même algorithme EKF au nouvel état augmenté $x_k$.

### 5.3 Exemple complet du cours : Unicycle EKF-SLAM avec 2 amers (`MRN-07-SLAM_new.pdf`, slides 8–14)

- **État augmenté ($N = 3$, $M = 2 \implies 3 + 4 = 7$ variables) :**
  $$x_k = \begin{bmatrix} q_{k,x} & q_{k,y} & q_{k,\theta} & m_{1,x} & m_{1,y} & m_{2,x} & m_{2,y} \end{bmatrix}^T \in \mathbb{R}^7$$
- **Modèle d'état $f(x_k, u_k)$ et Jacobienne $A_k$ ($7 \times 7$) :**
  $$f(x_k, u_k) = \begin{bmatrix} q_{k,x} + \Delta t v_k \cos q_{k,\theta} \\ q_{k,y} + \Delta t v_k \sin q_{k,\theta} \\ q_{k,\theta} + \Delta t \omega_k \\ m_{1,x} \\ m_{1,y} \\ m_{2,x} \\ m_{2,y} \end{bmatrix}, \qquad A_k = \begin{bmatrix} 1 & 0 & -\Delta t v_k \sin q_{k,\theta} & 0 & 0 & 0 & 0 \\ 0 & 1 & \Delta t v_k \cos q_{k,\theta} & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 \end{bmatrix}$$
- **Modèle de mesure (distance au carré vers les 2 amers) :**
  $$h(x_k) = \begin{bmatrix} h_1(x_k) \\ h_2(x_k) \end{bmatrix} = \begin{bmatrix} (m_{1,x} - q_{k,x})^2 + (m_{1,y} - q_{k,y})^2 \\ (m_{2,x} - q_{k,x})^2 + (m_{2,y} - q_{k,y})^2 \end{bmatrix}$$
- **Jacobienne de mesure $C_k$ ($2 \times 7$) :**
  $$C_k = \begin{bmatrix} -2(m_{1,x} - q_{k,x}) & -2(m_{1,y} - q_{k,y}) & 0 & +2(m_{1,x} - q_{k,x}) & +2(m_{1,y} - q_{k,y}) & 0 & 0 \\ -2(m_{2,x} - q_{k,x}) & -2(m_{2,y} - q_{k,y}) & 0 & 0 & 0 & +2(m_{2,x} - q_{k,x}) & +2(m_{2,y} - q_{k,y}) \end{bmatrix}$$
  *(Remarque : dans la slide 14 du prof, il y a une petite faute de frappe dans la case (1,5) qui dit $m_{1,x}-q_{k,x}$ au lieu de $m_{1,y}-q_{k,y}$ ; la formule ci-dessus est bien la formule mathématique corrigée !)*

### 5.4 Les 3 types de capteurs classiques mentionnés dans le cours (`MRN-07-SLAM_new.pdf`, slide 12)
1. **Distance (*Range*, ex. Sonar) :** $d = \sqrt{(m_x - q_x)^2 + (m_y - q_y)^2}$ (ou $d^2$ pour simplifier).
2. **Angle relatif (*Bearing*, ex. Caméra) :** $\alpha = \operatorname{atan2}(m_y - q_y,\; m_x - q_x)$ (ou $\operatorname{atan2}(\dots) - q_\theta$ dans le repère du robot).
3. **Position relative (ex. Laser / Lidar) :** soit le couple $(\alpha, d)^T$, soit directement les coordonnées relatives $\begin{bmatrix} m_x - q_x \\ m_y - q_y \end{bmatrix}$.

---

## 6. Mémo Express « Le Jour J »

- **Notations Cognetti :** $R_k$ = covariance du bruit de **processus** ($\delta_k$), $Q_k$ = covariance du bruit de **mesure** ($\epsilon_k$).
- **2 étapes du KF / EKF :** **Prédiction** (utilise $f$ et $u_k$, l'incertitude $\hat{\Sigma}$ **augmente** via $+ R_k$) puis **Correction / Mesure** (utilise $h$ et $z_{k+1}$, le gain $K_{k+1}$ pondère prédiction vs mesure, l'incertitude $\hat{\Sigma}$ **diminue**).
- **Sortie $(\hat{x}_{k+1}, \hat{\Sigma}_{k+1})$ :** l'état est approximé par une Gaussienne $\implies$ $\hat{x}_{k+1}$ = **moyenne** (meilleure estimation de l'état), $\hat{\Sigma}_{k+1}$ = **matrice de covariance** (incertitude / confiance sur chaque variable + corrélations).
- **KF vs EKF :** KF = systèmes linéaires (optimal exact). EKF = systèmes non linéaires $\implies$ utilise $f$ et $h$ directement pour l'état/résidu, et **linéarise** via les Jacobiennes $A_k = \frac{\partial f}{\partial x}\big\|_{\hat{x}_{k|k}}$ et $C_{k+1} = \frac{\partial h}{\partial x}\big\|_{\hat{x}_{k+1|k}}$ pour propager les covariances.
- **Dériver $A_k$ et $C_k$ sans faute :**
  - Taille de $A_k$ = $n \times n$ ; taille de $C_k$ = $p \times n$ ($n$ = dim. état, $p$ = nb de mesures).
  - Lignes = équations ; Colonnes = variables de $x_k$ dans l'ordre exact.
  - On ne dérive **JAMAIS** par rapport aux commandes $u_k$ ni aux constantes ($g, m, I, \Delta t$).
- **Passer à EKF-SLAM :**
  1. Augmenter $x_k = [q_k^T, m_k^T]^T$ avec les coordonnées inconnues des amers.
  2. Dynamique des amers nulle : $m_{k+1} = m_k \implies A_k = \operatorname{diag}(A_{r,k}, I_{2M})$.
  3. Dans $h(x_k)$, les coordonnées des amers deviennent des variables d'état $\implies$ nouvelles colonnes non nulles dans $C_k$ (avec le signe opposé à celles de $q_x, q_y$ !).
  4. Le pseudocode EKF reste identique !
