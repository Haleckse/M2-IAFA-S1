# Fiche Express « Veille d'Examen » — Transactions & BDR

> **À relire en 5 minutes juste avant d'entrer en salle** *(examen 2 h, **documents non autorisés**, programme : **Transactions + BDR uniquement**)*.
> Regroupe toutes les définitions par cœur, les méthodes chrono et **tous les pièges à éviter**.

---

# PARTIE 1 — TRANSACTIONS (Exercice 1)

## 1. Les 3 définitions à savoir par cœur (mot pour mot)

1. **Transaction bien formée :** une transaction $T$ est bien formée ssi :
   - Avant de **lire** un objet `x`, $T$ détient **au moins un verrou partagé** sur `x` (`VP(x)` ou `VX(x)`).
   - Avant d'**écrire** un objet `x`, $T$ détient un **verrou exclusif** sur `x` (`VX(x)`).
   - **Aucun objet ne reste verrouillé** par $T$ après la fin de $T$ (tout verrou est libéré par `UL`).

2. **Transaction à deux phases (2PL) :**
   - $T$ ne fait **plus aucune demande de verrou** (`VP` ou `VX`) **dès qu'elle en a libéré un** (`UL`).
   - *(Phase d'expansion : uniquement des `VP`/`VX`, puis phase de réduction : uniquement des `UL`.)*

3. **Ordonnancement légal** *(entre deux transactions distinctes $T_1 \neq T_2$)* :
   - Si $T_1$ détient `VP(x)` : $T_2$ peut prendre `VP(x)`, mais **pas `VX(x)`** avant `UL1(x)`.
   - Si $T_1$ détient `VX(x)` : $T_2$ ne peut prendre **aucun verrou** (`VP` ou `VX`) avant `UL1(x)`.

## 2. Théorème + Interblocage (*deadlock*)
- **Théorème :** Si **toutes** les transactions sont **bien formées ET à 2 phases**, alors tout ordonnancement légal est **sérialisable (cohérent)**.
- **⚠️ Piège (Q2.2) :** Bien formées + 2PL garantit la **cohérence**, **MAIS PAS l'absence d'interblocage** !
  - *Modèle de justification en 3 lignes :* `T1` prend un verrou sur `x`, `T2` sur `y`, `T3` sur `z` ; puis `T1` demande `VX(y)` *(attend `T2`)*, `T2` demande `VX(z)` *(attend `T3`)*, `T3` demande `VX(x)` *(attend `T1`)* ➡️ **cycle d'attente `T1 → T2 → T3 → T1` (interblocage)**.

## 3. Question classique : Pourquoi éviter d'écrire une transaction à partir d'autres transactions ?
> On **perd la propriété à deux phases (2PL)**, et donc la garantie de sérialisabilité (cohérence).
> En enchaînant deux transactions 2PL, on obtient : *expansion → réduction → expansion → réduction*.
> *Mini-exemple :* `Transfert = Débit(X) + Crédit(Y)` donne `VX(X) ; ... ; UL(X) ; VX(Y) ; ... ; UL(Y)`. Comme `VX(Y)` a lieu après `UL(X)`, une autre transaction peut lire `X` et `Y` dans un état incohérent entre les deux.

## 4. Les 3 anomalies d'accès concurrents
- **Perte de mise à jour** (`W-W`) : `R1(X) ; R2(X) ; W1(X) ; W2(X)` *(une écriture écrase l'autre)*.
- **Lecture impropre / sale** (`W-R`) : `W1(X) ; R2(X) ; ... ; A1` *(ou lecture d'un état intermédiaire d'un virement)*.
- **Lecture non reproductible** (`R-W`) : `R2(X) ; W1(X) ; R2(X)` *(deux valeurs différentes pour `X` dans `T2`)*.

## 5. Les 2 astuces chrono pour construire les ordonnancements (Q3)
- **Règle absolue (2 paquets de cartes) :** ne **jamais** changer l'ordre interne des opérations de `T1` ni de `T2`.
- **Conflit :** 2 transactions différentes + même objet + au moins un `écrire` (`R-W`, `W-R`, `W-W`).
- **Astuce 1 — Non séquentiel SÉRIALISABLE (Frontière) :**
  1. Regarde les 2 frontières `dernière(T1) | première(T2)` et `dernière(T2) | première(T1)`.
  2. Choisis celle où les **2 voisins NE SONT PAS en conflit** et **échange juste ces 2 opérations**.
  *(Si les 2 frontières sont en conflit : aucun non séquentiel conflict-sérialisable n'existe.)*
- **Astuce 2 — Non séquentiel NON SÉRIALISABLE (Sandwich) :**
  1. Coupe `T1` en deux et glisse **toute `T2` d'un bloc au milieu**, de sorte qu'il y ait **avant `T2`** au moins 1 op de `T1` en conflit avec `T2` (`T1 → T2`) et **après `T2`** au moins 1 op de `T1` en conflit avec `T2` (`T2 → T1`).
  2. **Cite explicitement les 2 paires en conflit** qui créent le cycle `T1 ↔ T2`.

## 6. Check-list anti-étourderie (Transactions)
- [ ] Scanne **chaque `écrire(x)`** un par un : y a-t-il bien **`VX(x)`** devant (et **jamais** `VP(x)`) ?
- [ ] Chaque verrou acquis a-t-il bien son **`UL(x)`** à la fin ?
- [ ] Pour corriger une transaction sans changer l'ordre des `lire`/`écrire` : `VP` devant les objets uniquement lus, `VX` devant les objets écrits (ou lus+écrits), tous les `UL` à la fin.
- [ ] En Q3, relis uniquement les ops de `T1` puis uniquement celles de `T2` pour vérifier zéro faute de frappe (`lire` vs `écrire`).

---

# PARTIE 2 — BASES DE DONNÉES RÉPARTIES (Exercice 3)

## 1. Architecture & Schémas (en 3 lignes)
- **SG (Schéma Global)** : **1 seul**, décrit toutes les tables de la BDR sans parler de sites *(indépendance physique)*.
- **SE (Schéma Externe Global)** : **1 par application**, sous-ensemble du SG adapté aux droits/besoins d'un métier *(indépendance logique)*.
- **SP (Schéma de Placement)** : règles de fragmentation, réplication et placement sur les sites.

## 2. Arbre global & Arbre canonique (Q1)
1. **Arbre global :** tables en bas *(penser à la table « pont » si 2 tables n'ont aucune clé commune !)* → filtres **`σ`** juste au-dessus de leur table *(vérifier qu'on n'oublie aucun filtre de la phrase !)* → jointures **`⋈`** sur les clés communes → **`Π`** tout en haut.
2. **Reconstruction des fragments (ordre INVERSE de l'énoncé !) :**
   - Horizontale directe (`σ`) ou indirecte (`semiJointure`) ➡️ **`∪`**
   - Verticale (`Π`) ➡️ **`⋈_{clé}`**
   - **Mixte `σ(Π(...))` + fragment vertical séparé** *(⚠️ vérifie toujours la **toute dernière ligne** de chaque site pour ne pas rater le 3e fragment vertical caché !)* :
     - Défaire `σ` d'abord avec **`∪`** entre les fragments qui ont **exactement les mêmes colonnes**,
     - Puis défaire `Π` avec **`⋈_{clé}`** avec le fragment vertical restant.

## 3. Descente des `σ` et `Π` + Les 4 simplifications (Q2)
1. **Règles de descente :**
   - Toujours **`σ` en bas, puis `Π` juste au-dessus** !
   - Un `σ` ne descend sur un fragment vertical **que s'il possède la colonne testée**.
   - **⚠️ Piège fréquent :** dans chaque **`Π` intermédiaire**, garde **TOUJOURS la clé de jointure** nécessaire plus haut *(ex : `Π_{id_cours, intitule, capacite_max}`, jamais jeter `id_cours` avant `⋈_{id_cours}` !)*

2. **Les 4 simplifications (toujours citer la règle sur la copie !) :**

| Règle | Quand elle s'applique | Ce qu'on supprime | ⚠️ Piège à ne JAMAIS faire |
| :---: | :--- | :--- | :--- |
| **R1** *(Horiz.)* | `σ` **contredit** le prédicat du fragment *(ex : `'Cardio'` sur `'Yoga'`)* | Toute la branche + **`∪`** | — |
| **R2** *(Horiz.)* | `σ` est **déjà garanti** par le fragment *(ex : `'Bordeaux'` sur `'Bordeaux'`)* | **Uniquement le `σ`** *(on garde le fragment et `Π` !)* | ❌ Ne PAS faire R2 si `σ` est plus précis que le fragment *(ex : `'Cardio'` sur `≠ 'Yoga'` ➡️ **GARDER `σ`** !)* |
| **R3** *(Vert.)* | Fragment vertical ne porte **aucun `σ`** et **uniquement `Π_{clé_primaire}`** | Ce fragment + **`⋈_{clé}`** | ❌ **Test en 1 seconde :** R3 s'applique **UNIQUEMENT sous un `⋈` vertical** qui recolle 2 morceaux d'une **MÊME** table ! **JAMAIS sous un `∪`** *(jamais sur `InscrireB`, `TravaillerT`, `BilletsT` ; R3 ne supprime jamais le dernier fragment d'une table !)* |
| **Effet domino** *(Horiz. indir.)* | **R1** a éliminé `X`, et l'énoncé définit `Y = semiJointure(Table, X, clé)`, et l'arbre joint sur **cette même `clé`** | `Y` + son **`∪`** | ❌ Ne **pas** l'appeler « R4 » sur la copie ! Écrire : *« Distributivité de `⋈` sur `∪` + semi-jointure disjointe (`Y ⋈ X_autre = ∅`) »*.<br>❌ **Jamais** de domino après R3 ! |

3. **Finir Q2 au propre :** après ton arbre avec les « patates » (R1, R2, R3, domino), **redessine l'arbre simplifié final nettoyé** !

## 4. Plans d'exécution répartis & Critères de comparaison (Q3 & Q4)

### Qui fait quoi ? (Tableau réflexe anti-confusion !)

| Plan | Nb de transferts | **Site Distant** | **Site Émetteur** |
| :--- | :---: | :--- | :--- |
| **Plan 1 : Jointure directe (`⋈`)** | **1 flèche**<br>`Distant → Émetteur` | Filtre (`σ`) puis projette (`Π`) et **envoie** *(aucune jointure !)* | Reçoit, fait la **jointure `⋈`** *(+ `Π` finale)* et **affiche** |
| **Plan 2 : Semi-jointure (`⋉`)** | **2 flèches**<br>`Émetteur → Distant → Émetteur` | Reçoit les clés, filtre (`σ`) + projette (`Π`), fait la **semi-jointure `⋉`**, et renvoie uniquement ce qui matche | Envoie **uniquement ses clés `Π_{clé}`** → reçoit le retour → fait la **jointure finale `⋈`** *(pour récupérer ses colonnes locales comme `nom` !)* et **affiche** |

### Structure (tableau 2 colonnes `Site Émetteur | Site Distant` + flèche du temps `↓`)
- Toujours filtrer et projeter en local **en 2 lignes séparées (`σ` D'ABORD, `Π` ENSUITE)** — **jamais** `⋈` ou `⋉` avant d'avoir filtré avec `σ` !
- **Ordre dans `semiJointure(A, B, A.clé = B.clé)` :** garde **les colonnes du 1er paramètre `A`** -> mets toujours la **table distante filtrée/projetée en 1er** (`semiJointure(table_distante, clés_reçues, ...)`).
- **Plan 2 étape par étape :**
  1. **Émetteur :** `R1 = Π(TableLocale, {clé})` *(ne jamais envoyer `nom` en aller-retour !)* → `Envoyer R1 à Distant`.
  2. **Distant :** `Recevoir R1` ; `R2 = σ(TableDistante, cond)` ; `R3 = Π(R2, {clé, cols_utiles})` ; `R4 = semiJointure(R3, R1, R3.clé = R1.clé)` → `Envoyer R4 à Émetteur`.
  3. **Émetteur :** `Recevoir R4` ; **`R5 = ⋈(R4, TableLocale, R4.clé = TableLocale.clé)`** *(ne PAS oublier cette jointure finale avant d'afficher !)* ; `R6 = Π(R5, {cols_SELECT})` ; `Affichage(R6)`.

### Critères de comparaison & Réponse type pour Q4 *(modèle prêt à rédiger !)*

**Les 4 critères à citer et justifier :**
1. **Le volume total de données transférées sur le réseau** *(coût de communication = critère dominant en BDR)* :
   - Se mesure en **nombre de tuples transférés × taille d'un tuple** *(nombre d'attributs / octets)*.
   - **Coût Plan 1 (`⋈` directe)** $= \text{taille}(\text{TableDistante filtrée})$ *(1 transfert : tous les tuples distants qui passent le `σ` local)*.
   - **Coût Plan 2 (`⋉` semi-jointure)** $= \text{taille}(\Pi_{\text{clé}}(\text{TableLocale})) + \text{taille}(\text{TableDistante filtrée} \ltimes \text{clés})$ *(aller + retour)*.
2. **La cardinalité (taille) des fragments** : nombre de tuples sur le site émetteur (`TableLocale`) vs sur le site distant (`TableDistante`), et **largeur des tuples** *(nb de colonnes/octets renvoyés par le site distant vs une simple clé)*.
3. **La sélectivité des restrictions (`σ`) et de la jointure (`⋈`)** :
   - Quelle proportion de `TableDistante` survit au filtre local `σ` *(ex : `salaire > 3000`)* ?
   - Quelle proportion de ces tuples distants matche réellement avec les clés du site émetteur ?
4. **Le nombre de messages (latence réseau) et le coût de traitement local (CPU / E/S)** :
   - Plan 1 : **1 seul message** réseau et 1 seule jointure.
   - Plan 2 : **2 messages** (aller-retour = plus de latence) + un calcul supplémentaire de projection et de semi-jointure sur le site distant.

**Dans quel cas chacun des deux plans est-il préférable ?**
- **✅ Plan 1 (Jointure directe `⋈`) est préférable si :**
  - Le résultat filtré sur le site distant est **déjà très petit** *(ex : très peu d'employés en France ont `salaire > 3000`, alors que la table locale est grande)* -> 1 seul petit transfert suffit, envoyer toutes les clés locales à l'aller coûterait beaucoup plus cher !
  - **OU** si la jointure est **peu sélective** *(presque tous les tuples distants matchent)* -> la semi-jointure ne réduit presque rien au retour et fait payer un aller inutile.
- **✅ Plan 2 (Semi-jointure `⋉`) est préférable si :**
  - La table distante filtrée reste **très volumineuse** *(beaucoup de lignes et/ou tuples « larges » avec plein de colonnes à afficher)*,
  - Les clés du site émetteur sont **peu nombreuses** *(et sans doublons après `Π_{clé}`)*,
  - Et la jointure est **très sélective** *(peu de tuples distants matchent réellement -> le retour est minuscule et compense largement l'aller)*.
  - *Condition mathématique de gain :* $\text{Coût}(\text{aller clés}) + \text{Coût}(\text{retour réduit}) < \text{Coût}(\text{envoi direct})$.

### Check-list anti-étourderie (Plans d'exécution)
- [ ] Vérifier les **noms exacts des villes/sites** de l'énoncé en haut des 2 colonnes.
- [ ] Pour **chaque `σ` et `Π`**, vérifier que la colonne existe **vraiment** dans le fragment de ce site *(ex : pas de `salaire`/`tarif` sur le site local, pas de `nom` sur le site salaire !)*
- [ ] Toujours faire **`σ` avant `Π`** et **`σ` avant `⋈`/`⋉`**, et réutiliser la bonne variable intermédiaire *(nouveau numéro `R4`, `R5`... sans écraser `R3`)*.
- [ ] Dans le **Plan 2**, ne **jamais oublier la jointure finale `⋈`** sur le site émetteur après `Recevoir` pour récupérer les colonnes du `SELECT` (ex : `nom`).
- [ ] Mettre les **conditions `=`** dans chaque `jointure` et `semiJointure`, préciser la destination (`Envoyer X à SiteY`), et finir par **`Affichage(...)`** sur le site émetteur.
