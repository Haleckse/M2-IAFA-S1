# Fiche de Révision — Modèles de Markov Cachés (HMM)

**Matière** : Apprentissage Automatique 2 (`KINX9AB1`) — M2 IAFA / IMA  
**Programme de l'examen** : Modèles de séquences et Modèles de Markov Cachés (HMM)  
**Sources** : Cours 2 (`M2_ML2_slides_cours_HMM_2026.pdf`), TD 1 (`td1-hmm.pdf`), Annales 2022–2023, 2023–2024 et 2024–2025.

> 💡 **L'idée générale d'un HMM (en 2 phrases)**  
> Imagine que ton ami habite dans une autre ville et t'appelle tous les soirs. Tu ne vois pas la météo chez lui — c'est comme s'il y avait un **rideau** devant sa fenêtre (**l'état caché** : Soleil ou Nuage). En revanche, il te raconte ce qu'il a fait dans la journée (**l'observation** : Tennis ou Canapé). Un **HMM**, c'est un jeu de détective mathématique qui permet de deviner ce qui se passe derrière le rideau en regardant les indices qui en sortent au fil du temps.

---

## 1. Vue d'ensemble et modèles de séquences

### 1.1 Cas d'usage typiques
- **Traitement du Langage Naturel (NLP)** : modèles de langage (prédire le mot suivant), étiquetage morpho-syntaxique (*Part-of-Speech / POS tagging*), reconnaissance d'entités nommées (NER), alignement de mots en traduction.
- **Traitement de la Parole (Speech)** : reconnaissance automatique de la parole (ASR), diarisation du locuteur (*qui parle quand ?*), synthèse vocale.
- **Autres** : bio-informatique, suivi d'états cachés dans le temps (météo, casino, finance, diagnostic système).

### 1.2 Progression vers les HMM (modèles de langage)

> 💡 **L'analogie des dés magiques (pour comprendre le tableau ci-dessous)**  
> Imagine que pour écrire une phrase, on lance des dés dont les faces sont des mots :
> - **Contexte gauche complet** : tu fabriques un dé différent pour *chaque début de phrase possible*. Il te faudrait un entrepôt infini de dés, et si une phrase est nouvelle, tu n'as pas son dé !
> - **Sac de mots (Unigramme)** : tu as *un seul gros sac* où tu pioches des mots au hasard sans regarder l'ordre — comme si tu secouais un dictionnaire.
> - **Markov d'ordre 1 (Bigramme)** : tu as *un dé par mot*. Tu regardes juste le dernier mot prononcé pour choisir quel dé lancer ensuite.
> - **Modèle à classes (Brown)** : pour avoir moins de dés, tu ranges les mots dans des *tiroirs* (ex. tiroir « Noms », tiroir « Verbes »), mais chaque mot n'a le droit d'être que dans **un seul** tiroir. Problème : où ranger le mot « *vol* » qui peut être un nom ou un verbe ?
> - **HMM** : même principe de tiroirs cachés, **sauf qu'un même mot peut se trouver dans plusieurs tiroirs différents** ! Quand tu entends « *vol* », tu ne sais plus immédiatement de quel tiroir il vient : tu dois enquêter grâce au contexte.

Pour modéliser la probabilité d'une séquence d'observations $O = (O_1, O_2, \dots, O_n)$ sur un vocabulaire de taille $|V|$ (avec $N$ états/classes pour les modèles à variables latentes) :

| Modèle | Formule $P(\text{start}, O_1, \dots, O_n, \text{stop})$ | Hypothèse | Paramètres | Limite principale |
| :--- | :--- | :--- | :--- | :--- |
| **Contexte gauche complet** | $\prod_{i=1}^n P(O_i \mid \text{start}, O_1, \dots, O_{i-1})$ | Aucune (règle de chaîne exacte) | Exponentiel / infini | Ne généralise pas : toute phrase jamais vue a une proba nulle |
| **Sac de mots (Unigramme)** | $\prod_{i=1}^n P(O_i)$ | Indépendance totale des mots | $O(|V|)$ | Hypothèse trop forte, ignore l'ordre des mots |
| **Markov d'ordre 1 (Bigramme)** | $\prod_{i=1}^n P(O_i \mid O_{i-1})$ | $O_i$ ne dépend que de $O_{i-1}$ | $O(|V|^2)$ | Mémoire très courte, matrices creuses si $|V|$ est grand |
| **Markov d'ordre $m$ ($m+1$-gramme)** | $\prod_{i=1}^n P(O_i \mid O_{i-m}, \dots, O_{i-1})$ | $O_i$ dépend des $m$ précédents | $O(|V|^{m+1})$ | Explosion combinatoire du nombre de paramètres |
| **Modèle à classes (Brown et al., 1990)** | $\prod_{i=1}^n \eta(O_i \mid \text{cl}(O_i))\,\gamma(\text{cl}_i \mid \text{cl}_{i-1})$ | Chaque mot appartient à **une seule** classe connue | $O(N^2 + |V|)$ | Un mot ambigu (ex. *vol* : nom ou verbe) ne peut pas avoir plusieurs classes |
| **HMM (1er ordre)** | $\prod_{i=1}^{n+1} \eta(O_i \mid S_i)\,\gamma(S_i \mid S_{i-1})$ (modèle joint) | États **cachés** ; plusieurs états peuvent partager les mêmes observations | $O(N^2 + N \cdot |V|)$ | Hypothèse de Markov (mémoire courte) et indépendance des observations |

> **Différence clé entre le modèle de Brown et un HMM** : dans un HMM, **les différents états peuvent partager les mêmes mots/observations** (un même symbole observé peut être émis par plusieurs états cachés différents). C'est ce qui rend l'état véritablement *caché* (non déductible de manière déterministe à partir du seul symbole observé).

---

## 2. Définition formelle d'un HMM du 1er ordre

Un Modèle de Markov Caché (modèle génératif dirigé) modélise conjointement :
- une **séquence d'états cachés** (latents — ce qui se passe *derrière le rideau*) : $S = (S^0, S^1, \dots, S^{T-1})$ prenant leurs valeurs dans un ensemble fini de taille $N$ : $\{y_0, y_1, \dots, y_{N-1}\}$ ;
- une **séquence d'observations** (les *indices visibles*) : $O = (O^0, O^1, \dots, O^{T-1})$ prenant leurs valeurs dans un vocabulaire fini de taille $M$ : $\{x_0, x_1, \dots, x_{M-1}\}$.

```mermaid
flowchart LR
    S0(("y(0) caché")) --> S1(("y(1) caché")) --> S2(("y(2) caché")) --> St(("...")) --> ST(("y(T-1) caché"))
    S0 --> O0["x(0) observé"]
    S1 --> O1["x(1) observé"]
    S2 --> O2["x(2) observé"]
    ST --> OT["x(T-1) observé"]
```

> 💡 **Attention au vocabulaire : tous les états sont cachés !**  
> Dans un HMM, il n'y a pas « des états cachés et des états visibles », mais deux niveaux distincts :
> - **Les états (tous cachés)** : ce sont uniquement eux qui s'enchaînent dans le temps via la matrice de **transition $A$** (*flèches horizontales*).
> - **Les observations (toutes visibles)** : ce sont des indices émis au même instant par l'état caché courant via la matrice d'**émission $B$** (*flèches verticales*). Elles ne transitent jamais entre elles.

#### Comment dessiner le graphe d'un HMM à l'examen (recette en 4 étapes)
1. **En haut** : un **cercle** par état caché ($y_0, y_1, \dots$).
2. **Entre les cercles** : les flèches de **transition ($A$)** orientées — **sans oublier les boucles** ($y_i \to y_i$) ! *Vérif : la somme des flèches sortantes de chaque cercle vaut $1$.*
3. **En bas** : un **rectangle** par observation ($x_0, x_1, \dots$) — *aucune flèche entre rectangles*.
4. **Du haut vers le bas uniquement** : les flèches d'**émission ($B$)** (en pointillés ou autre couleur) de chaque état caché vers ses observations possibles. *Vérif : la somme des flèches d'émission sortant de chaque cercle vaut aussi $1$.*

### 2.1 Les 3 hypothèses fondamentales (à savoir citer !)

> 💡 **Les 3 règles simples du jeu** :
> 1. **Mémoire de poisson rouge (Markov 1er ordre)** : pour choisir le temps de demain, le ciel ne regarde *que* la météo d'aujourd'hui — il a complètement oublié celle d'hier ou d'avant-hier.
> 2. **Les règles ne changent jamais (Stationnarité)** : les dés utilisés lundi sont exactement les mêmes que ceux utilisés vendredi (les probabilités ne changent pas avec le temps).
> 3. **Chacun dans sa bulle (Indépendance conditionnelle)** : aujourd'hui, ton ami choisit Tennis ou Canapé en regardant *uniquement* la météo d'aujourd'hui, sans se soucier de ce qu'il a fait hier ni du temps de demain.

Si l'examen demande *"Commenter la modélisation de ce problème par une chaîne de Markov / un HMM"*, traduis ces 3 idées proprement :
1. **Hypothèse de Markov (1er ordre)** : l'état à l'instant $t$ ne dépend que de l'état à l'instant précédent $t-1$ (propriété sans mémoire au-delà du pas précédent) :
   $$P(S^t \mid S^0, S^1, \dots, S^{t-1}) = P(S^t \mid S^{t-1})$$
2. **Stationnarité (homogénéité temporelle)** : les probabilités de transition $P(S^t = y_j \mid S^{t-1} = y_i)$ et d'émission $P(O^t = x_k \mid S^t = y_i)$ ne dépendent pas du temps $t$.
3. **Indépendance conditionnelle des observations** : l'observation $O^t$ ne dépend que de l'état caché courant $S^t$ (indépendamment des autres observations et des autres états) :
   $$P(O^t \mid S^0, \dots, S^{T-1}, O^0, \dots, O^{t-1}) = P(O^t \mid S^t)$$

> **Remarque critique (pour commenter un modèle réaliste)** : dans la réalité (ex. un fumeur qui arrête de fumer, ou une phrase longue), l'hypothèse de Markov d'ordre 1 et la stationnarité sont des **simplifications** : la probabilité de rechuter peut dépendre de plusieurs jours passés (ordre $m > 1$) ou évoluer dans le temps (non-stationnarité).

### 2.2 Les paramètres $\lambda = (A, B, \pi)$ et LE PIÈGE DES CONVENTIONS MATRICIELLES

> 💡 **Les 3 boîtes qui définissent entièrement un HMM** :
> - **$\boldsymbol{\pi}$ (la case Départ)** : la pièce qu'on lance le *tout premier jour* pour savoir dans quel état caché on démarre.
> - **$A$ (le GPS caché)** : le tableau qui donne les chances de passer d'un état caché à un autre du jour au lendemain (les flèches horizontales sur le dessin).
> - **$B$ (le traducteur caché $\to$ visible)** : le tableau qui dit quel indice visible a des chances d'apparaître selon l'état caché actuel (les flèches verticales sur le dessin).

Formellement, un HMM est entièrement défini par :
1. **Vecteur de probabilités initiales** $\boldsymbol{\pi}$ de taille $N$ : $\pi_i = P(S^0 = y_i)$ avec $\sum_{i=0}^{N-1} \pi_i = 1$.
2. **Matrice de transition** $A$ de dimension $N \times N$ entre états cachés.
3. **Matrice d'émission (ou d'observation)** $B$ entre états cachés et observations.

> [!CAUTION]
> **PIÈGE N°1 À L'EXAMEN : LISEZ TOUJOURS LA DÉFINITION DE $a_{ij}$ ET $b_{ij}$ DANS L'ÉNONCÉ !**  
> La barre « $\mid$ » dans $P(\text{Arrivée} \mid \text{Départ})$ se lit toujours **« en partant de »**. Toutes les flèches qui partent d'un même état doivent sommer à $1$.  
> Or le TD et les annales ne rangent pas « Départ » et « Arrivée » dans le même sens dans le tableau :
>
> | Convention | Définition dans l'énoncé | Sens des indices | Dimensions de $B$ | Somme = 1 | Équation stationnaire |
> | :--- | :--- | :--- | :--- | :--- | :--- |
> | **TD 1** (*row-stochastic*) | $a_{ij} = P(y_j \mid y_i)$ et $b_{ij} = P(x_j \mid y_i)$ | **Ligne $i$** = départ (conditionnement), **Colonne $j$** = arrivée / observation | $N \times M$ | Chaque **ligne** somme à 1 | $\boldsymbol{\pi}^T A = \boldsymbol{\pi}^T$ |
> | **Annales 2022–2025** (*column-stochastic*) | $a_{ij} = P(y_i \mid y_j)$ et $b_{ij} = P(x_i \mid y_j)$ | **Ligne $i$** = arrivée / observation, **Colonne $j$** = départ (conditionnement) | $M \times N$ | Chaque **colonne** somme à 1 | $A \boldsymbol{\pi} = \boldsymbol{\pi}$ |
>
> **Règle d'or anti-erreur** : dans vos calculs à la main (Forward, Viterbi, stationnaire), **écrivez toujours les probabilités sous la forme explicite $P(y_{\text{suiv}} \mid y_{\text{préc}})$ et $P(x \mid y)$** et lisez-les directement sur le graphe (ou en vérifiant quelle direction somme à $1$) !

### 2.3 Deux façons équivalentes de générer une séquence
1. **Alternée (au jour le jour)** : tirer $S^0 \sim \boldsymbol{\pi}$, émettre $O^0 \sim P(\cdot \mid S^0)$, transiter vers $S^1 \sim P(\cdot \mid S^0)$, émettre $O^1 \sim P(\cdot \mid S^1)$, etc.
2. **En deux temps (d'abord le scénario caché, puis les indices)** : générer toute la chaîne de Markov des états $(S^0, \dots, S^{T-1})$, puis tirer chaque observation $O^t$ indépendamment selon $P(\cdot \mid S^t)$.

### 2.4 Probabilités de séquences et dénombrement

> 💡 **L'analogie du menu au restaurant et du trajet fléché**  
> - **Combien d'histoires cachées possibles ?** Si tu as $N = 2$ choix de météo chaque jour pendant $T = 3$ jours, c'est comme composer un menu avec 2 entrées, 2 plats et 2 desserts : $2 \times 2 \times 2 = 2^3 = 8$ menus possibles ($N^T$).
> - **Probabilité jointe $P(S, O)$** : c'est la chance que *tout le film* (états cachés **ET** observations) se déroule exactement comme prévu. Tu suis simplement le chemin sur le dessin et tu **multiplies toutes les flèches** que tu traverses (départ $\times$ émission $\times$ transition $\times$ émission $\dots$).
> - **Probabilité conditionnelle $P(O \mid S)$** : quelqu'un t'a déjà dévoilé toute la météo de la semaine. Tu n'as plus besoin des flèches de transition ni de $\boldsymbol{\pi}$ : tu multiplies **uniquement** les flèches d'émission de chaque jour !

- **Nombre de séquences d'états possibles** pour une séquence d'observations de longueur $T$ avec $N$ états :
  $$\text{Nombre de séquences} = N^T$$
  *(Si certaines transitions ou émissions ont une probabilité nulle, préciser que $N^T$ est le nombre maximal théorique et exclure les chemins de proba nulle si demandé.)*
- **Probabilité jointe** d'une séquence d'états $S = (S^0, \dots, S^{T-1})$ et d'observations $O = (O^0, \dots, O^{T-1})$ :
  $$P(S, O) = \pi_{S^0}\, P(O^0 \mid S^0) \prod_{t=1}^{T-1} P(S^t \mid S^{t-1})\, P(O^t \mid S^t)$$
- **Probabilité des observations sachant la séquence d'états** (question classique de TD) :
  $$P(O \mid S) = \prod_{t=0}^{T-1} P(O^t \mid S^t)$$

#### Ne plus jamais confondre : Proba conditionnelle vs Jointe vs Forward vs Viterbi

| Notion | Formule | Ce qu'on calcule | Combien de chemins cachés ? |
| :--- | :---: | :--- | :--- |
| **Proba conditionnelle** | $P(O \mid S)$ | Proba des observations **sachant** un chemin d'états donné *(émissions uniquement)* | $1$ chemin imposé |
| **Proba jointe** | $P(O, S)$ | Proba des observations **ET** d'un chemin d'états précis *(départ $\pi$ + transitions + émissions)* | $1$ seul chemin précis |
| **Forward** | $P(O) = \sum_S P(O, S)$ | Proba des observations **toutes seules** *(somme de toutes les probas jointes)* | **Tous** les $N^T$ chemins additionnés |
| **Viterbi** | $P^*(O) = \max_S P(O, S)$ | Proba jointe du **meilleur** chemin caché uniquement | Le **meilleur** chemin |

---

## 3. Distribution stationnaire et suites de Markov (très fréquent en annales)

### 3.1 Distribution stationnaire $\boldsymbol{\pi} = [P(y_i)]_{i=0,\dots,N-1}$

> 💡 **L'analogie des deux salles de jeu reliées par deux portes**  
> Imagine 100 enfants répartis entre deux salles : la salle « Soleil » ($y_0$) et la salle « Nuage » ($y_1$). À chaque coup de sifflet, 30 % des enfants de $y_0$ passent dans $y_1$, et 60 % des enfants de $y_1$ passent dans $y_0$.  
> Au bout de plein de coups de sifflet, les deux salles finissent par atteindre un **équilibre parfait** : à chaque coup de sifflet, il y a **exactement autant d'enfants qui sortent de $y_0$ que d'enfants qui y entrent** ! Le nombre d'enfants dans chaque salle ne bouge plus (même si les enfants continuent de circuler).  
> C'est ça, la **distribution stationnaire** : le pourcentage de temps passé dans chaque état sur le très long terme.

Une distribution $\boldsymbol{\pi}$ est **stationnaire** (invariante) si, après une étape de transition, la distribution des états reste identique. Quelle que soit la convention matricielle, on résout le système linéaire issu de la **loi des probabilités totales** :
$$\begin{cases} P(y_i) = \displaystyle\sum_{j=0}^{N-1} P(y_i \mid y_j)\, P(y_j) & \forall i \in \{0, \dots, N-1\} \\[1em] \displaystyle\sum_{i=0}^{N-1} P(y_i) = 1 \end{cases}$$

**Cas ultra-classique à 2 états ($y_0, y_1$)** :  
Posons $p_{01} = P(y_1 \mid y_0)$ (proba de sortir de $y_0$) et $p_{10} = P(y_0 \mid y_1)$ (proba de sortir de $y_1$). L'égalité « flux sortant = flux entrant » donne :
$$P(y_0) = (1 - p_{01}) P(y_0) + p_{10} P(y_1) \iff p_{01}\, P(y_0) = p_{10}\, P(y_1)$$
En combinant avec $P(y_0) + P(y_1) = 1$, on obtient immédiatement :
$$\boxed{P(y_0) = \frac{p_{10}}{p_{01} + p_{10}}, \qquad P(y_1) = \frac{p_{01}}{p_{01} + p_{10}}}$$
*(Vérification rapide : $P(y_0) P(y_1 \mid y_0) = P(y_1) P(y_0 \mid y_1)$.)*

### 3.2 Suite récurrente $p_n$ et limite quand $n \to +\infty$ (Annale 2022–2023)

> 💡 **L'intuition** : pour savoir quelle chance tu as d'être dans la salle $y_1$ au jour $n$, il n'y a que **deux façons d'y arriver** : soit tu y étais déjà hier et tu y es resté, soit tu étais dans l'autre salle ($y_0$) hier et tu viens de traverser la porte. À force de répéter, $p_n$ s'arrête de bouger ($p_n \approx p_{n-1} \approx \pi$) : on remplace simplement $p_n$ et $p_{n-1}$ par $\pi$ pour trouver la limite !

Soit $p_n = P(S^n = y_1)$ la probabilité d'être dans l'état $y_1$ au jour $n$, avec $P(S^n = y_0) = 1 - p_n$. Par la loi des probabilités totales :
$$p_n = P(y_1 \mid y_1)\, p_{n-1} + P(y_1 \mid y_0)\, (1 - p_{n-1})$$
En notant $\alpha = P(y_0 \mid y_1)$ et $\beta = P(y_1 \mid y_0)$ :
$$p_n = (1 - \alpha) p_{n-1} + \beta (1 - p_{n-1}) = \beta + (1 - \alpha - \beta)\, p_{n-1}$$
Si $0 < \alpha + \beta < 2$, alors $|1 - \alpha - \beta| < 1$ et la suite arithmético-géométrique converge vers son unique point fixe $\pi$ vérifiant :
$$\pi = \beta + (1 - \alpha - \beta)\pi \iff (\alpha + \beta)\pi = \beta \iff \pi = \frac{\beta}{\alpha + \beta}$$

### 3.3 Rappel : Marche aléatoire 1D (Annale 2025)

> 💡 **L'image de la puce qui joue à pile ou face** : une puce sur une règle graduée part de `0`. À chaque saut, elle lance une pièce : Pile $\to$ $+1$ (un pas à droite), Face $\to$ $-1$ (un pas à gauche). En moyenne, droite et gauche s'annulent donc elle reste centrée sur `0` ($\mathbb{E}(S_n) = 0$), mais plus elle fait de sauts, plus l'écart possible autour de `0` grandit ($\text{Var}(S_n) = n$).

Soient $X_1, \dots, X_n$ des variables aléatoires i.i.d. prenant les valeurs $+1$ et $-1$ avec probabilité $\frac{1}{2}$ chacune :
- **Espérance** : $\mathbb{E}(X_i) = \frac{1}{2}(+1) + \frac{1}{2}(-1) = 0$.
- **Variance** : $\text{Var}(X_i) = \mathbb{E}(X_i^2) - \mathbb{E}(X_i)^2 = 1 - 0 = 1$ (car $X_i^2 = 1$ toujours).
- **Position après $n$ sauts** : $S_n = \sum_{i=1}^n X_i$. Par linéarité de l'espérance et indépendance des $X_i$ :
  $$\mathbb{E}(S_n) = \sum_{i=1}^n \mathbb{E}(X_i) = 0, \qquad \text{Var}(S_n) = \sum_{i=1}^n \text{Var}(X_i) = n$$
- **Lien avec le nombre de sauts en avant $Y_n$** : il y a $Y_n$ sauts de $+1$ et $(n - Y_n)$ sauts de $-1$, donc :
  $$S_n = Y_n \cdot (+1) + (n - Y_n) \cdot (-1) = 2Y_n - n$$

---

## 4. Les 3 problèmes classiques de Rabiner (1989)

> 💡 **Les 3 super-pouvoirs du détective HMM** :
> 1. **Évaluation (Forward / Backward)** : *« Quelle chance globale avait cette suite d'indices de se produire ? »* (utile par exemple pour comparer deux HMM : lequel explique le mieux ce que j'ai entendu ?).
> 2. **Décodage (Viterbi / Posterior)** : *« Quel est le scénario caché le plus probable derrière le rideau ? »*
> 3. **Apprentissage (MLE / EM-Baum-Welch)** : *« Je ne connais pas encore les tableaux $A, B, \boldsymbol{\pi}$ : comment les découvrir à partir d'exemples ? »*

| # | Problème | Objectif | Algorithme(s) | Complexité |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Évaluation** | Calculer la vraisemblance d'une séquence d'observations $P(O \mid \lambda)$ | **Forward** (ou **Backward**) | $O(T \cdot N^2)$ |
| **2** | **Inférence / Décodage** | Trouver la meilleure séquence d'états cachés $S^*$ expliquant $O$ | **Viterbi** (global) ou **Posterior decoding** (local) | $O(T \cdot N^2)$ |
| **3** | **Apprentissage** | Estimer les paramètres $\lambda = (A, B, \pi)$ à partir de données | **MLE / comptage** (supervisé) ou **EM / Baum-Welch** (non-supervisé) | Itératif en $O(T \cdot N^2)$ par itération (EM) |

---

### 4.1 Problème 1 : Évaluation — Algorithmes Forward et Backward

On veut calculer :
$$P(O) = \sum_{S \in \{y_0,\dots,y_{N-1}\}^T} P(O, S)$$

> 💡 **Pourquoi on ne teste pas tous les chemins un par un ?**  
> Si la séquence dure 100 jours avec 2 états, il y a $2^{100}$ histoires possibles — plus que le nombre d'atomes dans l'univers !  
> **L'astuce géniale de Forward (le carnet de scores par étape)** : tu avances jour par jour dans un tableau. Pour remplir la case « Soleil au jour 2 », tu n'as **pas** besoin de lister tous les vieux trajets depuis le jour 0 : tu prends simplement les **totaux déjà calculés hier** (colonne $t-1$), tu multiplies chaque total par la flèche qui mène à « Soleil », tu **additionnes** tout ce qui arrive, et tu multiplies par la chance d'observer l'indice d'aujourd'hui !  
> **Et Backward ?** C'est exactement la même idée, mais en lisant le film **à l'envers**, de la fin vers le début !

Calculer cette somme naïvement énumère les $N^T$ chemins, soit une complexité **exponentielle** en $O(T \cdot N^T)$. La programmation dynamique ramène ce calcul à **$O(T \cdot N^2)$**.

#### Algorithme Forward ($\alpha$)
**Définition probabiliste** : probabilité d'observer le préfixe $O^0, \dots, O^t$ **et** de se trouver dans l'état $S_i$ à l'instant $t$ *(« ce qui s'est passé jusqu'ici, en arrivant en $S_i$ »)* :
$$\alpha^t(S_i) = P(O^0, O^1, \dots, O^t, S^t = S_i)$$

1. **Initialisation** ($t = 0$, pour tout $i = 0 \dots N-1$) :
   $$\alpha^0(S_i) = \pi_i \, P(O^0 \mid S_i)$$
2. **Récurrence** ($t = 1 \dots T-1$, pour tout $i = 0 \dots N-1$) :
   $$\alpha^t(S_i) = P(O^t \mid S_i) \sum_{j=0}^{N-1} \alpha^{t-1}(S_j)\, P(S_i \mid S_j)$$
3. **Terminaison** :
   $$P(O) = \sum_{j=0}^{N-1} \alpha^{T-1}(S_j)$$

> 💡 **Méthode pratique « à la main » pour remplir le tableau Forward**  
> Dessine un tableau avec **les états cachés en lignes** et **les observations ($O^0, O^1, \dots, O^{T-1}$) en colonnes**, puis remplis-le **colonne par colonne de gauche à droite** :
> - **Colonne $t = 0$** : pour chaque ligne $y_i$, fais $\text{départ } \pi_i \times \text{émission } P(O^0 \mid y_i)$.
> - **Chaque colonne suivante $t \ge 1$** : pour chaque ligne $y_i$, répète toujours les **2 mêmes gestes** :
>   1. **Avancer d'un pas (transitions)** : prends chaque case de la colonne d'avant ($t-1$), multiplie-la par la flèche de transition qui arrive vers $y_i$, et **additionne** tous ces résultats.
>   2. **Payer l'indice du jour (émission)** : multiplie cette somme par $P(O^t \mid y_i)$.
> - **Conclusion** : **additionne la dernière colonne** $\implies$ tu obtiens $P(O)$ !  
> *(Astuce de compréhension : si tu t'arrêtes à n'importe quelle colonne intermédiaire $t$ et que tu l'additionnes, tu obtiens directement la probabilité du début de séquence $P(O^0, \dots, O^t)$ !)*

#### Algorithme Backward ($\beta$)
**Définition probabiliste** : probabilité d'observer le suffixe futur $O^{t+1}, \dots, O^{T-1}$ **sachant** que l'on est dans l'état $S_i$ à l'instant $t$ *(« la chance que tout le reste du film colle, si je suis en $S_i$ maintenant »)* :
$$\beta^t(S_i) = P(O^{t+1}, O^{t+2}, \dots, O^{T-1} \mid S^t = S_i)$$

1. **Initialisation** ($t = T-1$, pour tout $i = 0 \dots N-1$) *(à la fin du film, plus rien à observer $\to$ facteur neutre $1$)* :
   $$\beta^{T-1}(S_i) = 1$$
2. **Récurrence** (en reculant $t = T-2, \dots, 0$, pour tout $i = 0 \dots N-1$) :
   $$\beta^t(S_i) = \sum_{j=0}^{N-1} P(S_j \mid S_i)\, P(O^{t+1} \mid S_j)\, \beta^{t+1}(S_j)$$
3. **Terminaison** :
   $$P(O) = \sum_{i=0}^{N-1} \pi_i \, P(O^0 \mid S_i)\, \beta^0(S_i)$$

> **Astuce de vérification** : pour une même séquence $O$, Forward et Backward doivent donner **exactement le même $P(O)$**, et à n'importe quel instant $t \in \{0, \dots, T-1\}$ on a toujours :
> $$\sum_{i=0}^{N-1} \alpha^t(S_i)\,\beta^t(S_i) = P(O)$$

---

### 4.2 Problème 2 : Décodage — Algorithme de Viterbi et Décodage a posteriori

#### A. Algorithme de Viterbi (décodage global — MAP sur la séquence complète)

> 💡 **L'analogie du tournoi à élimination + le Petit Poucet**  
> Viterbi remplit exactement le même tableau que Forward, **sauf qu'au lieu d'additionner les chemins qui arrivent dans une case, il ne garde que le meilleur champion (`max`) et élimine les autres !**  
> Mais attention : si le champion ne dit pas d'où il vient, on ne saura plus reconstruire son trajet à la fin. Alors à chaque case, comme le Petit Poucet, Viterbi pose une **petite flèche vers l'arrière** — le *backpointer* ($\text{bp}$) — qui montre quel état de la veille lui a permis de gagner.  
> Une fois arrivé au dernier jour, on repère le grand vainqueur et on **suit ses flèches à l'envers** (*backtracing*) jusqu'au jour 0 !

On cherche la séquence d'états $S^* = (S_*^0, \dots, S_*^{T-1})$ qui **maximise la probabilité jointe** $P(S, O)$ (ce qui revient à maximiser $P(S \mid O) = \frac{P(S,O)}{P(O)}$ car $P(O)$ est constant par rapport à $S$).

**Définition** : $\delta^t(S_i)$ est la probabilité maximale parmi tous les chemins de longueur $t+1$ se terminant dans l'état $S_i$ et générant $O^0, \dots, O^t$ :
$$\delta^t(S_i) = \max_{S^0, \dots, S^{t-1}} P(S^0, \dots, S^{t-1}, S^t = S_i, O^0, \dots, O^t)$$

1. **Initialisation** ($t = 0$, pour tout $i = 0 \dots N-1$) :
   $$\delta^0(S_i) = \pi_i \, P(O^0 \mid S_i)$$
2. **Récurrence** ($t = 1 \dots T-1$, pour tout $i = 0 \dots N-1$) :
   $$\delta^t(S_i) = P(O^t \mid S_i) \max_{j=0 \dots N-1} \Big[\delta^{t-1}(S_j)\, P(S_i \mid S_j)\Big]$$
   $$\text{bp}^t(S_i) = \arg\max_{j=0 \dots N-1} \Big[\delta^{t-1}(S_j)\, P(S_i \mid S_j)\Big]$$
   *(Le backpointer $\text{bp}^t(S_i)$ mémorise l'état précédent $S_j$ qui a permis d'atteindre le maximum.)*
3. **Terminaison** :
   - **Score Viterbi** (probabilité jointe $P(S^*, O)$ du meilleur chemin) :
     $$P^*(O) = \max_{j=0 \dots N-1} \delta^{T-1}(S_j)$$
   - **Backtracing (remontée du meilleur chemin)** :
     - Dernier état : $S_*^{T-1} = \arg\max_{j=0 \dots N-1} \delta^{T-1}(S_j)$
     - Puis pour $t = T-1, T-2, \dots, 1$ : $S_*^{t-1} = \text{bp}^t(S_*^t)$

> [!WARNING]
> **Erreur fréquente au Backtracing** : ne prenez **PAS** l'état qui maximise $\delta^t$ indépendamment à chaque colonne $t$ ! Le chemin optimal se reconstruit **uniquement en partant de la fin** ($t = T-1$) et en suivant les pointeurs $\text{bp}^t$ vers la gauche.

> 💡 **Méthode pratique « à la main » pour remplir le tableau Viterbi**  
> C'est **exactement la même méthode que Forward**, avec deux tout petits changements :
> - **Colonne $t = 0$** : identique à Forward ($\pi_i \times P(O^0 \mid y_i)$).
> - **Chaque colonne suivante $t \ge 1$** : pour chaque ligne $y_i$ :
>   1. Calcule $\delta^{t-1}(y_j) \times P(y_i \mid y_j)$ pour chaque état précédent $y_j$ de la colonne d'avant.
>   2. **Au lieu d'additionner**, garde uniquement **le plus grand (`max`)** et **écris dans la case d'où il vient** ($\text{bp}^t(y_i) = y_j$ gagnant).
>   3. Multiplie ce `max` par l'émission du jour $P(O^t \mid y_i)$.
> - **Conclusion (2 réponses à donner à l'exam !)** :
>   1. **Score Viterbi $P^*(O)$** : le **plus grand nombre** de la dernière colonne.
>   2. **Meilleure séquence d'états** : pars de la ligne gagnante de la dernière colonne et **remonte les $\text{bp}$ de droite à gauche** jusqu'à $t = 0$. *(Vérifie vite en multipliant directement les probas de ce chemin : tu dois retomber pile sur $P^*(O)$ !)*

#### B. Décodage a posteriori (*Posterior decoding*)

> 💡 **L'analogie du vote jour par jour**  
> Au lieu de chercher *la meilleure histoire complète* (Viterbi), on regarde **tout le film du début à la fin** et on vote séparément pour chaque jour $t$ : *« En tenant compte de tout le passé ($\alpha$) ET de tout le futur ($\beta$), quel était l'état le plus probable ce jour-là ? »*  
> Multiplier $\alpha^t(S_i) \times \beta^t(S_i)$, c'est simplement recoller le morceau de film « avant $t$ » avec le morceau de film « après $t$ » en passant par l'état $S_i$ !

On choisit indépendamment à chaque instant $t$ l'état le plus probable **sachant toute la séquence d'observations $O$** :
$$S_*^t = \arg\max_{i=0 \dots N-1} P(S^t = S_i \mid O)$$

**Démonstration fondamentale (exercice du cours, slide 34)** : Montrer que $P(S^t = S_i, O) = \alpha^t(S_i)\,\beta^t(S_i)$ :
$$\begin{aligned}
P(S^t = S_i, O) &= P(O^0, \dots, O^t, O^{t+1}, \dots, O^{T-1}, S^t = S_i) \\
&= P(O^{t+1}, \dots, O^{T-1} \mid O^0, \dots, O^t, S^t = S_i) \cdot P(O^0, \dots, O^t, S^t = S_i) \\
&\overset{\text{Markov}}{=} P(O^{t+1}, \dots, O^{T-1} \mid S^t = S_i) \cdot P(O^0, \dots, O^t, S^t = S_i) \\
&= \beta^t(S_i) \cdot \alpha^t(S_i)
\end{aligned}$$
*(Conditionnellement à $S^t$, le futur $(O^{t+1}, \dots, O^{T-1})$ est indépendant du passé $(O^0, \dots, O^t)$.)*

On en déduit la probabilité a posteriori :
$$P(S^t = S_i \mid O) = \frac{P(S^t = S_i, O)}{P(O)} = \frac{\alpha^t(S_i)\,\beta^t(S_i)}{\sum_{j=0}^{N-1} \alpha^t(S_j)\,\beta^t(S_j)}$$
Comme le dénominateur $P(O)$ ne dépend pas de $i$ :
$$S_*^t = \arg\max_{i=0 \dots N-1} \alpha^t(S_i)\,\beta^t(S_i)$$

#### C. Comparaison Viterbi vs Décodage a posteriori

> 💡 **Pourquoi ils ne sont pas toujours d'accord ? (L'analogie du voyage en train)**  
> - **Viterbi** choisit le **voyage complet** le plus plausible (un vrai itinéraire où tous les trains existent).
> - **Posterior** vote pour la ville la plus populaire le jour 1, puis séparément pour la ville la plus populaire le jour 2… Résultat : il peut choisir deux villes entre lesquelles **il n'y a aucun train** (une transition de probabilité $0$) !
- En général, **ils ne produisent pas la même séquence d'états**.
- **Viterbi** maximise le nombre de **séquences entièrement justes** (garantit un chemin valide de probabilité strictement positive si $P(O) > 0$).
- **Posterior decoding** maximise le nombre moyen d'**états individuels justes** (précision par pas de temps), mais peut produire une **séquence impossible** (de probabilité globale nulle, si une transition $S_*^{t-1} \to S_*^t$ est interdite dans $A$).
- Il n'y a pas de « meilleur » algorithme universel : le choix dépend de la métrique cible.

#### D. Comparaison Forward vs Viterbi : les Semi-anneaux (*Semi-rings*)

> 💡 **L'analogie de la même recette de cuisine avec deux ingrédients échangés**  
> Si tu compares le code de Forward et celui de Viterbi, c'est **exactement la même recette** ! Tu remplaces simplement l'opération « additionner ($+$) » par « prendre le plus grand ($\max$) ».  
> En maths, définir quel couple d'opérations joue le rôle de « plus » ($\oplus$) et de « fois » ($\otimes$) — avec leurs éléments neutres « zéro » et « un » — s'appelle choisir un **semi-anneau**.

Forward et Viterbi sont **le même algorithme abstrait** de programmation dynamique sur un treillis, instancié dans deux **semi-anneaux** différents :

| Composant du semi-anneau | Forward (**Réel**) | Viterbi (**Viterbi**) | **Log-Réel** (Forward en log) | **Log-Viterbi** (Tropical) |
| :--- | :---: | :---: | :---: | :---: |
| Support | $\mathbb{R}_+$ | $\mathbb{R}_+$ | $\mathbb{R} \cup \{-\infty\}$ | $\mathbb{R} \cup \{-\infty\}$ |
| Élément « zéro » ($\bar{0}$) | $0$ | $0$ | $-\infty$ | $-\infty$ |
| Élément « un » ($\bar{1}$) | $1$ | $1$ | $0$ | $0$ |
| Opération « plus » ($\oplus$) | $+$ | $\max$ | $\text{logsumexp}$ | $\max$ |
| Opération « fois » ($\otimes$) | $\times$ | $\times$ | $+$ | $+$ |

Autres semi-anneaux cités en cours : **Booléen** (savoir si le HMM peut générer $O$), **Comptage** (nombre de chemins valides), **$k$-best** ($k$ meilleures séquences), **Coût minimal / min-cost** (distance d'édition, Dijkstra).

---

### 4.3 Problème 3 : Apprentissage des paramètres

#### A. Rappel sur la vraisemblance (*Likelihood*) et MLE

> 💡 **L'analogie du bouton de réglage**  
> Tu lances une pièce peut-être truquée 5 fois et tu obtiens 3 Faces et 2 Piles. La **vraisemblance** $\mathcal{L}(p \mid X)$, c'est un score qui répond à la question : *« Si je tourne le bouton de réglage de la pièce sur la valeur $p$, à quel point mes 3 Faces sur 5 sont-elles probables ? »*  
> Le **Maximum de Vraisemblance (MLE)** consiste simplement à tourner le bouton jusqu'à l'endroit où ce score est le plus haut possible (ici $p = \frac{3}{5} = 0.6$).

Pour un modèle paramétrique $p(X \mid \theta)$ et des données observées $X = \{x_1, \dots, x_N\}$ :
- La **vraisemblance** est la probabilité des données vue comme une fonction des paramètres $\theta$ :
  $$\mathcal{L}(\theta \mid X) = p(X \mid \theta)$$
- **Attention** : $\mathcal{L}(\theta \mid X) \neq p(\theta \mid X)$ (qui est la probabilité *a posteriori* en inférence bayésienne).
- L'**estimateur du maximum de vraisemblance (MLE)** cherche $\hat{\theta} = \arg\max_\theta \mathcal{L}(\theta \mid X) = \arg\max_\theta \log \mathcal{L}(\theta \mid X)$ :
  - **Bernoulli** ($n_F$ faces sur $N$ lancers) : $\mathcal{L}(p \mid X) = p^{n_F}(1-p)^{N-n_F} \implies \hat{p} = \frac{n_F}{N}$.
  - **Gaussienne 1D** $\mathcal{N}(\mu, \sigma^2)$ : $\hat{\mu} = \frac{1}{N}\sum_{i=1}^N x_i$ et $\hat{\sigma}^2 = \frac{1}{N}\sum_{i=1}^N (x_i - \hat{\mu})^2$.

#### B. Apprentissage supervisé d'un HMM (par comptage — MLE)

> 💡 **Le rideau est ouvert !**  
> Ici, quelqu'un te donne des exemples où tu vois **à la fois** la météo et les activités (ou les mots et leurs tags grammaticaux). Plus besoin de deviner : il suffit de **compter sur ses doigts** et de faire des pourcentages !

On dispose d'un corpus de séquences étiquetées (observations **et** états cachés connus). Les estimateurs du maximum de vraisemblance sont les **fréquences empiriques** :
- **Probabilités initiales** :
  $$\hat{\pi}_i = \frac{\text{nb de séquences commençant par l'état } y_i}{\text{nb total de séquences}}$$
- **Probabilités de transition** :
  $$\hat{P}(y_j \mid y_i) = \frac{\text{nb de transitions } y_i \to y_j}{\text{nb total de transitions sortant de } y_i}$$
  *(Attention : un état en toute fin de séquence ne produit pas de transition sortante vers un état suivant, sauf si on ajoute un état `STOP`.)*
- **Probabilités d'émission** :
  $$\hat{P}(x_k \mid y_i) = \frac{\text{nb de fois où l'état } y_i \text{ émet } x_k}{\text{nb total d'occurrences de l'état } y_i}$$

#### C. Apprentissage non-supervisé : Algorithme EM et Baum-Welch

> 💡 **Le rideau reste fermé : le problème de l'œuf et de la poule !**  
> Maintenant tu ne vois **que** les activités (Tennis, Canapé…), jamais la météo — et en plus tu ne connais pas les probabilités $(A, B, \boldsymbol{\pi})$ !  
> Pour deviner les probabilités, il faudrait connaître la météo… et pour deviner la météo, il faudrait connaître les probabilités !  
> **Comment l'algorithme EM résout ça (la danse en 2 pas)** :
> 1. On choisit des règles **au hasard** pour démarrer.
> 2. **Étape E (deviner en douceur)** : avec nos règles actuelles, on attribue à chaque donnée des *pourcentages de responsabilité* (ex. « ce point appartient à 70 % au groupe 1 et à 30 % au groupe 2 » — c'est du *soft*, contrairement à *k-means* qui dit brutalement 100 % ou 0 %).
> 3. **Étape M (recalculer les règles)** : on met à jour nos probabilités/moyennes en comptant chaque point au prorata de son pourcentage.
> 4. On recommence ! À chaque tour, le modèle devient meilleur… **mais attention** : c'est comme grimper une montagne dans le brouillard en montant toujours : tu es sûr d'arriver en haut d'une **colline** (*maximum local*), mais pas forcément au sommet de l'Everest (*maximum global*), tout dépend d'où tu es parti !

On ne dispose que des séquences d'observations $O$ (les états cachés / labels sont **inconnus** $\implies$ données incomplètes). Maximiser directement $p(X \mid \theta)$ est analytiquement difficile à cause des variables latentes $Z$.

**Principe général de l'algorithme EM (Expectation–Maximization, Dempster et al., 1977)** :
On initialise $\theta^{(0)}$ aléatoirement, puis on alterne jusqu'à convergence :
1. **Étape E (*Expectation*)** : en fixant les paramètres courants $\theta^{(t)}$, calculer l'espérance des variables latentes $Z$ conditionnellement aux données observées (affectations souples / *soft*, appelées **responsabilités**).
2. **Étape M (*Maximization*)** : mettre à jour $\theta^{(t+1)}$ en maximisant l'espérance de la log-vraisemblance complète (les formules ressemblent au MLE supervisé, avec des **comptages/moyennes pondérés par les responsabilités**).

**Exemple du cours — Mélange de 2 Gaussiennes (GMM)** :  
Densité : $p(x) = \pi_1 \mathcal{N}(x \mid \mu_1, \sigma_1^2) + \pi_2 \mathcal{N}(x \mid \mu_2, \sigma_2^2)$ avec variable latente $Z_i \in \{1, 2\}$ :
- **E-step** (responsabilité de la gaussienne 1 pour le point $x_i$) :
  $$\gamma_{i1} = p(Z_i = 1 \mid x_i, \theta) = \frac{\pi_1 \mathcal{N}(x_i \mid \mu_1, \sigma_1^2)}{\pi_1 \mathcal{N}(x_i \mid \mu_1, \sigma_1^2) + \pi_2 \mathcal{N}(x_i \mid \mu_2, \sigma_2^2)}, \qquad \gamma_{i2} = 1 - \gamma_{i1}$$
- **M-step** (moyennes pondérées pour $k \in \{1, 2\}$) :
  $$\pi_k = \frac{1}{N}\sum_{i=1}^N \gamma_{ik}, \qquad \mu_k = \frac{\sum_{i=1}^N \gamma_{ik}\, x_i}{\sum_{i=1}^N \gamma_{ik}}, \qquad \sigma_k^2 = \frac{\sum_{i=1}^N \gamma_{ik}\, (x_i - \mu_k)^2}{\sum_{i=1}^N \gamma_{ik}}$$
*(Remarque : $k$-means correspond à un cas limite d'EM à décisions dures / **hard** où $\gamma_{ik} \in \{0, 1\}$.)*

**Cas des HMM — Algorithme de Baum-Welch** :  
C'est l'algorithme EM spécialisé aux HMM :
- **E-step** : exécuter **Forward-Backward** pour calculer les probabilités a posteriori d'état $\gamma_t(i) = P(S^t = y_i \mid O, \lambda)$ et de transition $\xi_t(i, j) = P(S^t = y_i, S^{t+1} = y_j \mid O, \lambda)$ (« fréquences *soft* »).
- **M-step** : ré-estimer $\pi, A, B$ en remplaçant les comptages exacts par ces espérances de comptage.

**Propriétés, avantages et limites d'EM / Baum-Welch (à connaître par cœur)** :
- **Convergence** : la vraisemblance $p(X \mid \theta)$ **augmente (ou reste égale) à chaque itération** (croissance monotone).
- **Avantages** : simple à implémenter, efficace pour les modèles à variables latentes.
- **Limites** :
  - **Sensible à l'initialisation** des paramètres ;
  - Converge vers un **maximum local** (pas de garantie de convergence vers l'optimum global).

---

## 5. Stabilité numérique : Domaine logarithmique et `logsumexp`

### 5.1 Pourquoi passer dans le domaine logarithmique ?

> 💡 **L'analogie du morceau de gâteau coupé 1000 fois (Underflow)**  
> Si tu coupes un gâteau en deux ($0.5$), puis encore en deux ($0.25$), puis encore en deux 1000 fois de suite, les miettes deviennent si microscopiques ($10^{-301}$) que l'ordinateur ne voit plus rien et arrondit tout à **`0.0`** : c'est l'**underflow**.  
> **Le super-pouvoir du `log`** : il transforme les **multiplications** qui rétrécissent tout en simples **additions** de nombres négatifs faciles à stocker ($\log(p \cdot q) = \log p + \log q$).  
> Et pour additionner deux probas quand on n'a que leurs logs, on utilise `logsumexp` — un « max tout doux » (*smooth maximum*) toujours légèrement au-dessus du plus grand nombre.

Pour une longue séquence (ex. $T = 1000$), multiplier des probabilités $\in [0, 1]$ provoque un **underflow** numérique (le résultat devient indistinguable de $0.0$ en virgule flottante).  
En passant aux log-probabilités ($\tilde{p} = \log p$) :
- **Produit $\to$ Somme** : $\log(p \cdot q) = \log p + \log q$
- **Somme $\to$ `logsumexp`** : pour $\mathbf{x} = (x_1, \dots, x_n) \in \mathbb{R}^n$,
  $$\text{logsumexp}(\mathbf{x}) = \log \sum_{i=1}^n \exp(x_i)$$
  Elle est parfois appelée **« smooth maximum »** car $\max(\mathbf{x}) \le \text{logsumexp}(\mathbf{x}) \le \max(\mathbf{x}) + \log(n)$.

### 5.2 Lien avec `log-softmax` et perte de log-vraisemblance négative (TD 1 Ex 3)
Pour un vecteur de logits $\mathbf{l} = (l_1, \dots, l_K)$ et $p_\theta(i \mid \mathbf{l}) = \text{softmax}(\mathbf{l})_i = \frac{\exp(l_i)}{\sum_{j=1}^K \exp(l_j)}$ :
$$-\log p_\theta(i \mid \mathbf{l}) = -\log\left(\frac{\exp(l_i)}{\sum_{j=1}^K \exp(l_j)}\right) = -l_i + \log\sum_{j=1}^K \exp(l_j) = -l_i + \text{logsumexp}(\mathbf{l})$$
**Interprétation** : minimiser cette perte revient à **augmenter le logit $l_i$ de la vraie classe** tout en **diminuant le smooth maximum** (donc les logits des autres classes). Si $l_i \gg l_{j \neq i}$, $\text{logsumexp}(\mathbf{l}) \approx l_i$ et la perte tend vers $0$.

### 5.3 Astuce anti-overflow (preuve classique à savoir refaire)

> 💡 **L'analogie des géants à mesurer (Overflow)**  
> Si tu essaies de calculer $\exp(9000)$, le nombre est tellement gigantesque que la calculatrice explose (`inf` : c'est l'**overflow**).  
> **L'astuce** : pour comparer trois géants qui mesurent `7000`, `8000` et `9000` m, tu retires la taille du plus grand (`9000`) à tout le monde ! Tu ne manipules plus que `-2000`, `-1000` et `0` : leurs exponentielles valent toutes au maximum `1` (zéro explosion !), et à la toute fin tu rajoutes simplement `9000`.

Si les valeurs de $\mathbf{l}$ sont grandes (ex. $[7000, 8000, 9000]$), $\exp(l_i)$ provoque un **overflow** (`inf`).  
**Propriété** : pour **tout** $a \in \mathbb{R}$,
$$\text{logsumexp}(\mathbf{l}) = a + \text{logsumexp}(\mathbf{l} - a)$$
**Démonstration** :
$$\begin{aligned}
a + \text{logsumexp}(\mathbf{l} - a)
&= \log(\exp(a)) + \log\left(\sum_j \exp(l_j - a)\right) \\
&= \log\left(\exp(a) \sum_j \exp(l_j)\exp(-a)\right) \\
&= \log\left(\sum_j \exp(l_j)\right) = \text{logsumexp}(\mathbf{l})
\end{aligned}$$
En choisissant $a = \max(\mathbf{l})$, tous les termes $l_j - a$ sont $\le 0$, donc $\exp(l_j - a) \in ]0, 1]$ : **plus aucun overflow**, et au moins un terme vaut $\exp(0) = 1$ (donc la somme est $\ge 1$, évitant aussi l'underflow global).

### 5.4 Algorithmes Forward et Viterbi dans le domaine logarithmique

Notons $\tilde{\alpha}^t(S_i) = \log \alpha^t(S_i)$ et $\tilde{\delta}^t(S_i) = \log \delta^t(S_i)$.

#### Log-Forward
1. **Initialisation** : $\tilde{\alpha}^0(S_i) = \log \pi_i + \log P(O^0 \mid S_i)$
2. **Récurrence** ($t = 1 \dots T-1$) :
   $$\tilde{\alpha}^t(S_i) = \log P(O^t \mid S_i) + \underset{j=0 \dots N-1}{\text{logsumexp}}\Big(\tilde{\alpha}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
3. **Terminaison** :
   $$\log P(O) = \underset{j=0 \dots N-1}{\text{logsumexp}}\Big(\tilde{\alpha}^{T-1}(S_j)\Big)$$

#### Log-Viterbi
1. **Initialisation** : $\tilde{\delta}^0(S_i) = \log \pi_i + \log P(O^0 \mid S_i)$
2. **Récurrence** ($t = 1 \dots T-1$) :
   $$\tilde{\delta}^t(S_i) = \log P(O^t \mid S_i) + \max_{j=0 \dots N-1}\Big(\tilde{\delta}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
   $$\text{bp}^t(S_i) = \arg\max_{j=0 \dots N-1}\Big(\tilde{\delta}^{t-1}(S_j) + \log P(S_i \mid S_j)\Big)$$
3. **Terminaison** : $\log P^*(O) = \max_{j} \tilde{\delta}^{T-1}(S_j)$ puis backtracing identique. *(Pas besoin de `logsumexp` pour Viterbi, car prendre le `log` ne change jamais qui est le plus grand !)*

---

## 6. Petits snippets Python utiles (vus en TD / Annales)

### Simulation d'une marche aléatoire 1D (Annale 2025)
```python
import random

def simuler_puce(depart=0, cible=5):
    pos = depart
    nb_sauts = 0
    while pos != cible:
        pos += random.choice([-1, 1])
        nb_sauts += 1
    return nb_sauts
```

### `logsumexp` numériquement stable (TD 1 Ex 3)
```python
import numpy as np

def logsumexp_stable(x):
    x = np.asarray(x, dtype=float)
    a = np.max(x)
    return a + np.log(np.sum(np.exp(x - a)))
```

---

## 7. Checklist « Jour de l'Examen » — Les 7 pièges à éviter

1. **Vérifier la convention des matrices $A$ et $B$** : est-ce $P(y_i \mid y_j)$ (somme des **colonnes** = 1, comme dans toutes les annales) ou $P(y_j \mid y_i)$ (somme des **lignes** = 1, comme en TD) ? Vérifiez toujours que la somme des colonnes ou des lignes vaut exactement `1`.
2. **Ne pas inverser les indices d'états et d'observations** : si l'énoncé impose $y_0 = \text{fume}$ et $y_1 = \text{ne fume pas}$, ou $x_0 = \text{Canapé}$ et $x_1 = \text{Tennis}$, respectez scrupuleusement cet ordre !
3. **Pour le dé biaisé / probabilités relatives** : « $P(6)$ est $k$ fois plus grande que chacune des 5 autres faces » $\implies 5p + kp = 1 \implies p = \frac{1}{5+k}$ (pour $k=5$, $p = 0.1$ et $P(6) = 0.5$).
4. **Ne pas confondre score Viterbi $P^*(O)$ et probabilité de séquence $P(O)$** :
   - **Forward** calcule $P(O) = \sum_S P(S, O)$ (somme sur tous les chemins).
   - **Viterbi** calcule $P^*(O) = \max_S P(S, O)$ (probabilité jointe du **meilleur** chemin uniquement). On a toujours $P^*(O) \le P(O)$.
5. **Toujours noter les backpointers $\text{bp}^t(S_i)$** dans le tableau de Viterbi et faire le **backtracing depuis la fin** ($t = T-1 \to 0$).
6. **Respecter les consignes d'arrondi** : si l'énoncé demande « donner $\boldsymbol{\pi}$ avec deux chiffres significatifs seulement » (Annale 2022–2023), utilisez cette valeur arrondie pour la suite (et vérifiez que la somme fait toujours $1$).
7. **Savoir relire un calcul rapidement** : une fois la séquence Viterbi $S^*$ trouvée, recalculez directement sa probabilité jointe $\pi_{S_*^0} P(O^0 \mid S_*^0) \prod_{t=1}^{T-1} P(S_*^t \mid S_*^{t-1}) P(O^t \mid S_*^t)$ : elle **doit** être égale au score Viterbi $P^*(O)$ !
