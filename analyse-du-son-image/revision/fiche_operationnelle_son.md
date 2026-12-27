# Fiche Opérationnelle — Analyse du Son (M2 IAFA / KINX9AC1)

> **Objectif de cette fiche :** regrouper **toutes les méthodes qui tombent à l'examen**, comment les appliquer sans erreur et comment les rédiger vite. Tu peux recopier l'essentiel sur ta **feuille A4 recto-verso manuscrite autorisée**.

---

## 0. La carte mentale globale (le pipeline en 3 étapes)

Tout système de reconnaissance de la parole suit ce schéma :

```
Signal audio brut
   │
   ▼  (1) PRÉTRAITEMENT / PARAMÉTRISATION  [Cours M1]
       Découpage en trames (~20 ms, ex. 1024 pts, recouvrement 50 %)
       → vecteurs acoustiques (ex. MFCC, ou étiquette dans {O, F, N, L, V})
   │
   ▼  (2) MODÉLISATION  [Cours M2]
       Comparer à des modèles appris : DTW, GMM, HMM (MMC), ou DNN/RNN
   │
   ▼  (3) PRISE DE DÉCISION  [Cours M2]
       Choisir le mot le plus probable (coût minimal en DTW ou en -log HMM)
```

---

## 1. MÉTHODE 1 — Phonèmes & 5 classes acoustiques (🔥 Priorité 1)

### Le tableau complet à recopier sur ta fiche A4

| Classe | Code | Comment la reconnaître | Phonèmes API du français (avec exemples) |
| :--- | :---: | :--- | :--- |
| **Occlusives** | **`O`** | On bloque l'air puis « explosion » (*Pa-Ta-Ka / Ba-Da-Ga*) | Non voisées : **`/p/`** (*paie*), **`/t/`** (*taie*), **`/k/`** (*quai*)<br>Voisées : **`/b/`** (*baie*), **`/d/`** (*dais*), **`/g/`** (*gai*) |
| **Fricatives** | **`F`** | Air freiné qui siffle/frotte (*F-S-Ch / V-Z-J*) | Non voisées : **`/f/`** (*fait*), **`/s/`** (*sait*), **`/ʃ/`** (*chez*)<br>Voisées : **`/v/`** (*vais*), **`/z/`** (*zéro*), **`/ʒ/`** (*geai*) |
| **Nasales** *(consonnes)* | **`N`** | L'air passe par le nez (*M-N-Gn*) | **`/m/`** (*mais*), **`/n/`** (*nez*), **`/ɲ/`** (*gagner*) |
| **Liquides** | **`L`** | L'air glisse sur les côtés ou au fond (*L-R*) | **`/l/`** (*lait*), **`/R/`** ou **`/r/`** (*raie*) |
| **Voyelles & semi-voyelles** | **`V`** | Voix libre qui résonne (bouche ouverte) | **Orales :** `/i/` (*lit*), `/e/` (*les*), `/ɛ/` (*lait*), `/a/` (*là*), `/y/` (*lu*), `/ø/` (*leu*), `/œ/` (*leur*), `/ə/` (*le*), `/u/` (*loup*), `/o/` (*lot*), `/ɔ/` (*lotte*)<br>**Voyelles nasales :** `/ɛ̃/` (*lin*), `/ɑ̃/` (*lent*), `/ɔ̃/` (*long*), `/œ̃/` (*brun*)<br>**Semi-voyelles (glissantes) :** `/j/` (*yéyé, bien*), `/w/` (*ouais*), `/ɥ/` (*huer*) |

> **⚠️ PIÈGES CLASSIQUES À L'EXAMEN :**
> 1. Les **voyelles nasales** (`/ɛ̃/`, `/ɑ̃/`, `/ɔ̃/`, `/œ̃/`) sont des **VOYELLES (`V`)**, **PAS** des consonnes nasales (`N`) !
> 2. Les **semi-voyelles** (`/j/`, `/w/`, `/ɥ/`) sont regroupées avec les voyelles (`V`) (vérifie l'énoncé, c'est précisé).
> 3. **Astuce de vérification gratuite :** s'il y a un exercice HMM juste après (avec un tableau d'émission), l'état qui a un coût **`0`** pour une classe te **confirme la classe acoustique** du phonème correspondant !

### Bonus : lire un spectrogramme (Cours 1)
- **Spectrogramme** = temps (axe horizontal) × fréquence (axe vertical) × énergie (noir = fort).
- **Voyelles** : bandes horizontales sombres bien nettes = **formants** ($F_1, F_2, F_3$).
  - `/a/` : $F_1$ haut (~800 Hz), $F_2$ moyen (~1300 Hz) — *voyelle ouverte*.
  - `/i/` : $F_1$ bas (~300 Hz), $F_2$ très haut (~2200 Hz) — *fermée, antérieure*.
  - `/u/` : $F_1$ bas (~300 Hz), $F_2$ bas (~800 Hz) — *fermée, postérieure*.
- **Consonnes :**
  - **Occlusives** : zone blanche (silence) + trait vertical net (**barre d'explosion**). Si voisée (`/b, d, g/`), petite barre noire tout en bas (**barre de voisement**).
  - **Fricatives** : nuage gris/noir brouillé dans les hautes fréquences (bruit de friction).

---

## 2. MÉTHODE 2 — Dynamic Time Warping / DTW (🔥 Priorité 1)

**À quoi ça sert ?** Comparer un mot prononcé (**Observation**, longueur $N$) à un mot modèle (**Référence**, longueur $M$) même s'ils n'ont pas la même durée (quelqu'un parle plus vite ou plus lentement).

### Convention de la grille
- **Colonnes** ($j = 1 \dots M$) = **Référence** (de gauche à droite).
- **Lignes** ($i = 1 \dots N$) = **Observation** (de haut en bas).
- **Départ** = coin **haut-gauche** $(1,1)$. **Arrivée** = coin **bas-droite** $(N,M)$.
- $d(i, j)$ = distance locale entre l'observation $i$ et la référence $j$ (lue dans le Tableau 1 de l'énoncé).

### Recette pas à pas (pondération symétrique `1, 2, 1` — la plus courante)

```
       j-1      j
i-1   (•) ──┐
         \2 │1
i     (•)──▶(i,j)
         1
```

1. **Initialisation (coin haut-gauche) :** $g(1, 1) = d(1, 1)$
   *(Note : certains ouvrages mettent $2 \cdot d(1,1)$ en comptant un poids initial de 2 ; la normalisation ci-dessous s'adapte en conséquence.)*
2. **Première ligne** ($i=1, j \ge 2$, on ne peut venir que de la gauche) : $g(1, j) = g(1, j-1) + 1 \cdot d(1, j)$
3. **Première colonne** ($j=1, i \ge 2$, on ne peut venir que du haut) : $g(i, 1) = g(i-1, 1) + 1 \cdot d(i, 1)$
4. **Reste du tableau** (ligne par ligne, de gauche à droite) :

$$
g(i, j) = \min \begin{cases} g(i-1, j) + 1 \cdot d(i, j) & \text{(depuis le HAUT)} \\ g(i-1, j-1) + 2 \cdot d(i, j) & \text{(depuis la DIAGONALE)} \\ g(i, j-1) + 1 \cdot d(i, j) & \text{(depuis la GAUCHE)} \end{cases}
$$

*Conseil :* garde de minuscules flèches au crayon pour savoir d'où vient le minimum ! En cas d'**égalité**, garde **toutes** les flèches gagnantes (il peut y avoir plusieurs meilleurs chemins).

5. **Backtracking (tracer le chemin) :** pars de la case finale $(N, M)$ et remonte les flèches gagnantes jusqu'à $(1, 1)$. Repasse le(s) chemin(s) au fluo ou en couleur.
6. **Normalisation (indispensable pour comparer des mots de longueurs différentes !) :**

$$
\text{Coût normalisé} = \frac{g(N, M)}{\text{Poids total du chemin}}
$$

- Avec pondération symétrique $(1,2,1)$ et $g(1,1)=d(1,1)$ : le poids total de **n'importe quel chemin** vaut toujours **$N + M - 1$** (1 pour la case de départ + $(N-1)$ pas verticaux + $(M-1)$ pas horizontaux).
- *(Si $g(1,1) = 2\cdot d(1,1)$, le poids total vaut $N + M$. Précise toujours le dénominateur sur ta copie !)*

**Variante pondération asymétrique** (ex. Haut $= 1$, Diagonale $= 1$, Gauche $= 0$) :

$$
g(i,j) = \min \Big( g(i-1,j) + d(i,j),\; g(i-1,j-1) + d(i,j),\; g(i,j-1) + 0 \Big)
$$

Ici le poids total vaut simplement $N$ (longueur de l'observation). **Toujours lire le petit schéma de flèches dans l'énoncé !**

### Comment rédiger facilement à l'examen (Question 2)
> *« Avec la pondération symétrique (1, 2, 1), le poids total d'un chemin de longueur $(N, M)$ est $W = N + M - 1$.*
> - *Mot 1 : $g(N, M) = \dots \implies D_{\text{norm}} = \dots / \dots \approx \dots$*
> - *Mot 2 : $g(N, M) = \dots \implies D_{\text{norm}} = \dots / \dots \approx \dots$*
> - *Mot 3 : $g(N, M) = \dots \implies D_{\text{norm}} = \dots / \dots \approx \dots$*
>
> *Le mot le plus probable est **[Mot X]** car il possède le **coût normalisé minimal** ($D_{\text{norm}} = \dots$). »*

---

## 3. MÉTHODE 3 — Modèles de Markov Cachés (HMM) & Viterbi en `-log` (🔥 Priorité 1)

**À quoi ça sert ?** Comme la DTW, reconnaître un mot, mais avec un modèle probabiliste (un automate à états : chaque état émet des observations avec certaines probabilités, et on passe d'un état à l'autre avec des probabilités de transition).

### Les 2 règles d'or du passage en `-log`
En probabilités classiques, on **multiplie** des nombres entre $0$ et $1$ (risque d'*underflow* numérique) et on cherche le **maximum**.
En prenant $-\log(p)$ (qui est $\ge 0$) :
1. **Multiplication $\longrightarrow$ Addition ($+$)**
2. **Maximiser la probabilité $\longrightarrow$ Minimiser le score (`min`)**
   - Un coût de **`0`** = très probable ($-\log(1) = 0$).
   - Plus le score final est **petit**, plus le mot est **probable** !

### Les éléments d'un HMM $\Lambda = \{\Pi, A, B\}$
- **Topologie gauche-droite (Bakis) :** `D` (Début, non émetteur) $\to$ états `1, 2, ..., K` (émetteurs) $\to$ `F` (Fin, non émetteur).
- **Matrice de transition $A = (a_{ij})$** (en $-\log$) : coût pour passer de l'état $i$ à l'état $j$ (ex. rester dans $i$ : $a_{ii}$ ; avancer vers $i+1$ : $a_{i,i+1}$ ; entrer `D -> 1` : $a_{D,1}$ ; sortir `K -> F` : $a_{K,F}$).
- **Matrice d'émission $B = b_i(o_t)$** (en $-\log$) : coût pour observer le symbole $o_t$ quand on est dans l'état $i$ (lu dans le Tableau 2).

### Recette pas à pas pour remplir le tableau de Viterbi (en `-log`)
- **Colonnes** = observations $o_1, o_2, \dots, o_T$ (temps $t = 1 \dots T$).
- **Lignes** = états $1, 2, \dots, K$, puis `F`.

1. **Colonne $t = 1$ (initialisation) :** on ne peut entrer que dans les états reliés à `D` (en général uniquement l'état `1`) :

$$
\delta_1(1) = a_{D,1} + b_1(o_1)
$$

Les autres états non reliés à `D` sont **impossibles** (laisse un tiret `-` ou $\infty$).

2. **Colonnes $t = 2 \dots T$ (récurrence), colonne par colonne :** pour chaque état $j \in \{1 \dots K\}$, on regarde **tous les états $i$ qui ont une flèche vers $j$** dans le graphe (typiquement $i = j$ « rester » et $i = j-1$ « avancer ») :

$$
\delta_t(j) = \min_{i \to j} \Big( \delta_{t-1}(i) + a_{i,j} \Big) + b_j(o_t)
$$

*Astuce calcul rapide :* d'abord on calcule le `min` entre *(score au temps précédent + coût de transition)*, puis on **ajoute une seule fois** le coût d'émission $b_j(o_t)$ de la case !

3. **Terminaison (ligne `F`, uniquement à la dernière colonne $t = T$) :** `F` est un état **non émetteur** (pas de $b_F$ !). On prend la case **juste au-dessus** (état $K$ à $t=T$) + la transition de sortie :

$$
\delta_T(F) = \delta_T(K) + a_{K,F}
$$

*(Si plusieurs états mènent à `F`, on prend le `min`.)*

4. **Backtracking :** pars de `F` à $t=T$, remonte vers l'état $K$ à $t=T$, puis remonte les flèches gagnantes colonne par colonne jusqu'à $t=1$.
   - Attention : **en Viterbi, une flèche relie toujours la colonne $t-1$ à la colonne $t$** (horizontal = on reste dans l'état ; diagonale descendante = on avance d'un état ; jamais de mouvement purement vertical sauf pour `K -> F` !).

### Comment rédiger facilement à l'examen
> *« En passant en $-\log$, on cherche le score cumulé **minimal** :*
> - *Modèle 1 : score final en $F$ = $\dots$, meilleur(s) chemin(s) d'états : `D → 1 → ... → F`.*
> - *Modèle 2 : score final en $F$ = $\dots$, meilleur(s) chemin(s) d'états : `D → 1 → ... → F`.*
>
> *Le mot le plus probable est **[Modèle X]** (score minimal en $-\log$). »*

---

## 4. MÉTHODE 4 — Rappels Signal & Paramétrisation (Cours M1 + début Cours 3)

À connaître pour les questions courtes de compréhension (ou QCM / définitions) :

### Bases physiques & numérisation
- **Fréquence ($f$, en Hz)** = nombre de vibrations/seconde (hauteur du son : grave = basse fréq., aigu = haute fréq.). Audition humaine : **20 Hz – 20 kHz**. Parole : **< 8000 Hz** (téléphone fixe : < 3400 Hz).
- **Intensité (en dB)** = amplitude de la vibration (0 dB = seuil d'audition, 120 dB = douleur).
- **Fenêtrage glissant (trames) :** la parole varie tout le temps, mais elle est **quasi-stationnaire sur 10 à 50 ms** (typiquement **20 ms**, ex. 1024 points avec **recouvrement de 50 %** = 512 points).
- **Fenêtre de Hamming :** $w(n) = 0{,}54 - 0{,}46 \cos\!\left(\frac{2\pi n}{N-1}\right)$. **Pourquoi ?** Pour **limiter les effets de bord** (discontinuités aux extrémités de la trame avant la FFT).

### Descripteurs classiques

| Type | Descripteur | Rôle / idée clé |
| :--- | :--- | :--- |
| **Temporel** | **Énergie** ($E = \frac{1}{N}\sum s_n^2$) | Détecter les silences (VAD), distinguer voisé (fort) / non-voisé (faible). |
| **Temporel** | **ZCR** (*Zero Crossing Rate*) | Nb de passages par zéro : élevé pour les fricatives/bruits aigus, plus discriminant que l'énergie. |
| **Fréquentiel** | **TFD / FFT** | Passe du temps aux fréquences. **Fenêtre longue** (bande étroite) $\to$ bonne résolution fréq. (voit les harmoniques / $F_0$). **Fenêtre courte** (bande large) $\to$ bonne résolution temporelle (voit les **formants** $F_1, F_2, F_3$). |
| **Cepstral (Parole)** | **MFCC** | Les rois de la parole ! Voir schéma ci-dessous. |
| **Hauteur (Voix)** | **$F_0$ (Fondamentale)** | Vibration des cordes vocales (mélodie/intonation). Extraite par **autocorrélation**, **AMDF**, ou **peigne spectral**. |
| **Musique** | **Chromas (PCP)** | Spectre replié en **12 classes** (les 12 demi-tons de la gamme) $\to$ rois de l'analyse musicale. |

### Pipeline MFCC (6 étapes — très classique en question de cours !)
```
Signal ──▶ 1. Préaccentuation (filtre passe-haut : booste les aigus)
       ──▶ 2. Fenêtrage (Hamming, trame ~20 ms)
       ──▶ 3. |FFT| (module du spectre)
       ──▶ 4. Filtrage banc triangulaire sur échelle MEL
              (linéaire en basses fréq., logarithmique en hautes fréq. = oreille humaine)
       ──▶ 5. Log (transforme le produit Source × Conduit en somme !)
       ──▶ 6. FFT⁻¹ ou DCT → Cepstre (on garde les ~12-13 premiers coeffs, hors 1er = énergie)
```
**Idée clé MFCC :** réalise une **déconvolution source / conduit** (transformation homomorphique) pour séparer la hauteur de voix ($F_0$) de la forme du conduit vocal (enveloppe spectrale / formants qui identifient le phonème).

---

## 5. MÉTHODE 5 — Culture Modélisation Statistique & Deep Learning (Cours 3)

Si une question de cours tombe sur le reste du Cours 3 :

- **Cadre Bayésien (Maximum a posteriori / vraisemblance) :**

$$
s^*(y) = \arg\max_k P(k \mid y) = \arg\max_k \frac{P(y \mid k)\,P(k)}{P(y)} = \arg\max_k P(y \mid k)\,P(k)
$$

*(Si classes équiprobables : on maximise juste $P(y \mid k)$.)*

- **Détection d'activité vocale (VAD) :** 2 classes (Parole / Non-Parole) sur l'énergie $\to$ apprendre un simple **seuil** $y^*$.
- **GMM (Gaussian Mixture Model) :** un son ne forme pas une seule gaussienne (variabilité inter/intra-locuteur) $\to$ on le modélise par une **somme pondérée de $N$ gaussiennes** : $P(y \mid k) = \sum_{i=1}^N \alpha_k^i \mathcal{N}(y; m_k^i, \Sigma_k^i)$.
  - **Apprentissage des GMM :** algorithme **EM** (*Expectation-Maximisation* : initialisation par *k-means* / QV, puis alternance Estimation des probas d'appartenance / Maximisation des $\alpha, m, \Sigma$).
- **Les 3 problèmes des HMM :**
  1. Calcul de vraisemblance / décodage du meilleur chemin $\to$ **Viterbi** (ou Forward).
  2. Apprentissage des paramètres $(A, B, \Pi)$ $\to$ **Baum-Welch** (c'est EM appliqué aux HMM).
- **Réseaux de neurones en parole :**
  - **DNN / MLP** : remplace les GMM pour estimer les probabilités d'émission des états HMM (système hybride DNN-HMM).
  - **RNN** : boucle récurrente pour garder une mémoire temporelle (limite : gradient qui disparaît).
  - **LSTM / GRU** : cellules à portes (oubli, entrée, sortie ; GRU fusionne oubli et entrée) pour gérer les dépendances longues.

---

## 6. Plan conseillé pour ta feuille A4 manuscrite (Partie Son)

- **Recto (le « kit à points ») :**
  1. Le **tableau des 5 classes acoustiques** (`O, F, N, L, V`) + tous les phonèmes API avec 1 mot-exemple + le rappel en rouge : *voyelles nasales = V, semi-voyelles = V*.
  2. L'encadré **DTW** : schéma des flèches $(1,2,1)$ + formule `min` + normalisation ($N+M-1$ ou $N+M$) + variante asymétrique $(1,1,0)$.
  3. L'encadré **HMM / Viterbi en `-log`** : rappel « $+$ et `min` », formule d'init `D->1`, formule de récurrence $\min(\delta_{t-1}(i) + a_{ij}) + b_j(o_t)$, sortie `K->F` sans émission.
- **Verso (les rappels & questions de cours) :**
  4. Le **pipeline MFCC en 6 étapes** + pourquoi Hamming + échelle Mel + déconvolution source/conduit.
  5. Le **triangle vocalique** (`/a, i, u/` dans le plan $F_1, F_2$) + signatures spectrogramme (occlusive vs fricative vs voyelle).
  6. 4 lignes sur **Bayes / GMM-EM / Baum-Welch / Énergie-ZCR-$F_0$-Chromas / RNN-LSTM-GRU**.
