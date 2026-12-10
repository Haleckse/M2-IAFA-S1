# Fiche de révision complète — Cohérence des traitements & Transactions

> **Objectif examen** (M2 IAFA — *Cohérence des traitements et SGBD répartis*, **sans documents**).
> Cette fiche centralise **tout ce qu'il faut savoir** sur les transactions : ce qu'on a déjà travaillé ensemble (ACID, anomalies, sérialisabilité, astuces frontière/sandwich) **+ toute la suite** (verrous, transaction bien formée, 2 phases / 2PL, interblocage, composition de transactions et SQL), aligné mot pour mot sur le cours (`transactionsi.pdf`), le TD1, le TP1 et les annales **Janvier 2023** & **Décembre 2025**.

---

## 1. Contraintes d'intégrité & Concept de transaction

### 1.1 Pourquoi la cohérence d'une BD est-elle menacée ?
Quatre sources de problèmes menacent une base de données :
1. **Non-respect de la signification des données** -> géré par les **contraintes d'intégrité**.
2. **Partage des données entre plusieurs utilisateurs simultanés** -> géré par le **contrôle de concurrence**.
3. **Pannes matérielles ou logicielles** -> gérées par la **reprise après panne**.
4. **Accès non autorisés** -> gérés par le **contrôle des droits / sécurité**.

### 1.2 Les contraintes d'intégrité
- **Définition :** Prédicat (règle logique) qui doit être vérifié par les données à des instants déterminés.
- **État cohérent :** Une BD est dans un **état cohérent** si elle satisfait **toutes** les contraintes d'intégrité définies.
- **Classification :**
  - **Contraintes statiques** *(portent uniquement sur l'état courant)* : unicité de clé, contrainte de valeur (`0 ≤ note ≤ 20`), intra-relation, ensemble de tuples, inter-relations (clé étrangère).
  - **Contraintes dynamiques** *(comparent l'ancien état et le nouvel état)* : ex. *« un salaire ne peut qu'augmenter »*.
- **Moment de vérification :**
  - **Immédiate** : vérifiée dès l'opération.
  - **Différée** : vérifiée **à la fin de la transaction** (indispensable car *pendant* un virement entre `C1` et `C2`, la somme `C1 + C2 = K` est temporairement fausse entre le débit de `C1` et le crédit de `C2` !).

### 1.3 Qu'est-ce qu'une transaction ?
- **Action :** commande indivisible (atomique) exécutée pour le compte d'une transaction par le système. Exemples : `lire(x)` ou `écrire(x)`.
- **Transaction :** **séquence d'actions qui réalise une unité logique de traitement**, faisant passer la BD d'un **état cohérent** initial vers un nouvel **état cohérent** final *(en pouvant passer par des états temporairement incohérents pendant son exécution)*.
- Une transaction se termine toujours soit par :
  - **`Commit` (noté `C`)** : **validation** de toutes ses modifications.
  - **`Abort` / `Rollback` (noté `A`)** : **annulation** de toutes ses modifications.

---

## 2. Les 4 propriétés ACID

| Lettre | Propriété | Définition précise à connaître |
| :---: | :--- | :--- |
| **A** | **Atomicité** | *Tout ou rien.* Une transaction doit effectuer **toutes** ses mises à jour ou **aucune** (en cas d'échec, toutes les modifications engagées sont annulées). |
| **C** | **Cohérence** | La transaction doit faire passer la BD d'un **état cohérent** vers un autre **état cohérent**. |
| **I** | **Isolation** | Les résultats d'une transaction ne doivent être visibles aux autres transactions **qu'une fois la transaction validée** (pas d'interférences entre transactions concurrentes). |
| **D** | **Durabilité** | Dès qu'une transaction valide (`Commit`), le système garantit que ses modifications seront **conservées définitivement**, même en cas de panne juste après. |

> ⚠️ **Remarque importante du cours :**
> - La propriété de **Cohérence (C)** est du ressort de **l'utilisateur / programmeur** qui écrit le code de la transaction.
> - Un système (SGBD) est dit **transactionnel** lorsqu'il assure les 3 propriétés **A, I et D**.

---

## 3. Notations & Les 3 anomalies d'accès concurrents

### 3.1 Notations standards
- `Ri(X)` ou `lire(x)` : la transaction $T_i$ **lit** la valeur de l'objet `X`.
- `Wi(X)` ou `écrire(x)` : la transaction $T_i$ **écrit** la valeur de l'objet `X`.
- `Ci` : la transaction $T_i$ **valide** ses modifications.
- `Ai` : la transaction $T_i$ **annule** ses modifications.

### 3.2 Quand y a-t-il conflit ?
- **Objets différents** (`X` et `Y`) -> **JAMAIS de conflit**.
- **Lecture – Lecture** (`R1(X)` et `R2(X)`) -> **JAMAIS de conflit** (un objet peut toujours être partagé en lecture).
- **Conflit = même objet + 2 transactions différentes + au moins une écriture (`W`) !**

### 3.3 Les 3 anomalies classiques (à savoir identifier et nommer)

| Anomalie | Type de conflit | Motif typique dans une trace | Ce qui se passe concrètement |
| :--- | :---: | :--- | :--- |
| **1. Perte de mise à jour** | Écriture – Écriture | `R1(X) ; R2(X) ; W1(X) ; W2(X)` *(ou `W2 ; W1`)* | `T1` et `T2` lisent la même valeur initiale de `X` (ex : 100), calculent chacune de leur côté, et la 2e écriture **écrase** celle de la 1re ! |
| **2. Lecture impropre** *(ou lecture sale)* | Écriture – Lecture | **Cas A :** `W1(X) ; R2(X) ; ... ; A1`<br>**Cas B :** `W1(A) ; R2(A) ; R2(B) ; W1(B)` | **Cas A :** `T2` lit une valeur modifiée par `T1`, puis `T1` **annule (`A1`)** -> `T2` a lu une valeur fantôme.<br>**Cas B :** `T2` lit `A` et `B` au beau milieu d'un virement de `T1` (somme incohérente). |
| **3. Lecture non reproductible** | Lecture – Écriture | `R2(X) ; W1(X) ; R2(X)` | `T2` lit `X`, `T1` modifie `X` entre-temps, puis `T2` relit `X` et obtient une **valeur différente** dans la même transaction ! |

---

## 4. Sérialisabilité (Ordonnancement cohérent vs non cohérent)

🎯 **Tombe systématiquement à l'examen (Q3 de Janvier 2023 ET Q3 de Décembre 2025) !**

### 4.1 Définitions
- **Ordonnancement séquentiel (en série)** : toutes les actions d'une transaction s'exécutent d'un seul bloc avant le début de la suivante (`T1 ; T2` ou `T2 ; T1`). Toujours cohérent, mais aucun parallélisme.
- **Ordonnancement non séquentiel (entrelacé)** : les actions de `T1` et `T2` sont mélangées dans le temps, **tout en respectant l'ordre interne des actions de chaque transaction** *(règle des « 2 paquets de cartes »)*.
- **Ordonnancement sérialisable (cohérent)** : ordonnancement non séquentiel qui est **équivalent à un ordonnancement séquentiel** (produit le même état et les mêmes lectures que `T1 ; T2` ou `T2 ; T1`).

### 4.2 Comment vérifier si un ordonnancement est sérialisable : le graphe de précédence
1. Repère toutes les **paires d'actions en conflit** : même objet, transactions différentes ($T_i \neq T_j$), et **au moins une écriture** (`R-W`, `W-R` ou `W-W`).
2. Pour chaque paire en conflit, si l'action de $T_i$ passe **avant** celle de $T_j$, trace une flèche **`Ti → Tj`**.
3. Conclus :
   - ✅ **Aucun cycle** (toutes les flèches vont dans le même sens) $\iff$ **Sérialisable (cohérent)** !
   - ❌ **Un cycle** (ex : `T1 → T2` **et** `T2 → T1`) $\iff$ **Non sérialisable (non cohérent)** !

### 4.3 Les 2 astuces express (10 secondes le jour J, zéro erreur d'ordre interne !)

#### Astuce 1 — Construire un NON SÉQUENTIEL SÉRIALISABLE (méthode de la frontière)
1. Écris les deux ordres séquentiels avec une barre `|` à la frontière :
   - `T1 | T2` -> regarde `dernière(T1)` et `première(T2)`
   - `T2 | T1` -> regarde `dernière(T2)` et `première(T1)`
2. Choisis une frontière où ces **2 opérations voisines NE SONT PAS en conflit** (objets différents, ou deux lectures `lire` et `lire`).
3. **Échange uniquement ces 2 opérations voisines !**
   - *Exemple (Annales 2023 & 2025) :*
     - `T1 : lire1(z) ; lire1(y) ; écrire1(z) ; lire1(z) ; écrire1(y)`
     - `T2 : lire2(y) ; lire2(z) ; écrire2(y)`
     - Frontière `T2 | T1` : `...` **`écrire2(y) | lire1(z)`** `...` -> objets différents (`y` vs `z`) = **pas de conflit** !
     - On les échange :
       `lire2(y) ; lire2(z) ;` **`lire1(z) ; écrire2(y)`** `; lire1(y) ; écrire1(z) ; lire1(z) ; écrire1(y)`
     - -> Non séquentiel, ordre interne respecté à 100 %, et **sérialisable** (équivalent à `T2 ; T1`) !

> 📌 **Théorème :** Si **les deux** frontières `dernière(T1)|première(T2)` et `dernière(T2)|première(T1)` sont en conflit, alors il n'existe **aucun** ordonnancement non séquentiel sérialisable par conflit !

#### Astuce 2 — Construire un NON SÉQUENTIEL NON SÉRIALISABLE (méthode du sandwich)
1. Coupe `T1` en deux et **insère toute `T2` d'un seul bloc au milieu**, en choisissant l'endroit de la coupure pour qu'il y ait :
   - **avant `T2` (à gauche)** : au moins une opération de `T1` qui est **en conflit avec une opération de `T2`** *(crée `T1 → T2`)*,
   - **après `T2` (à droite)** : au moins une autre opération de `T1` qui est **en conflit avec une opération de `T2`** *(crée `T2 → T1`)*.
   - *Même exemple :* on coupe `T1` après `écrire1(z)` et on glisse toute `T2` :
     `lire1(z) ; lire1(y) ; écrire1(z) ;` **`[ lire2(y) ; lire2(z) ; écrire2(y) ]`** `; lire1(z) ; écrire1(y)`
2. Vérifie le cycle :
   - À gauche : `écrire1(z)` avant `lire2(z)` ➡️ **`T1 → T2`**
   - À droite : `écrire2(y)` avant `écrire1(y)` ➡️ **`T2 → T1`**
   - ➡️ **Cycle `T1 ↔ T2` = non sérialisable (non cohérent) !**

---

## 5. Verrouillage, Transaction bien formée & Transaction à 2 phases (2PL)

🎯 **Cœur de l'Exercice 1 des annales (Q1–Q2 de 2023 et Q2 de 2025) !**

Pour empêcher automatiquement les ordonnancements non sérialisables, le SGBD utilise des **verrous**.

### 5.1 Les 3 primitives de verrouillage
- **`VP(x)` ou `VS(x)`** *(Verrou Partagé / Shared)* : acquis pour **lire** `x`. D'autres transactions peuvent aussi prendre un `VP(x)`, mais **interdit tout `VX(x)`** par une autre transaction.
- **`VX(x)`** *(Verrou eXclusif)* : acquis pour **écrire** `x` (permet aussi de lire `x` !). **Interdit tout autre verrou (`VX` ou `VP`)** sur `x` par une autre transaction.
- **`UL(x)`** *(UnLock / Libérer)* : libère le verrou détenu sur `x`.

**Matrice de compatibilité entre deux transactions différentes ($T_i \neq T_j$) :**

| Verrou déjà posé par $T_i$ \ Demandé par $T_j$ | `VP(x)` / `VS(x)` | `VX(x)` |
| :--- | :---: | :---: |
| **`VP(x)` / `VS(x)`** | ✅ Compatible | ❌ Conflit (attente) |
| **`VX(x)`** | ❌ Conflit (attente) | ❌ Conflit (attente) |

*(Un ordonnancement qui respecte cette table de compatibilité entre transactions distinctes est appelé un **ordonnancement légal**.)*

---

### 5.2 Définition n°1 (À SAVOIR PAR CŒUR MOT POUR MOT !) : Transaction bien formée

> **Une transaction $T$ est dite *bien formée* si et seulement si elle respecte les 3 conditions suivantes :**
> 1. Avant de **lire** un objet `x`, $T$ doit avoir obtenu **au moins un verrou partagé** sur `x` *(c'est-à-dire `VP(x)` ou `VX(x)`)*.
> 2. Avant d'**écrire** un objet `x`, $T$ doit avoir obtenu un **verrou d'accès exclusif** sur `x` *(`VX(x)`)*.
> 3. **Aucun objet ne reste verrouillé** par $T$ après la fin de $T$ *(tout objet verrouillé doit être déverrouillé par `UL(x)` avant la fin de $T$)*.

**Exemples rapides pour repérer les pièges à l'examen :**
- `lire(x) ; VX(x) ; écrire(x) ; UL(x)` -> ❌ **PAS bien formée** : `lire(x)` est exécuté *avant* d'avoir verrouillé `x` !
- `VP(z) ; écrire(z) ; UL(z)` -> ❌ **PAS bien formée** : `écrire(z)` exige un verrou **exclusif `VX(z)`**, un `VP(z)` ne suffit pas !
- `VX(x) ; lire(x) ; écrire(x)` *(sans `UL(x)`)* -> ❌ **PAS bien formée** : `x` reste verrouillé à la fin !
- `VX(x) ; lire(x) ; écrire(x) ; UL(x)` -> ✅ **Bien formée** : `VX(x)` est plus fort que `VP(x)`, donc il autorise à la fois `lire(x)` et `écrire(x)`, et `UL(x)` libère `x` à la fin !

---

### 5.3 Définition n°2 (À SAVOIR PAR CŒUR MOT POUR MOT !) : Transaction à deux phases (2PL)

> **Une transaction est dite *à deux phases* (2PL — *Two-Phase Locking*) lorsqu'elle ne fait plus aucune demande de verrou (`VP` ou `VX`) dès qu'elle en a libéré un (`UL`).**
> Autrement dit, elle comporte successivement :
> 1. Une **phase d'expansion** (acquisition de verrous uniquement, aucune libération),
> 2. Puis une **phase de réduction** (libération des verrous acquis, aucune acquisition).

**Astuce visuelle instantanée (2 secondes chrono) :**
Souligne uniquement les opérations de verrous (`VP`, `VX`) et de déverrouillage (`UL`) de gauche à droite :
- Si tous les `VP`/`VX` sont à gauche et tous les `UL` sont à droite (`V ... V ... V ... UL ... UL ... UL`) ➡️ ✅ **À deux phases !**
- Dès que tu vois un `UL(...)` suivi plus loin par un `VP(...)` ou un `VX(...)` ➡️ ❌ **PAS à deux phases !**

**Exemples (tirés de l'annale Janvier 2023 Q2) :**
- `T1 : lire(x) ; VX(x) ; écrire(x) ; UL(x)`
  - Bien formée ? ❌ **Non** (`lire(x)` sans verrou préalable).
  - À 2 phases ? ✅ **Oui** (une seule acquisition `VX(x)` puis une seule libération `UL(x)`, aucun verrou demandé après `UL(x)`). *(Eh oui : une transaction peut être à 2 phases sans être bien formée, et inversement !)*
- `T2 : VX(x) ; lire(x) ; UL(x) ; VX(y) ; écrire(y) ; UL(y)`
  - Bien formée ? ✅ **Oui** (`x` lu sous `VX`, `y` écrit sous `VX`, tout est libéré à la fin).
  - À 2 phases ? ❌ **Non** (`VX(y)` est demandé **après** `UL(x)` !).
- `T3 : VX(x) ; VX(y) ; écrire(y) ; lire(x) ; écrire(x) ; UL(x) ; UL(y)`
  - Bien formée ? ✅ **Oui**.
  - À 2 phases ? ✅ **Oui** (expansion : `VX(x), VX(y)` ; réduction : `UL(x), UL(y)`).
- `T4 : VX(y) ; lire(y) ; VX(z) ; VX(x) ; écrire(z) ; UL(y) ; UL(z) ; écrire(x) ; UL(x)`
  - Bien formée ? ✅ **Oui** (`y` lu avant `UL(y)`, `z` écrit sous `VX(z)` avant `UL(z)`, `x` écrit sous `VX(x)` avant `UL(x)`, tout est libéré).
  - À 2 phases ? ✅ **Oui** ! Tous les verrous (`VX(y), VX(z), VX(x)`) sont acquis **avant** le tout premier `UL(y)`. Faire `écrire(x)` entre `UL(z)` et `UL(x)` est tout à fait autorisé tant qu'on a toujours `VX(x)` et qu'on ne redemande aucun nouveau verrou !

---

### 5.4 Méthode mécanique pour CORRIGER une transaction (type Décembre 2025 Q2.1)
Si l'énoncé te demande : *« Modifiez-les pour qu'elles soient bien formées et à 2 phases, sans changer l'ordre des lectures et des écritures »* :
1. Pour chaque objet que la transaction ne fait **que lire** -> mets **`VP(objet)`** avant sa lecture.
2. Pour chaque objet que la transaction **écrit** *(même si elle le lit d'abord)* -> mets **`VX(objet)`** dès le départ (avant sa 1re lecture ou écriture).
3. Déplace **tous les `UL(...)` tout à la fin** de la transaction (après la dernière lecture/écriture et après tous les `VP`/`VX`) !

*Exemple (Décembre 2025 Q2.1) :*
- Avant : `T2 : VP(y) ; lire(y) ; VP(z) ; écrire(z) ; UL(y) ; UL(z)` *(mal formée à cause de `VP(z)` avant `écrire(z)`)*
- Corrigée : `T2 : VP(y) ; lire(y) ;` **`VX(z)`** `; écrire(z) ; UL(y) ; UL(z)` -> bien formée **et** à 2 phases !

---

### 5.5 Théorème fondamental de cohérence (slide 6 du cours)
- **Sens direct :** Si dans un ordonnancement **toutes** les transactions sont **bien formées ET à 2 phases**, alors tout ordonnancement légal est **équivalent à un ordonnancement séquentiel** *(donc sérialisable / cohérent)*.
- **Réciproque :** Si une transaction $T$ n'est **pas** bien formée ou n'est **pas** à 2 phases, alors il existe une transaction $T'$ formant avec $T$ un ordonnancement légal qui **n'est équivalent à aucun ordonnancement séquentiel** *(incohérent)*.

---

## 6. Les 3 questions classiques de réflexion à l'examen

### 6.1 Question piège n°1 : L'interblocage (*deadlock*)
*« Après avoir rendu T1, T2, T3 bien formées et à 2 phases, que peut-il se passer lors d'une exécution non séquentielle ? »* *(TD1 Ex 4 & Annale Déc. 2025 Q2.2)*

> **Réponse à rédiger :** Il peut se produire un **interblocage (*deadlock*)** !
> En effet, le verrouillage à 2 phases garantit la **sérialisabilité (cohérence)**, mais **ne garantit pas l'absence d'interblocage**.

**Savoir donner la trace concrète d'interblocage** *(ex : sur `T1` qui utilise `x` puis `y`, `T2` qui utilise `y` puis `z`, `T3` qui utilise `z` puis `x`)* :
1. `T1` exécute `VP(x)` *(ou `VX(x)`)* et `lire(x)`.
2. `T2` exécute `VP(y)` *(ou `VX(y)`)* et `lire(y)`.
3. `T3` exécute `VX(z)` et `écrire(z)`.
4. `T1` demande `VX(y)` -> **bloquée en attente de `T2`** *(qui détient un verrou sur `y`)*.
5. `T2` demande `VX(z)` -> **bloquée en attente de `T3`** *(qui détient `VX(z)`)*.
6. `T3` demande `VX(x)` -> **bloquée en attente de `T1`** *(qui détient un verrou sur `x`)*.
➡️ **Attente circulaire (`T1 → T2 → T3 → T1`) = interblocage !** Aucune transaction ne peut plus avancer ni atteindre ses `UL(...)` (le SGBD devra détecter le cycle dans le graphe d'attente et annuler l'une des transactions en victime).

---

### 6.2 Question piège n°2 : Pourquoi éviter d'écrire une transaction à partir d'autres transactions ?
*(Tombée mot pour mot en **Janvier 2023 Q4**, en **Décembre 2025 Q1**, et dans le **TD1 Ex 5** !)*

> **Réponse type complète (100 % des points) :**
> Même si deux transactions élémentaires $T_A$ et $T_B$ sont chacune **bien formées et à deux phases**, le fait d'écrire une nouvelle transaction $T$ en appelant successivement $T_A$ puis $T_B$ **fait perdre la propriété « à deux phases (2PL) »** à la transaction globale $T$ !
>
> **Justification avec un exemple (virement bancaire `Transfert = Débit(X) + Crédit(Y)`) :**
> - `Débit(X)` fait : `VX(X) ; lire(X) ; X := X - M ; écrire(X) ;` **`UL(X)`**
> - `Crédit(Y)` fait : **`VX(Y)`** `; lire(Y) ; Y := Y + M ; écrire(Y) ; UL(Y)`
> - En les enchaînant, `Transfert` exécute **`UL(X)` avant `VX(Y)`** : elle demande un nouveau verrou après en avoir libéré un -> **elle n'est plus à 2 phases !**
> - **Conséquence :** l'exécution globale n'est **plus garantie sérialisable** (une autre transaction concurrente peut lire `X` et `Y` juste entre `UL(X)` et `VX(Y)`, voyant l'argent déjà retiré de `X` mais pas encore ajouté à `Y` -> **état incohérent / lecture impropre**). *(De plus, si chaque sous-transaction faisait son propre `Commit`, on perdrait aussi l'**atomicité** globale en cas de panne entre les deux.)*

---

### 6.3 Question piège n°3 : Verrouillage implicite en SQL (TD1 Ex 6 & TP1 Oracle)
*« En SQL, `UPDATE`, `DELETE`, `INSERT` posent un verrou exclusif sur les objets accédés, et `COMMIT`/`ROLLBACK` libèrent tous les verrous à la fin. Est-ce suffisant pour avoir des transactions bien formées et à 2 phases ? »*

- **À 2 phases ?** **Oui**, car tous les verrous ne sont libérés qu'au `COMMIT`/`ROLLBACK` tout à la fin (aucun verrou n'est jamais demandé après une libération — c'est même du *2PL strict*).
- **Bien formées ?** **NON, ce n'est pas suffisant !** Car par défaut (en niveau d'isolation `READ COMMITTED`, défaut sous Oracle), une lecture **`SELECT` ne pose PAS de verrou partagé** sur les objets lus ! Une transaction qui lit avec `SELECT` n'est donc pas bien formée au sens des verrous (risque de lecture non reproductible entre deux `SELECT`). Pour l'éviter, il faut soit verrouiller explicitement (`SELECT ... FOR UPDATE`), soit passer la transaction en mode `SET TRANSACTION ISOLATION LEVEL SERIALIZABLE` (ou `READ ONLY`).

---

## 7. Mémo « Par cœur » (à relire 5 min avant d'entrer en salle)

1. **Transaction bien formée (3 points obligatoires) :**
   - Avant `lire(x)` -> détenir au moins `VP(x)` (donc `VP(x)` ou `VX(x)`).
   - Avant `écrire(x)` -> détenir `VX(x)`.
   - À la fin de $T$ -> plus aucun objet verrouillé (tous libérés par `UL`).
2. **Transaction à 2 phases (2PL) :**
   - Plus aucune demande de verrou (`VP`/`VX`) dès qu'un verrou a été libéré (`UL`) *(phase d'expansion puis phase de réduction)*.
3. **Théorème :** Bien formées + 2PL $\implies$ tout ordonnancement légal est sérialisable. **Mais attention : un interblocage (*deadlock*) reste possible !**
4. **Éviter de composer des transactions :** `T1` fait `UL` avant que `T2` ne fasse `VX` $\implies$ perte du **2PL** $\implies$ perte de cohérence/sérialisabilité.
5. **Construire les 2 ordonnancements en Q3 :**
   - **Non séquentiel sérialisable** = méthode de la **frontière** (échanger 2 voisins sans conflit entre `T1 | T2` ou `T2 | T1`).
   - **Non séquentiel non sérialisable** = méthode du **sandwich** (couper `T1` en deux et glisser toute `T2` au milieu, avec au moins une opération de `T1` en conflit avec `T2` avant le bloc et une autre après -> cycle `T1 ↔ T2`).
