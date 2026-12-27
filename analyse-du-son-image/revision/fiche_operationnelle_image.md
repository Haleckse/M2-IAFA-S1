# Fiche Opérationnelle — Analyse des Images (M2 IAFA / KINX9AC1)

> **Objectif de cette fiche :** regrouper **toutes les méthodes, formules et phrases-types** de la partie Image (M1 + M2, cours de D. Kouamé) pour réussir facilement l’examen avec ta **feuille A4 recto-verso manuscrite autorisée**.

---

## 0. La carte mentale globale

Une image numérique $f(x, y)$ est une **grille 2D de pixels** (valeurs de gris de `0` = noir à `255` = blanc).
Pour la modifier ou la réparer, il y a **3 grands mondes** :

1. **Domaine spatial (directement sur les pixels)** *(M1 + début M2)* : histogramme, convolution, filtres moyenneurs, médian, contours (Sobel, Laplacien).
2. **Domaine fréquentiel (Transformée de Fourier 2D)** *(Cœur M2)* : on trie les **basses fréquences** (zones lisses / couleurs de fond, au centre) et les **hautes fréquences** (contours / détails / bruit, vers les bords).
   - **Magie de Fourier :** une **convolution** dans l’espace ($h * f$) devient une simple **multiplication** en fréquence ($H \cdot F$) !
3. **Domaine multi-échelle (Ondelettes 2D)** *(Fin M2)* : on découpe l’image en 1 miniature floue (`LL`) + 3 cartes de détails (`HL, LH, HH`), puis on **seuille** les petits coefficients (le bruit).

> **Différence Rehaussement vs Restauration (question de cours classique) :**
> - **Rehaussement :** **subjectif** (rendre l’image plus lisible ou plus jolie à l’œil, ex. contraste, contours).
> - **Restauration :** **objectif** (à partir d’un modèle mathématique de dégradation connu $g = h * f + n$, résoudre un **problème inverse** pour retrouver l’image originale $f$).

---

## 1. MÉTHODE 1 — Déconvolution : Inverse, Pseudo-inverse, Wiener (🔥 Priorité 1 — Annale 2023 !)

### Modèle de dégradation linéaire + bruit

$$
g(x,y) = h(x,y) * f(x,y) + n(x,y) \quad \Longleftrightarrow \quad G(u,v) = H(u,v)\,F(u,v) + N(u,v)
$$

- $f$ ($F$) : image originale cachée — $h$ ($H$) : fonction de flou / dégradation — $n$ ($N$) : bruit — $g$ ($G$) : image dégradée observée.
- On applique un filtre de restauration $H_{\text{rest}}$ : $\hat{F}(u,v) = H_{\text{rest}}(u,v)\cdot G(u,v)$.

### Les 3 filtres à reconnaître à l’œil + leurs formules exactes (cours D. Kouamé)

| Filtre | À quoi ressemble l’image ? | Expression du filtre $H_{\text{rest}}(u,v)$ | Pourquoi ce résultat ? |
| :--- | :--- | :--- | :--- |
| **Filtre inverse** | **Catastrophe !** Bouillie grise / bruit explosé, image illisible. | $H_{\text{inv}}(u,v) = \dfrac{1}{H(u,v)}$<br>*(soit $\hat{F} = \dfrac{G}{H} = F + \dfrac{N}{H}$)* | **Problème inverse mal posé :** quand $H(u,v) \approx 0$ (hautes fréquences), le terme $\dfrac{N(u,v)}{H(u,v)}$ **amplifie le bruit à l’infini** ! |
| **Filtre pseudo-inverse** *(ou inverse limité aux BF)* | **Nettement mieux :** on reconnaît bien la scène, mais il reste du **flou** ou des **artefacts/grain**. | $H_{\text{pinv}}(u,v) = \dfrac{1}{H(u,v)}$ si $\lvert H(u,v)\rvert \ge T$<br>$H_{\text{pinv}}(u,v) = 1$ *(ou $0$)* sinon<br>*(cours : $\hat{F} = \frac{G}{H}$ si $\lvert H\rvert \ge T$, sinon $G$)* | Le **seuil $T$** empêche de diviser par les zéros de $H$, ce qui stoppe l’explosion du bruit (ou on coupe hors d’un rayon BF). Mais le compromis reste brutal. |
| **Filtre de Wiener** | **La plus propre et la plus nette !** Détails précis et peu de bruit. | $H_W(u,v) = \dfrac{1}{H(u,v)}\cdot\dfrac{\lvert H(u,v)\rvert^2}{\lvert H(u,v)\rvert^2 + K}$<br>$= \dfrac{H^*(u,v)}{\lvert H(u,v)\rvert^2 + K}$ | Minimise l’erreur quadratique moyenne en prenant en compte le niveau de bruit via **$K$** : **meilleur compromis netteté / débruitage**. |

### Les 2 questions en or sur le paramètre $K$ de Wiener (Annale Q2 & Q3)

1. **Cas limites de $K$ (rédaction prête à recopier) :**

- **Si $K = 0$ (absence de bruit) :**

$$
H_W(u,v) = \frac{1}{H(u,v)}\,\frac{\lvert H(u,v)\rvert^2}{\lvert H(u,v)\rvert^2 + 0} = \frac{1}{H(u,v)}
$$

On retombe sur le **filtre inverse** (problème mal posé : en présence du moindre bruit réel, le bruit explose là où $H(u,v) \approx 0$).

- **Si $K = \infty$ (bruit infini / très fort) :**

$$
H_W(u,v) = \lim_{K\to\infty} \frac{H^*(u,v)}{\lvert H(u,v)\rvert^2 + K} = 0 \implies \hat{F}(u,v) = 0
$$

Le filtre annule tout : on obtient une **image entièrement noire (nulle)** (on supprime le bruit mais aussi tout le signal utile).

2. **Comment choisir $K$ en pratique ? (en 2 lignes prêtes à recopier) :**

> *« Théoriquement $K = S_\eta(u,v)/S_f(u,v)$ (rapport des densités spectrales de puissance du bruit et du signal, soit l’inverse du RSB). Comme ces spectres sont inconnus en pratique, on choisit $K$ comme une **constante positive réglée empiriquement** (par essais successifs ou en estimant la variance du bruit sur une zone homogène de l’image) afin d’obtenir le meilleur compromis entre **réduction du bruit** et **netteté des détails**. »*

---

## 2. MÉTHODE 2 — Reconnaître un bruit et choisir le BON filtre (🔥 Priorité 1)

Modèle bruit seul : $g(x,y) = f(x,y) + n(x,y)$. Qualité mesurée par le **RSB** (Rapport Signal à Bruit) : $\text{RSB} = P_s / P_b$.

### Tableau décisionnel « Tel bruit → Tel filtre »

| Type de bruit | À quoi il ressemble (image & histogramme) | Meilleur filtre à choisir | Formule / Règle clé |
| :--- | :--- | :--- | :--- |
| **Gaussien** *(ou uniforme)* | Grain fin gris partout ; histogramme en « cloches » autour des niveaux de gris. | **Moyenneur géométrique** (mieux que l’arithmétique car floute moins) ou **Filtre adaptatif** | **Arithmétique :** $\dfrac{1}{mn}\sum g(s,t)$<br>**Géométrique :** $\left(\prod g(s,t)\right)^{\frac{1}{mn}}$<br>**Adaptatif :** $\hat{f} = g - \dfrac{\sigma_n^2}{\sigma_L^2}(g - m_L)$ |
| **Poivre et Sel** *(impulsionnel)* | Points **tout noirs** (poivre = `0`) et/ou **tout blancs** (sel = `255`) éparpillés ; 2 pics isolés sur l’histogramme. | **Filtre MÉDIAN** *(roi si poivre ET sel !)*<br>Ou **Contraharmonique** *(si un seul type)* | **Médian :** trier les $mn$ pixels du voisinage et prendre la valeur du milieu (les extrêmes `0` et `255` sont rejetés aux bouts !).<br>**Contraharmonique (ordre $R$) :** $\dfrac{\sum g^{R+1}}{\sum g^R}$<br>• **$R > 0$** enlève le **POIVRE** (noir)<br>• **$R < 0$** enlève le **SEL** (blanc)<br>• **PIÈGE :** inverser le signe de $R$ **détruit** l’image ! Ne traite pas poivre + sel à la fois.<br>• Cas particuliers : $R=0 \to$ arithmétique ; $R=-1 \to$ harmonique (sel/gaussien, **jamais** poivre !). |
| **Périodique** *(rayures / grille)* | Motifs répétitifs (lignes, trame) sur l’image ; **points blancs symétriques** dans le spectre de Fourier ! | **Filtre réjecteur de bande** (dans le domaine de Fourier !) | Met à `0` un anneau (ou des encoches) autour de la fréquence $D_0$ de largeur $W$ :<br>• **Idéal :** `0` si $D_0 - \frac{W}{2} \le D \le D_0 + \frac{W}{2}$, sinon `1`.<br>• **Gaussien :** $H = 1 - \exp\!\left(-\frac{1}{2}\left[\frac{D^2 - D_0^2}{D\cdot W}\right]^2\right)$.<br>*(Passe-bande : $H_{pb} = 1 - H_{rb}$.)* |
| **Rayleigh / Gamma (Speckle)** | Bruit multiplicatif typique de l’**imagerie médicale ultrasonore** (échographie). | **Ondelette (seuillage doux)** ou filtrage adaptatif / Wiener | Estimation par connaissance a priori du capteur. |

> **Comprendre le filtre adaptatif $\hat{f} = g - \dfrac{\sigma_n^2}{\sigma_L^2}(g - m_L)$ (en 2 lignes) :**
> - **Zone plate** (que du bruit : $\sigma_L^2 \approx \sigma_n^2$) $\implies \frac{\sigma_n^2}{\sigma_L^2} \approx 1 \implies \hat{f} \approx m_L$ (il **lisse** en prenant la moyenne locale !).
> - **Zone de contour** (forte variation : $\sigma_L^2 \gg \sigma_n^2$) $\implies \frac{\sigma_n^2}{\sigma_L^2} \approx 0 \implies \hat{f} \approx g$ (il **ne touche pas** au contour, zéro flou !).

---

## 3. MÉTHODE 3 — Fourier 2D & Filtrage Fréquentiel (🔥 Priorité 1)

### Les 4 idées clés de Fourier 2D
1. **Spectre complexe :** $F(u,v) = \lvert F(u,v)\rvert\,e^{j\phi(u,v)}$.
   - **Module $\lvert F(u,v)\rvert$** : quantité d’énergie / contraste à chaque fréquence.
   - **Phase $\phi(u,v)$** : **porte la structure / les formes / la position des contours !** *(Si on mélange le module de l’image A et la phase de l’image B, on reconnaît l’image B !)*
2. **Centrage (`fftshift`) :** on place la fréquence nulle $F(0,0)$ (= luminosité moyenne) au **centre** $(M/2, N/2)$ (ou prétraitement par $(-1)^{x+y}$).
   - **Centre = basses fréquences** (zones uniformes, grosses formes).
   - **Bords = hautes fréquences** (contours nets, détails fins, bruit).
3. **Orientation :** une ligne **verticale** dans l’image donne une raie **horizontale** dans le spectre (rotation à **90°** !).
4. **Pipeline de filtrage fréquentiel :** $I \xrightarrow{\text{Prétrait.}} \text{TF} \xrightarrow{\times H(u,v)} \text{TF}^{-1} \xrightarrow{\text{Re}} I_f$.

### Les 3 familles de filtres

Distance au centre : $D(u,v) = \sqrt{(u - M/2)^2 + (v - N/2)^2}$, et $D_0$ = fréquence de coupure.

| Type | Passe-Bas $H_{lp}(u,v)$ *(floute / lisse / débruite)* | Passe-Haut $H_{hp}(u,v) = 1 - H_{lp}(u,v)$ *(contours / détails)* | Propriété visuelle clé |
| :--- | :---: | :---: | :--- |
| **Idéal** | $1$ si $D \le D_0$<br>$0$ si $D > D_0$ | $0$ si $D \le D_0$<br>$1$ si $D > D_0$ | Coupure brutale $\implies$ **artefacts d’ondulations / anneaux** (*ringing* / phénomène de Gibbs, car $\text{TF}^{-1}$ d’une porte = sinus cardinal). |
| **Butterworth** *(ordre $n$)* | $\dfrac{1}{1 + \left[D(u,v) / D_0\right]^{2n}}$ | $\dfrac{1}{1 + \left[D_0 / D(u,v)\right]^{2n}}$ | **Compromis réglable :** $n$ petit $\to$ doux (pas d’anneaux) ; $n$ grand $\to$ proche de l’idéal (anneaux apparaissent). |
| **Gaussien** | $e^{-D^2(u,v) / (2 D_0^2)}$ | $1 - e^{-D^2(u,v) / (2 D_0^2)}$ | **Zéro anneau !** ($\text{TF}^{-1}$ d’une gaussienne = une gaussienne). |

- **Effet de $D_0$ :** plus $D_0$ est **petit** en passe-bas, plus l’image est **floue** (on coupe plus de fréquences).
- **Laplacien fréquentiel :** $H(u,v) = -\left[(u - M/2)^2 + (v - N/2)^2\right]$ (met en valeur les contours).
- **Rehaussement fréquentiel (Unsharp masking) :** $H_R(u,v) = a + b\,H_{hp}(u,v)$ (typiquement $0{,}25 \le a \le 0{,}5$ et $1{,}5 \le b \le 2$ : on garde un peu de l’image de base + on booste les contours !).

---

## 4. MÉTHODE 4 — Ondelettes 2D & Débruitage par seuillage

- **Décomposition multirésolution (1 niveau) :** on applique un filtre Passe-Bas (**L**) et Passe-Haut (**H**) horizontalement puis verticalement + sous-échantillonnage par 2 ($D\downarrow$) $\implies$ **4 sous-bandes** :
  - **`LL`** : **Approximation** (version miniature basse résolution — contient l’énergie principale).
  - **`HL` / `LH`** : détails horizontaux et verticaux (contours).
  - **`HH`** : détails diagonaux (très hautes fréquences $\to$ surtout du **bruit** !).
  - Au niveau 2, on re-décompose uniquement **`LL₁`** en `LL₂, HL₂, LH₂, HH₂`, etc.
- **Débruitage multi-échelle (3 étapes) :**

$$
\text{Image bruitée} \xrightarrow{\text{Ondelettes 2D}} \text{Coeffs} \xrightarrow{\text{Seuillage (seuil } t\text{)}} \text{Coeffs nettoyés} \xrightarrow{\text{Ondelettes}^{-1}} \text{Image débruitée}
$$

- **Les 2 formules de seuillage (sur chaque coefficient de détail $s$) :**

**Seuillage dur (*Hard*)** *(brutal : saut discontinu en $\pm t$)* :

$$
T^{\text{hard}}(s) = \begin{cases} s & \text{si } \lvert s\rvert > t \\ 0 & \text{si } \lvert s\rvert \le t \end{cases}
$$

**Seuillage doux (*Soft*)** *(continu : réduit les artefacts visuels, souvent meilleur !)* :

$$
T^{\text{soft}}(s) = \begin{cases} \text{sgn}(s)(\lvert s\rvert - t) & \text{si } \lvert s\rvert > t \\ 0 & \text{si } \lvert s\rvert \le t \end{cases}
$$

---

## 5. MÉTHODE 5 — Rappels M1 utiles (au cas où)

- **Taille d’une image numérique :** $\text{Taille (octets)} = \dfrac{\text{lignes} \times \text{colonnes} \times N_b}{8}$ *(puis $\div 1024$ pour les Ko)*. L’œil humain distingue ~32 à 64 niveaux de gris ; si $N_b$ est trop petit (ex. 2 bits = 4 niveaux) $\to$ **faux contours**.
- **Traitements point à point** (sur pixel $r \in [0, 1]$) :
  - **Négatif :** $s = 1 - r$ (ou $255 - r$).
  - **Loi gamma (puissance) :** $s = c \cdot r^\gamma$ $\to$ **$\gamma < 1$ éclaircit** les zones sombres ; **$\gamma > 1$ assombrit** (plus $\gamma$ est grand, plus c’est sombre — utile contre le brouillard !).
  - **Logarithme :** $s = c\log(1+r)$ (compresse les grandes valeurs, utile pour afficher un spectre de Fourier !).
- **Égalisation d’histogramme :** utilise la fonction de répartition (ddp cumulée) pour **étaler** l’histogramme sur tout $[0, 255]$ $\implies$ **améliore le contraste** d’une image trop sombre ou trop délavée.
- **Convolution vs Corrélation :** la corrélation mesure la **similitude** (fait glisser le masque tel quel) ; la convolution retourne le masque de 180° avant de le faire glisser (identique si le masque est symétrique !).
- **Détection de contours (spatiale) :**
  - **Dérivée 1re (Gradient / Sobel)** : pic sur les contours, sensible à la direction ($G_x, G_y$).
  - **Dérivée 2nde (Laplacien)** : somme des coefficients = `0`, très sensible aux détails fins (et au bruit !). Rehaussement direct : $I_{\text{réh}} = I - \nabla^2 I$ (centre du masque = `5` au lieu de `-4`).

$$
\text{Masque Laplacien} = \begin{pmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{pmatrix}
$$

---

## 6. Plan conseillé pour ta feuille A4 manuscrite (Partie Image)

- **Recto (Restauration & Déconvolution — le « kit à points ») :**
  1. Schéma $g = h * f + n \iff G = HF + N$ + différence **Rehaussement (subjectif) vs Restauration (objectif)**.
  2. Le tableau **Inverse / Pseudo-inverse / Wiener** avec les **3 formules exactes** + les **cas limites $K=0$ et $K=\infty$** + la phrase **choix de $K$ en pratique**.
  3. Le tableau **Bruits → Filtres** (Gaussien $\to$ géométrique/adaptatif ; Poivre & Sel $\to$ médian ou contraharmonique $R>0$ poivre / $R<0$ sel ; Périodique $\to$ réjecteur de bande dans Fourier) + formule filtre adaptatif.
- **Verso (Fourier 2D + Ondelettes + Rappels M1) :**
  4. **Fourier 2D** : Module vs Phase + tableau des **6 formules** (Passe-Bas & Passe-Haut : Idéal, Butterworth, Gaussien) + Laplacien + Rehaussement $a + b H_{hp}$.
  5. **Ondelettes 2D** : schéma `LL / HL / LH / HH` + pipeline débruitage + formules **Hard vs Soft thresholding**.
  6. 4 lignes de rappels M1 : **Taille d’image**, **Gamma** ($\gamma < 1$ éclaircit, $\gamma > 1$ assombrit), **Égalisation d’histogramme**, **Médian**, **Sobel vs Laplacien**.
