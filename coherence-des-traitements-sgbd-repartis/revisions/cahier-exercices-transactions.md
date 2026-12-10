# Cahier d'exercices — Cohérence des traitements & Transactions

> **Mode d'emploi :**
> - Ce cahier contient **6 exercices progressifs** qui couvrent **100 % des questions de TD1 et des annales 2023 & 2025** (anomalies, définitions, diagnostic & correction de transactions avec verrous, interblocage, construction d'ordonnancements, composition de transactions et SQL).
> - Travaille sur feuille blanche **sans regarder la fiche** (conditions d'examen : *documents non autorisés*).
> - Tous les **corrigés détaillés** sont regroupés dans la **Partie 2** en bas du fichier.

---

# PARTIE 1 — ÉNONCÉS

---

## Exercice 1 — Détection d'anomalies dans des exécutions concurrentes *(10 min — type TD1 Ex 1)*

On utilise les notations `Ri(X)` (lecture), `Wi(X)` (écriture), `Ci` (validation / Commit), `Ai` (annulation / Abort).
Pour chacune des 6 exécutions suivantes, indiquer **si elle produit une anomalie** et, si oui, **nommer précisément l'anomalie** et expliquer en une phrase pourquoi :

1. `R1(A) ; R2(A) ; W1(A) ; W2(A) ; C1 ; C2`
2. `R1(A) ; W1(A) ; R2(A) ; A1 ; C2`
3. `R1(A) ; R2(B) ; W2(B) ; W1(A) ; A2 ; C1`
4. `R1(A) ; W2(A) ; C2 ; R1(A) ; C1`
5. `R1(A) ; W1(A) ; C1 ; R2(A) ; W2(A) ; C2`
6. *(Virement de 50 € de `A` vers `B` par `T1`, pendant que `T2` calcule le patrimoine total `A + B`)* :
   `R1(A) ; W1(A) ; R2(A) ; R2(B) ; W1(B) ; C1 ; C2`

---

## Exercice 2 — Diagnostic : Transaction bien formée & à 2 phases *(15 min — type Annale 2023 Q1–Q2)*

Notations :
- `VP(x)` : acquérir un verrou d'accès partagé sur `x`
- `VX(x)` : acquérir un verrou d'accès exclusif sur `x`
- `UL(x)` : déverrouiller `x`
- `lire(x)`, `écrire(x)`

**Q1.** Sans regarder la fiche, rédiger les définitions exactes :
(i) d'une **transaction bien formée**,
(ii) d'une **transaction à deux phases**.

**Q2.** Pour chacune des 5 transactions ci-dessous, préciser :
- si elle est **bien formée** (oui / non + justification précise),
- si elle est **à deux phases** (oui / non + justification précise).

1. `T1 : VP(x) ; lire(x) ; VX(y) ; écrire(y) ; UL(x)`
2. `T2 : VX(x) ; lire(x) ; écrire(x) ; UL(x) ; VP(y) ; lire(y) ; UL(y)`
3. `T3 : VP(x) ; lire(x) ; VP(y) ; écrire(y) ; UL(x) ; UL(y)`
4. `T4 : VX(a) ; lire(a) ; VP(b) ; VX(c) ; lire(b) ; UL(b) ; écrire(a) ; UL(a) ; écrire(c) ; UL(c)`
5. `T5 : lire(a) ; VX(a) ; écrire(a) ; UL(a)`

---

## Exercice 3 — Corriger des transactions & Interblocage *(15 min — type Annale Déc. 2025 Q2 & TD1 Ex 4)*

Soient les 3 transactions suivantes :
- `T1 : VP(a) ; lire(a) ; UL(a) ; VX(b) ; écrire(b) ; UL(b)`
- `T2 : VP(b) ; lire(b) ; VP(c) ; écrire(c) ; UL(b) ; UL(c)`
- `T3 : écrire(c) ; VX(a) ; lire(a) ; écrire(a) ; UL(a)`

**Q1.** Ces 3 transactions sont-elles bien formées et à 2 phases ? Sinon, **modifiez-les** pour qu'elles soient **bien formées ET à 2 phases**, *sans changer l'ordre des lectures et des écritures* dans chacune des transactions.

**Q2.** Une fois vos modifications effectuées, est-on certain que tout ordonnancement légal qui se termine est cohérent (sérialisable) ? Pourquoi ?

**Q3.** Que peut-il tout de même se passer de problématique lors d'une exécution non séquentielle de `T1`, `T2` et `T3` corrigées ? **Donnez une trace d'exécution précise étape par étape** qui illustre ce phénomène.

---

## Exercice 4 — Construction d'ordonnancements *(15 min — type Annales 2023 & 2025 Q3)*

### Cas A (type examen standard)
On considère les transactions :
- `T1 : lire(a) ; lire(b) ; écrire(a) ; écrire(b)`
- `T2 : lire(b) ; lire(a) ; écrire(b)`

1. Donner un **ordonnancement non séquentiel sérialisable (cohérent)** et préciser à quel ordonnancement séquentiel il équivaut.
2. Donner un **ordonnancement non séquentiel non sérialisable (non cohérent)** et justifier pourquoi il n'est pas sérialisable à l'aide des conflits.

### Cas B (question piège de compréhension)
On considère maintenant :
- `T1 : lire(x) ; écrire(y)`
- `T2 : lire(y) ; écrire(x)`

1. Peut-on construire un ordonnancement non séquentiel **non sérialisable** ? Si oui, le donner.
2. Peut-on construire un ordonnancement non séquentiel **sérialisable (par conflit)** ? Justifier en 3 lignes.

---

## Exercice 5 — Composition de transactions & SQL *(15 min — type Annales Q1/Q4 & TD1 Ex 5–6)*

**Q1.** Dans un entrepôt, un développeur a déjà écrit deux transactions unitaires parfaitement bien formées et à 2 phases :

```text
Transaction RetirerStock(P : produit, Q : entier)
Début
    VX(P) ; lire(P) ; P := P - Q ; écrire(P) ; UL(P) ;
Fin

Transaction AjouterStock(P : produit, Q : entier)
Début
    VX(P) ; lire(P) ; P := P + Q ; écrire(P) ; UL(P) ;
Fin
```

Pour transférer `10` unités du dépôt `P1` vers le dépôt `P2`, il écrit une nouvelle transaction `DeplacerStock` qui appelle simplement `RetirerStock(P1, 10)` puis `AjouterStock(P2, 10)`.
1. **Expliquer formellement pourquoi il faut éviter d'écrire une nouvelle transaction à partir d'autres transactions.**
2. Montrer concrètement le problème en déroulant une exécution concurrente entre `DeplacerStock(P1, P2, 10)` et une transaction `Inventaire` bien formée et à 2 phases qui calcule le stock total `P1 + P2` :
   `Inventaire : VP(P1) ; lire(P1) ; VP(P2) ; lire(P2) ; UL(P1) ; UL(P2)`.

**Q2.** Sous un SGBD relationnel SQL (mode `READ COMMITTED` par défaut) :
- Les instructions `INSERT`, `UPDATE`, `DELETE` acquièrent automatiquement un verrou exclusif (`VX`) sur les lignes modifiées.
- Les instructions `COMMIT` et `ROLLBACK` libèrent tous les verrous acquis.
- L'instruction `SELECT` lit les données validées sans poser de verrou partagé durable.

Est-ce suffisant pour garantir que toute transaction SQL écrite par un programmeur est **bien formée et à 2 phases** ? Justifier.

---

## Exercice 6 — Mini Examen Blanc Transactions *(25 min chrono, sans notes !)*

On utilise les notations `VP(x)`, `VX(x)`, `UL(x)`, `lire(x)`, `écrire(x)`.

**Q1.** Rappeler pourquoi un système où toutes les transactions sont à 2 phases mais où l'une d'elles n'est pas bien formée ne garantit pas la cohérence de la base de données.

**Q2.** Soient les 4 transactions suivantes :
- `T1 : VX(x) ; lire(x) ; VX(y) ; écrire(x) ; UL(x) ; lire(y) ; écrire(y) ; UL(y)`
- `T2 : VP(x) ; lire(x) ; VX(z) ; UL(x) ; VX(y) ; écrire(z) ; écrire(y) ; UL(z) ; UL(y)`
- `T3 : VP(y) ; lire(y) ; VX(z) ; lire(z) ; écrire(y) ; UL(y) ; UL(z)`
- `T4 : VX(z) ; écrire(z) ; VP(x) ; lire(x) ; UL(z)`

1. Pour chacune de `T1, T2, T3, T4`, dire si elle est **bien formée** et si elle est **à 2 phases**, en justifiant chaque réponse.
2. Corriger celles qui ne le sont pas (sans modifier l'ordre des `lire` et `écrire`) pour que les 4 transactions soient bien formées et à 2 phases.

**Q3.** À partir des transactions ci-dessous (sans les verrous) :
- `T_A : lire(u) ; lire(v) ; écrire(u) ; lire(u) ; écrire(v)`
- `T_B : lire(v) ; lire(u) ; écrire(v)`

Donner :
1. Un ordonnancement **non séquentiel sérialisable (cohérent)**,
2. Un ordonnancement **non séquentiel non sérialisable (non cohérent)**, en exhibant le cycle de conflits.

---
---

# PARTIE 2 — CORRIGÉS DÉTAILLÉS

---

## Corrigé — Exercice 1

1. **`R1(A) ; R2(A) ; W1(A) ; W2(A) ; C1 ; C2`** -> ❌ **Anomalie : Perte de mise à jour.**
   `T1` et `T2` lisent la valeur initiale de `A`, puis `W2(A)` écrase la modification `W1(A)` de `T1`.
2. **`R1(A) ; W1(A) ; R2(A) ; A1 ; C2`** -> ❌ **Anomalie : Lecture impropre (lecture sale).**
   `T2` lit la valeur de `A` modifiée par `T1`, mais `T1` annule ensuite (`A1`) : `T2` valide sur la base d'une valeur qui n'a jamais existé.
3. **`R1(A) ; R2(B) ; W2(B) ; W1(A) ; A2 ; C1`** -> ✅ **Aucune anomalie.**
   `T1` ne manipule que `A` et `T2` ne manipule que `B` (objets disjoints, zéro conflit).
4. **`R1(A) ; W2(A) ; C2 ; R1(A) ; C1`** -> ❌ **Anomalie : Lecture non reproductible.**
   `T1` lit `A` deux fois et obtient deux valeurs différentes car `T2` a modifié et validé `A` entre les deux lectures de `T1`.
5. **`R1(A) ; W1(A) ; C1 ; R2(A) ; W2(A) ; C2`** -> ✅ **Aucune anomalie.**
   C'est carrément l'exécution **séquentielle** `T1` suivie de `T2` !
6. **`R1(A) ; W1(A) ; R2(A) ; R2(B) ; W1(B) ; C1 ; C2`** -> ❌ **Anomalie : Lecture impropre (lecture d'un état intermédiaire incohérent).**
   `T2` lit `A` *après* le débit de 50 € (`T1 → T2` sur `A`) mais lit `B` *avant* le crédit de 50 € (`T2 → T1` sur `B`) : il manque 50 € dans la somme calculée par `T2` (cycle `T1 ↔ T2`, non sérialisable !).

---

## Corrigé — Exercice 2

**Q1 — Définitions :**
- **(i) Transaction bien formée :** Une transaction $T$ est bien formée ssi : (1) avant de lire un objet `x`, elle détient au moins un verrou partagé sur `x` (`VP(x)` ou `VX(x)`) ; (2) avant d'écrire un objet `x`, elle détient un verrou exclusif `VX(x)` ; (3) aucun objet ne reste verrouillé par $T$ après la fin de $T$.
- **(ii) Transaction à deux phases :** Une transaction $T$ est à deux phases lorsqu'elle ne fait plus aucune demande de verrou (`VP` ou `VX`) dès qu'elle en a libéré un (`UL`) *(phase d'expansion suivie d'une phase de réduction)*.

**Q2 — Diagnostic des 5 transactions :**
1. **`T1`** :
   - Bien formée : ❌ **Non**, car `y` n'est pas déverrouillé à la fin (il manque `UL(y)`).
   - À 2 phases : ✅ **Oui**, toutes les demandes (`VP(x), VX(y)`) ont lieu avant `UL(x)`.
2. **`T2`** :
   - Bien formée : ✅ **Oui** (`x` lu/écrit sous `VX(x)`, `y` lu sous `VP(y)`, `x` et `y` déverrouillés à la fin).
   - À 2 phases : ❌ **Non**, car `VP(y)` est demandé **après** `UL(x)`.
3. **`T3`** :
   - Bien formée : ❌ **Non**, car `écrire(y)` est effectué avec seulement un verrou partagé `VP(y)` au lieu d'un verrou exclusif `VX(y)`.
   - À 2 phases : ✅ **Oui** (`VP(x), VP(y)` avant `UL(x), UL(y)`).
4. **`T4`** :
   - Bien formée : ✅ **Oui** (`a` lu et écrit sous `VX(a)` avant `UL(a)`, `b` lu sous `VP(b)` avant `UL(b)`, `c` écrit sous `VX(c)` avant `UL(c)`, tout est libéré à la fin).
   - À 2 phases : ✅ **Oui** ! Tous les verrous (`VX(a), VP(b), VX(c)`) sont acquis **avant** le premier déverrouillage `UL(b)`.
5. **`T5`** :
   - Bien formée : ❌ **Non**, car `lire(a)` est exécuté avant l'acquisition de tout verrou sur `a`.
   - À 2 phases : ✅ **Oui** (une seule acquisition `VX(a)` suivie de `UL(a)`).

---

## Corrigé — Exercice 3

**Q1 — Diagnostic et correction :**
- `T1` est bien formée, mais **pas à 2 phases** (`VX(b)` après `UL(a)`).
- `T2` est à 2 phases, mais **pas bien formée** (`VP(c)` au lieu de `VX(c)` pour `écrire(c)`).
- `T3` est à 2 phases, mais **pas bien formée** (`écrire(c)` sans `VX(c)` ni `UL(c)`).

**Transactions corrigées** *(ordre des `lire`/`écrire` strictement conservé)* :
- `T1 : VP(a) ; lire(a) ; VX(b) ; écrire(b) ; UL(a) ; UL(b)`
- `T2 : VP(b) ; lire(b) ; VX(c) ; écrire(c) ; UL(b) ; UL(c)`
- `T3 : VX(c) ; écrire(c) ; VX(a) ; lire(a) ; écrire(a) ; UL(c) ; UL(a)`

**Q2 — Cohérence :**
**Oui !** D'après le théorème du cours, puisque toutes les transactions sont **bien formées et à 2 phases**, tout ordonnancement légal qui va à son terme est garanti **équivalent à un ordonnancement séquentiel** (sérialisable / cohérent).

**Q3 — Risque en exécution non séquentielle : Interblocage (*deadlock*) !**
Exemple de trace menant à un interblocage circulaire :
1. `T1` exécute `VP(a) ; lire(a)` *(détient `VP` sur `a`)*.
2. `T2` exécute `VP(b) ; lire(b)` *(détient `VP` sur `b`)*.
3. `T3` exécute `VX(c) ; écrire(c)` *(détient `VX` sur `c`)*.
4. `T1` demande `VX(b)` -> **bloquée** (incompatible avec `VP(b)` détenu par `T2` : `T1` attend `T2`).
5. `T2` demande `VX(c)` -> **bloquée** (incompatible avec `VX(c)` détenu par `T3` : `T2` attend `T3`).
6. `T3` demande `VX(a)` -> **bloquée** (incompatible avec `VP(a)` détenu par `T1` : `T3` attend `T1`).
➡️ **Cycle d'attente `T1 → T2 → T3 → T1` : interblocage total !**

---

## Corrigé — Exercice 4

### Cas A
1. **Ordonnancement non séquentiel sérialisable** *(méthode de la frontière sur `T2 | T1`)* :
   - Frontière `T2 | T1` : `... écrire2(b) | lire1(a) ...` -> objets différents (`b` et `a`) = **pas de conflit** !
   - On les échange :
     > `lire2(b) ; lire2(a) ;` **`lire1(a) ; écrire2(b)`** `; lire1(b) ; écrire1(a) ; écrire1(b)`
   - Tous les conflits vont dans le sens **`T2 → T1`** -> sérialisable (équivalent à `T2 ; T1`).
2. **Ordonnancement non séquentiel non sérialisable** *(méthode du sandwich)* :
   - On coupe `T1` après `écrire1(a)` et on insère `T2` :
     > `lire1(a) ; lire1(b) ; écrire1(a) ;` **`lire2(b) ; lire2(a) ; écrire2(b)`** `; écrire1(b)`
   - Conflits : `écrire1(a)` avant `lire2(a)` donne **`T1 → T2`**, tandis que `écrire2(b)` (et `lire2(b)`) avant `écrire1(b)` donne **`T2 → T1`**.
   - **Cycle `T1 ↔ T2`** -> non sérialisable !

### Cas B
1. **Non séquentiel non sérialisable :**
   - `lire1(x) ; lire2(y) ; écrire2(x) ; écrire1(y)`
   - `lire1(x)` avant `écrire2(x)` $\implies$ `T1 → T2` ; `lire2(y)` avant `écrire1(y)` $\implies$ `T2 → T1` -> **cycle `T1 ↔ T2`** !
2. **Non séquentiel sérialisable (par conflit) : IMPOSSIBLE !**
   - Frontière `T1 | T2` : `écrire1(y)` et `lire2(y)` sont en **conflit** -> pour équivaloir à `T1 ; T2`, `écrire1(y)` (fin de `T1`) doit rester avant `lire2(y)` (début de `T2`) = **séquentiel**.
   - Frontière `T2 | T1` : `écrire2(x)` et `lire1(x)` sont en **conflit** -> pour équivaloir à `T2 ; T1`, `écrire2(x)` (fin de `T2`) doit rester avant `lire1(x)` (début de `T1`) = **séquentiel**.

---

## Corrigé — Exercice 5

**Q1 — Composition de transactions :**
1. **Explication formelle :**
   En déroulant `DeplacerStock(P1, P2, 10)`, on obtient :
   `VX(P1) ; lire(P1) ; P1 := P1 - 10 ; écrire(P1) ;` **`UL(P1) ; VX(P2)`** `; lire(P2) ; P2 := P2 + 10 ; écrire(P2) ; UL(P2)`.
   La transaction acquiert le verrou `VX(P2)` **après** avoir libéré le verrou `UL(P1)` : **elle n'est donc PLUS à deux phases (2PL) !** Par conséquent, le théorème de sérialisabilité ne s'applique plus et l'exécution concurrente peut devenir incohérente.
2. **Contre-exemple concret avec `Inventaire` (supposons au départ `P1 = 100` et `P2 = 100`, total réel = `200`) :**
   - `DeplacerStock` : `VX(P1) ; lire(P1)=100 ; écrire(P1)=90 ; UL(P1)` *(libère `P1` trop tôt !)*
   - `Inventaire` : `VP(P1) ; lire(P1)=90 ; VP(P2) ; lire(P2)=100 ; UL(P1) ; UL(P2)` -> calcule `90 + 100 =` **`190`** *(faux : 10 unités ont disparu !)*
   - `DeplacerStock` : `VX(P2) ; lire(P2)=100 ; écrire(P2)=110 ; UL(P2)`
   (`DeplacerStock → Inventaire` sur `P1`, et `Inventaire → DeplacerStock` sur `P2` : cycle !)

**Q2 — Verrouillage implicite SQL :**
- **À 2 phases :** **Oui**, car aucun verrou n'est relâché avant le `COMMIT` ou `ROLLBACK` final.
- **Bien formée :** **Non !** Puisqu'un `SELECT` ordinaire ne pose pas de verrou partagé (`VP`) durable en mode `READ COMMITTED`, une transaction qui lit des données avec `SELECT` ne vérifie pas la 1re condition d'une transaction bien formée (*« détenir au moins un verrou partagé avant de lire »*), ce qui expose aux lectures non reproductibles.

---

## Corrigé — Exercice 6 (Mini Examen Blanc)

**Q1.** D'après le théorème du cours, les **deux** propriétés (bien formée **ET** à 2 phases) sont nécessaires simultanément. Si une transaction est à 2 phases mais **pas bien formée** (par exemple elle lit ou écrit un objet `x` sans verrou approprié), elle peut accéder à `x` pendant qu'une autre transaction modifie `x`, ce qui autorise un ordonnancement légal contenant un cycle de conflits (donc non équivalent à un ordonnancement séquentiel -> incohérent).

**Q2.1 — Diagnostic de `T1, T2, T3, T4` :**
- **`T1`** : **Bien formée = OUI** (`x` et `y` lus/écrits sous `VX` avant leur `UL` respectif, tous libérés à la fin) ; **À 2 phases = OUI** (`VX(x), VX(y)` tous deux acquis avant le premier `UL(x)`). *(Rien à corriger sur `T1` !)*
- **`T2`** : **Bien formée = OUI** (`x` lu sous `VP(x)`, `z` et `y` écrits sous `VX`, tous libérés) ; **À 2 phases = NON** (`VX(y)` demandé **après** `UL(x)`).
- **`T3`** : **Bien formée = NON** (`écrire(y)` est fait sous un simple `VP(y)` au lieu de `VX(y)`) ; **À 2 phases = OUI** (`VP(y), VX(z)` avant `UL(y), UL(z)`).
- **`T4`** : **Bien formée = NON** (il manque `UL(x)` à la fin, `x` reste verrouillé !) ; **À 2 phases = OUI** (`VX(z), VP(x)` avant `UL(z)`).

**Q2.2 — Corrections de `T2, T3, T4` :**
- `T2 : VP(x) ; lire(x) ; VX(z) ; VX(y) ; écrire(z) ; écrire(y) ; UL(x) ; UL(z) ; UL(y)` *(on repousse `UL(x)` après `VX(y)`)*
- `T3 : VX(y) ; lire(y) ; VX(z) ; lire(z) ; écrire(y) ; UL(y) ; UL(z)` *(on remplace `VP(y)` par `VX(y)` ; et comme `z` n'est que lu, `VP(z)` ou `VX(z)` sont tous deux valides, garder `VX(z)` reste bien formé !)*
- `T4 : VX(z) ; écrire(z) ; VP(x) ; lire(x) ; UL(z) ; UL(x)` *(on ajoute `UL(x)` à la fin)*

**Q3 — Ordonnancements pour `T_A` et `T_B` :**
1. **Non séquentiel sérialisable** *(frontière `T_B | T_A` : `écrire_B(v)` et `lire_A(u)` portent sur des objets différents `v` et `u` -> pas de conflit, on les échange)* :
   > `lire_B(v) ; lire_B(u) ;` **`lire_A(u) ; écrire_B(v)`** `; lire_A(v) ; écrire_A(u) ; lire_A(u) ; écrire_A(v)`
   *(Équivalent à l'ordre séquentiel `T_B ; T_A`.)*
2. **Non séquentiel non sérialisable** *(sandwich : on coupe `T_A` après `écrire_A(u)` et on insère `T_B`)* :
   > `lire_A(u) ; lire_A(v) ; écrire_A(u) ;` **`lire_B(v) ; lire_B(u) ; écrire_B(v)`** `; lire_A(u) ; écrire_A(v)`
   - Conflit sur `u` : `écrire_A(u)` avant `lire_B(u)` $\implies$ **`T_A → T_B`**
   - Conflit sur `v` : `écrire_B(v)` (et `lire_B(v)`) avant `écrire_A(v)` $\implies$ **`T_B → T_A`**
   - **Cycle `T_A ↔ T_B`** -> non sérialisable !
