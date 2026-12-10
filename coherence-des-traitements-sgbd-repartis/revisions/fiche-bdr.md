# Fiche de révision complète — Bases de Données Réparties (BDR)

> **Objectif examen** (M2 IAFA — *Cohérence des traitements et SGBD répartis*, **sans documents**).
> Cette fiche part de **zéro** et suit fidèlement le vocabulaire, les notations et les règles du cours (`bdRepartiesi.pdf`, TD1, TD4, TD5 et TP3).

---

## 0. Rappel express d'algèbre relationnelle (indispensable !)

Avant d'attaquer les BDR, assure-toi de connaître par cœur ces **5 opérateurs** utilisés partout dans le cours et à l'examen :

| Symbole | Nom | Ce que ça fait (en français simple) | Exemple |
| :---: | :--- | :--- | :--- |
| **$\sigma$** | **Sélection** *(ou restriction)* | Filtre des **lignes** (tuples) selon une condition | $\sigma_{\text{ville}='Lyon'}(\text{Employes})$ → garde seulement les employés de Lyon |
| **$\Pi$** | **Projection** | Garde seulement certaines **colonnes** (attributs) *(et supprime les doublons)* | $\Pi_{\text{noEmp, nom}}(\text{Employes})$ → garde juste le numéro et le nom |
| **$\bowtie$** | **Jointure** | Colle les lignes de 2 tables qui ont la même valeur sur un attribut commun | $\text{Emp} \bowtie_{\text{Emp.noDept}=\text{Dept.noDept}} \text{Dept}$ |
| **$\cup$** | **Union** | Empile les lignes de 2 tables ayant les **mêmes colonnes** | $\text{EmpT} \cup \text{EmpP}$ → tous les employés (Toulouse + hors Toulouse) |
| **$\ltimes$** | **Semi-jointure** | Garde les lignes de la table **de gauche** qui ont au moins une correspondance dans la table **de droite** *(mais garde uniquement les colonnes de gauche !)* | $\text{Participer} \ltimes_{\text{numEmp}=\text{noEmp}} \text{EmpT}$ → participations concernant des employés toulousains |

> 💡 **Astuce mnémotechnique :**
> - $\sigma$ coupe **horizontalement** (des lignes).
> - $\Pi$ coupe **verticalement** (des colonnes).
> - Dans un **arbre algébrique**, les données montent **de bas en haut** : les tables (feuilles) sont en bas, le résultat final est tout en haut (racine).

---

## 1. Fondamentaux & Architecture d'une BDR

### 1.1 Qu'est-ce qu'une Base de Données Répartie (BDR) ?
- **Définition :** Un ensemble de bases de données gérées par des **sites différents** (reliés par un réseau), qui **apparaît comme une base de données unique** à l'utilisateur.
- **Client d'un SGBDR :** application qui accède aux données distribuées via les interfaces du SGBDR.
- **Serveur d'un SGBDR :** SGBD gérant une BD locale intégrée dans la BDR.
- Un même site peut être **à la fois client et serveur**.
- **Composition d'un SGBD réparti (SGBDR) :** sur chaque site, on trouve le triplet :
  $$\text{SGBDR} = \{ (\text{gérant de communication},\ \text{gérant de données réparties},\ \text{SGBD local}) \}$$

### 1.2 Les 7 objectifs d'une BDR (à savoir citer et expliquer en 1 phrase)
1. **Indépendance à la localisation** *(indépendance physique)* : l'utilisateur n'a pas besoin de savoir sur quel site sont stockées les données (info gérée dans le dictionnaire de données).
2. **Indépendance à la fragmentation** : l'utilisateur manipule des relations logiques entières sans savoir qu'elles sont découpées en fragments sur plusieurs sites.
3. **Indépendance à la réplication** : un fragment peut être copié sur plusieurs sites (pour la disponibilité et la localité des lectures, au prix d'un coût de maintenance des copies lors des écritures), de façon invisible à l'utilisateur.
4. **Indépendance aux SGBD** : cache le fait que les SGBD locaux peuvent être différents (ex : Oracle sur un site, PostgreSQL sur un autre — cas des **BDR hétérogènes**).
5. **Autonomie des sites** : chaque site peut contrôler et manipuler ses données locales indépendamment des autres sites.
6. **Extensibilité** : possibilité d'ajouter facilement de nouveaux sites sur le réseau avec un impact minimal sur les BD locales et les applications existantes.
7. **Performances** : minimiser le temps de réponse et maximiser la capacité du système.

### 1.3 Architecture de référence (les schémas d'une BDR)

```text
  +----------------------------+
  |  Schéma Externe Global (SE)|  <-- Vue dédiée à une application / classe d'utilisateurs (indépendance logique)
  +----------------------------+
                 |
  +----------------------------+
  |     Schéma Global (SG)     |  <-- Toutes les relations de la BDR unifiées, sans parler de sites (indép. physique)
  +----------------------------+
                 |
  +----------------------------+
  |   Schéma de Placement (SP) |  <-- Comment les relations du SG sont fragmentées, répliquées et placées sur les sites
  +----------------------------+
                 |
    +------------+------------+
    |                         |
+------------------+   +------------------+
| Schéma Local SL1 |   | Schéma Local SL2 |   <-- 1 par site : décrit la BD locale (+ schéma externe local & interne)
+------------------+   +------------------+
```

- **Requête répartie** : requête exprimée sur le **Schéma Global (SG)**.
- **Requête locale** : requête exprimée sur un **Schéma Local (SL)**.
- **BDR hétérogènes (2 niveaux)** :
  1. Même modèle de données (ex : relationnel) mais SGBD différents.
  2. Modèles de données différents **et** SGBD différents.

### 1.4 Gestion du Dictionnaire de Données (DD)
Le DD stocke les schémas externes, le SG et le schéma de placement. Il sert à traduire, analyser et évaluer les requêtes.

| Mode de gestion | Avantages | Inconvénients |
| :--- | :--- | :--- |
| **Centralisée** *(sur 1 site unique)* | Administration et mises à jour simples | Panne du site central = toute la BDR inutilisable ; goulot d'étranglement ; accès distant obligatoire pour chaque requête |
| **Dupliquée** *(copie sur chaque site)* | Analyse et évaluation des requêtes très efficaces (en local) | Problèmes de cohérence lors des mises à jour du DD ; incompatible avec l'autonomie totale des sites |
| **Répartie** *(chaque site stocke le DD de ses propres données)* | Autonomie des sites respectée ; manipulation des données locales très efficace | Manipulation des données distantes complexe (il faut trouver quel site contient la définition) |

### 1.5 Approches de conception d'une BDR
- **Approche descendante** *(on part de zéro)* : on conçoit d'abord le **Schéma Global (SG)**, puis on fragmente et on place les données pour obtenir les **Schémas Locaux (SL)**.
- **Approche ascendante** *(intégration de BD existantes)* : les BD locales existent déjà → nécessite une **réconciliation sémantique**, les applications existantes doivent continuer à fonctionner, la fragmentation/allocation est imposée (on utilise des **vues**).

---

## 2. La Fragmentation

Fragmenter une relation globale $R$, c'est la découper en sous-relations (appelées **fragments**) stockées sur différents sites pour améliorer les performances (rapprocher les données des sites qui les utilisent).

### 2.1 Les 3 règles d'or d'une fragmentation valide
1. **Complétude (décomposition sans perte)** : chaque donnée de la relation globale $R$ doit apparaître dans **au moins un** fragment.
2. **Reconstruction** : il doit exister un opérateur algébrique permettant de reconstituer exactement $R$ à partir de ses fragments ($\cup$ pour l'horizontale, $\bowtie$ pour la verticale).
3. **Disjonction (non-duplication)** :
   - En fragmentation horizontale : deux fragments ne contiennent **aucun tuple en commun** (prédicats mutuellement exclusifs).
   - En fragmentation verticale : deux fragments ne partagent **aucun attribut non-clé** (seule la **clé primaire** est répétée dans chaque fragment).

### 2.2 Les 4 types de fragmentation (à connaître par cœur !)

Soient deux relations du SG :
- `Vins(NumV, cru, millesime, region, degre, prix)` *(clé : `NumV`)*
- `Abu(NumV, numB, date, quantite)` *(clé étrangère : `NumV`)*

| Type de fragmentation | Principe & Définition algébrique | Règle de reconstruction | Avantage principal |
| :--- | :--- | :--- | :--- |
| **1. Horizontale directe** *(ou primaire)* | Découpe en **lignes** via une sélection $\sigma$ sur un attribut de la relation elle-même.<br>`Vins1 = σ_{region='Bourgogne'}(Vins)`<br>`Vins2 = σ_{region≠'Bourgogne'}(Vins)` | **Union ($\cup$)** :<br>`Vins = Vins1 ∪ Vins2` | Favorise les requêtes de **restriction** ($\sigma$) en limitant le nombre de fragments accédés. |
| **2. Horizontale indirecte** *(ou dérivée)* | Découpe en **lignes** selon la fragmentation d'une **autre** relation, via une **semi-jointure** ($\ltimes$).<br>`Abu1 = Abu ⋉ Vins1`<br>`Abu2 = Abu ⋉ Vins2` | **Union ($\cup$)** :<br>`Abu = Abu1 ∪ Abu2` | Améliore les **jointures** entre les paires de fragments placés sur le même site (`Vins1 ⋈ Abu1` et `Vins2 ⋈ Abu2`). |
| **3. Verticale** | Découpe en **colonnes** via des projections $\Pi$. **Chaque fragment DOIT contenir la clé primaire !**<br>`Vins1 = Π_{NumV, cru, millesime, region}(Vins)`<br>`Vins2 = Π_{NumV, degre, prix}(Vins)` | **Jointure ($\bowtie$)** sur la clé primaire :<br>`Vins = Vins1 ⋈ Vins2` | Favorise les requêtes de **projection** ($\Pi$) en limitant le nombre de fragments accédés. |
| **4. Mixte (ou hybride)** | Combine fragmentation verticale **et** horizontale.<br>`Vins1 = Π_{NumV, degre, prix}(Vins)`<br>`Vins2 = σ_{region='Bourgogne'}(Π_{NumV, cru, millesime, region}(Vins))`<br>`Vins3 = σ_{region≠'Bourgogne'}(Π_{NumV, cru, millesime, region}(Vins))` | **Jointure + Union** :<br>`Vins = Vins1 ⋈ (Vins2 ∪ Vins3)` | Cumule les avantages des fragmentations horizontale et verticale *(mais reconstruction plus complexe)*. |

> ⚠️ **Attention au placement (allocation) :** une fois les fragments définis, on regroupe sur un même site les fragments utilisés ensemble (ex : `Vins1` et `Abu1` sur le même site pour faire leur jointure en local sans transfert réseau !). On peut aussi **répliquer** un petit fragment très lu (ex : `Client` répliqué sur toutes les agences).

---

## 3. Évaluation d'une requête répartie — Phase 1 : Localisation & Simplification

🎯 **C'est le gros exercice incontournable de l'examen (Exercice 3 de l'annale 2023 et TD4) !**

Une requête répartie passe par **2 grandes phases** :
```text
Requête répartie (sur SG)
         |
         v
  [ LOCALISATION ]  <--- utilise le Schéma de Placement (SP)
         |
         v
Requête répartie localisée (simplifiée sur les fragments)
         |
         v
  [ OPTIMISATION ]  <--- utilise un Modèle de coûts
         |
         v
Plan d'exécution réparti (avec transferts entre sites)
```

### 3.1 La méthode en 4 étapes (à appliquer mécaniquement à l'examen !)

#### Étape 1 — Construire l'arbre algébrique de la **requête globale** *(au brouillon ou en préambule)*
Traduis la question en français en opérations sur les relations globales :
- Mets les relations globales en bas (feuilles).
- Place juste au-dessus de chaque relation ses restrictions $\sigma$ propres (ex : `ville = 'Lyon'`, `CA > 2M`).
- Relie les tables par leurs jointures $\bowtie$ (en précisant la condition de jointure).
- Mets la projection finale $\Pi$ tout en haut (les colonnes demandées dans l'énoncé).

#### Étape 2 — Construire l'arbre algébrique de la **requête canonique** *(Question 1 de l'examen)*
C'est très simple : tu reprends l'arbre global et tu **remplaces chaque relation globale** par sa **requête de reconstruction** :
- Relation en fragmentation horizontale directe ou indirecte → **`Fragment1 ∪ Fragment2`**
- Relation en fragmentation verticale → **`Fragment1 ⋈ Fragment2`** *(sur la clé primaire)*
- Relation en fragmentation mixte → **`FragmentVert ⋈ (FragmentH1 ∪ FragmentH2)`**

> ⚠️ **Ne simplifie RIEN dans la requête canonique !** La requête canonique est volontairement « brute » : elle contient TOUS les fragments de chaque relation utilisée.

#### Étape 3 — Restructurer l'arbre : **descendre les opérations unaires ($\sigma$ et $\Pi$)**
Pour faire apparaître les simplifications, on descend **toutes les sélections ($\sigma$) et projections ($\Pi$)** le plus bas possible, directement au-dessus des fragments :
1. **Descente d'une sélection $\sigma_C$ :**
   - À travers une **union** : $\sigma_C(F_1 \cup F_2) \equiv \sigma_C(F_1) \cup \sigma_C(F_2)$ *(elle se recopie sur chaque branche !)*.
   - À travers une **jointure verticale** : $\sigma_C(F_1 \bowtie F_2)$ descend **uniquement sur le fragment qui possède l'attribut testé dans $C$** !
2. **Descente d'une projection $\Pi_L$ :**
   - On projette chaque branche sur **les attributs nécessaires plus haut** : ceux demandés dans le résultat final **+ les attributs de jointure** (clés !) **+ les attributs utilisés dans une sélection au-dessus** *(si on n'a pas encore descendu le $\sigma$)*.
   - À travers une **union** : $\Pi_L(F_1 \cup F_2) \equiv \Pi_L(F_1) \cup \Pi_L(F_2)$.
   - À travers une **jointure verticale** : $\Pi_L(F_1 \bowtie F_2) \equiv \Pi_{L \cap \text{attr}(F_1) \cup \{\text{clé}\}}(F_1) \bowtie \Pi_{L \cap \text{attr}(F_2) \cup \{\text{clé}\}}(F_2)$.
   - **Ordre sur un fragment :** on fait toujours **$\sigma$ d'abord (en bas), puis $\Pi$ au-dessus** (car une projection qui supprime une colonne empêcherait de filtrer dessus !).

#### Étape 4 — Appliquer les **règles de simplification** *(Question 2 de l'examen : toujours citer les règles !)*

| Règle | Type de fragmentation | Énoncé officiel (à citer à l'examen !) | Effet sur l'arbre |
| :---: | :--- | :--- | :--- |
| **R1** | Horizontale | **Élimination des prédicats de restriction en contradiction avec le prédicat de fragmentation** | Si la condition de $\sigma$ contredit la définition du fragment (ex : $\sigma_{\text{ville}='Lyon'}$ sur un fragment défini par `ville = 'Toulouse'`), alors le résultat est **$\emptyset$**. On **supprime ce fragment** (et l'opérateur $\cup$ associé s'il ne reste qu'une branche). |
| **R2** | Horizontale | **Élimination des opérations idempotentes** *(redondantes)* | Si une partie (ou la totalité) du prédicat de $\sigma$ est **déjà impliquée/garantie** par le prédicat du fragment (ex : $\sigma_{\text{carburant}='Diesel'}$ sur `VoituresT` défini par `carburant = 'Diesel'`), on **supprime** ce prédicat redondant ! |
| **R3** | Verticale | **Élimination des projections contenant uniquement la clé** | Si, après descente de $\Pi$, un fragment vertical ne porte plus que $\Pi_{\text{clé}}(F_2)$ *(et aucune sélection $\sigma$)*, il n'apporte aucun attribut utile puisque la clé est déjà dans l'autre fragment $F_1$. On **supprime $F_2$ et la jointure $\bowtie$** ! |
| **Distributivité + Disjonction (R1 étendue)** | Horizontale indirecte *(semi-jointure)* | **Distributivité de $\bowtie$ sur $\cup$ et élimination des jointures entre fragments incompatibles / disjoints** | Si on a $A_1 \bowtie (B_1 \cup B_2)$ où $B_1 = B \ltimes A_1$ et $B_2 = B \ltimes A_2$ (avec $A_1 \cap A_2 = \emptyset$), alors :<br>$A_1 \bowtie (B_1 \cup B_2) = (A_1 \bowtie B_1) \cup (A_1 \bowtie B_2)$.<br>Or $A_1 \bowtie B_2 = \emptyset$ *(les clés de $B_2$ viennent de $A_2$, disjoint de $A_1$)* !<br>Donc on **supprime $B_2$ et $\cup$** : il ne reste que **$A_1 \bowtie B_1$** ! |

> 🧠 **Vérification rapide sur R2 (subtilité fréquente) :**
> - $\sigma_{\text{ville}='Toulouse'}(\text{EmpT})$ où $\text{EmpT} = \sigma_{\text{ville}='Toulouse'}(\text{Emp})$ → **R2** : le prédicat `ville='Toulouse'` disparaît complètement !
> - $\sigma_{\text{ville}='Lyon'}(\text{EmpP})$ où $\text{EmpP} = \sigma_{\text{ville}\neq'Toulouse'}(\text{Emp})$ → **ATTENTION !** `ville = 'Lyon'` est *compatible* avec `ville ≠ 'Toulouse'`, mais `ville ≠ 'Toulouse'` ne garantit **pas** `ville = 'Lyon'` (il y a aussi Paris, Bordeaux...). Donc on **GARDE** $\sigma_{\text{ville}='Lyon'}$ sur `EmpP` ! (Pas de R2 ici !)

---

### 3.2 Exemple complet déroulé de A à Z (TD4 Exercice 1)

**Schéma global :**
- `Employes(noEmp, nom, prenom, poste, ville, #noDept)`
- `Departements(noDept, activite, chiffreAffaire)`
- `Participer(numEmp, nomProj)`

**Fragmentation :**
- **Toulouse :**
  - `EmpT = σ_{ville='Toulouse'}(Employes)` *(Horizontale directe)*
  - `DeptT = Π_{noDept, chiffreAffaire}(Departements)` *(Verticale)*
  - `PartT = Participer ⋉_{numEmp=noEmp} EmpT` *(Horizontale indirecte)*
- **Paris :**
  - `EmpP = σ_{ville≠'Toulouse'}(Employes)` *(Horizontale directe)*
  - `DeptP = Π_{noDept, activite}(Departements)` *(Verticale)*
  - `PartP = Participer ⋉_{numEmp=noEmp} EmpP` *(Horizontale indirecte)*

**Requête :** *« Nom des employés lyonnais (`ville='Lyon'`) affectés à des départements dont le chiffre d'affaires dépasse 2 millions (`CA > 2M`) et participant au projet `'Alpha'`. »*

#### Étape 1 & 2 — Arbre algébrique de la requête canonique
On remplace `Employes` par `EmpT ∪ EmpP`, `Departements` par `DeptT ⋈ DeptP`, et `Participer` par `PartT ∪ PartP` :

```text
                       Π_{nom}
                          |
                  ⋈_{noEmp = numEmp}
                 /                  \
       ⋈_{noDept = noDept}      σ_{nomProj='Alpha'}
          /            \                 |
  σ_{ville='Lyon'}  σ_{CA>2M}            ∪
         |              |              /   \
         ∪              ⋈           PartT  PartP
       /   \          /   \
    EmpT   EmpP    DeptT  DeptP
```

#### Étape 3 — Descente des opérations unaires ($\sigma$ et $\Pi$)
- `σ_{ville='Lyon'}` et `Π_{noEmp, nom, noDept}` descendent sur `EmpT` et `EmpP`.
- `σ_{CA>2M}` descend uniquement sur `DeptT` (car `CA` est dans `DeptT`, pas dans `DeptP`!). `Π_{noDept}` descend sur `DeptT` et `DeptP`.
- `σ_{nomProj='Alpha'}` et `Π_{numEmp}` descendent sur `PartT` et `PartP`.

```text
                             Π_{nom}
                                |
                       ⋈_{noEmp = numEmp}
                     /                    \
           ⋈_{noDept = noDept}             ∪
            /               \            /   \
           ∪                 ⋈    Π_{numEmp}  Π_{numEmp}
        /     \            /   \       |          |
Π_{noEmp,    Π_{noEmp,  Π_{noDept} Π_{noDept} σ_{nomProj   σ_{nomProj
nom,noDept}  nom,noDept}   |           |       ='Alpha'}    ='Alpha'}
    |            |      σ_{CA>2M}    DeptP        |            |
σ_{ville     σ_{ville      |                    PartT        PartP
='Lyon'}     ='Lyon'}    DeptT
    |            |
  EmpT         EmpP
```

#### Étape 4 — Simplifications (en nommant chaque règle !)
1. **R1 sur `EmpT`** : `ville = 'Lyon'` est **en contradiction** avec `ville = 'Toulouse'` (`EmpT`) → `σ_{ville='Lyon'}(EmpT) = ∅`. On **élimine `EmpT` et `∪`**. Il ne reste que `EmpP` *(on garde `σ_{ville='Lyon'}` car `ville ≠ 'Toulouse'` n'implique pas `'Lyon'`)*.
2. **R3 sur `DeptP`** : la branche `DeptP` ne contient plus que `Π_{noDept}(DeptP)` (uniquement la clé primaire !). On **élimine `DeptP` et `⋈`**. Il ne reste que `DeptT`.
3. **Distributivité de `⋈` sur `∪` + élimination de semi-jointure disjointe (R1 étendue)** :
   - On distribue la jointure avec `EmpP` sur `PartT ∪ PartP` : `(EmpP ⋈ PartT) ∪ (EmpP ⋈ PartP)`.
   - Or `PartT = Participer ⋉ EmpT`, et `EmpT ∩ EmpP = ∅` (les employés de `EmpP` ne peuvent pas être dans `PartT`).
   - Donc `EmpP ⋈ PartT = ∅` ! On **élimine `PartT` et `∪`**. Il ne reste que `PartP` !

#### Résultat : Arbre algébrique simplifié (localisé)

```text
                       Π_{nom}
                          |
                  ⋈_{noEmp = numEmp}
                 /                  \
       ⋈_{noDept = noDept}      Π_{numEmp}
          /            \             |
 Π_{noEmp, nom,    Π_{noDept}   σ_{nomProj='Alpha'}
     noDept}            |            |
        |           σ_{CA>2M}      PartP
  σ_{ville='Lyon'}      |
        |             DeptT
      EmpP
```

*(Bonus : regarde l'efficacité ! Au lieu d'interroger 6 fragments, on n'interroge plus que 3 fragments : `EmpP`, `PartP` — tous deux sur Paris — et `DeptT` sur Toulouse !)*

---

## 4. Évaluation d'une requête répartie — Phase 2 : Plans d'exécution & Optimisation

Une fois la requête localisée, il faut décider **sur quel site exécuter chaque opération** et **quelles données transférer sur le réseau**.

> 💡 **Principe clé en BDR :** le coût dominant, c'est le **transfert réseau (communications inter-sites)**.
> **Règle d'or absolue :** on exécute **TOUJOURS les restrictions ($\sigma$) et projections ($\Pi$) en local AVANT d'envoyer des données sur le réseau**, pour transférer le moins de tuples (et de colonnes) possible !

On veut calculer une jointure $R_1 \bowtie_{A_i = A_j} R_2$ où $R_1$ est sur le **Site 1**, $R_2$ sur le **Site 2**, et le résultat final est demandé par le **Site 1** (ou un 3e site $T$).

### 4.1 Algorithme 1 : Jointure directe
Il y a jusqu'à **3 choix de site d'exécution** pour la jointure :
1. Exécuter la jointure sur le **Site 1** : le Site 2 envoie $R_2$ (filtré localement) au Site 1 → Site 1 fait la jointure.
2. Exécuter la jointure sur le **Site 2** : le Site 1 envoie $R_1$ (filtré localement) au Site 2 → Site 2 fait la jointure → renvoie le résultat au Site 1.
3. Si la requête vient d'un **Site 3 ($T$)** : Site 1 envoie $R_1$ à $T$ et Site 2 envoie $R_2$ à $T$ → $T$ fait la jointure.

**Exemple (format 2 colonnes attendu en cours / TD5) :**
Requête émise depuis le **Site 2** : `EMP` est sur Site 2, `DEPT` sur Site 1, on cherche `σ_{poste='secretaire'}(EMP) ⋈ DEPT`.

| Site 1 (stocke `DEPT`) | Site 2 (stocke `EMP`, site demandeur) |
| :--- | :--- |
| `Envoyer DEPT à Site 2` | `Recevoir DEPT` |
| | `T1 = σ_{poste='secretaire'}(EMP)` |
| | `T2 = DEPT ⋈_{DEPT.noDept = T1.noDept} T1` |
| | `Affichage(T2)` |

*(Note : si `DEPT` a aussi une restriction locale, ex : `σ_{Budget>20000}(Projet)` dans TD5 Ex 2, on fait d'abord `T_loc = σ_{Budget>20000}(Projet)` sur Site 2 **avant** d'envoyer `T_loc` au Site 1 !)*

### 4.2 Algorithme 2 : Jointure à base de semi-jointure
**Idée géniale :** au lieu d'envoyer TOUTE la table distante $R_2$ (souvent énorme et pleine de tuples qui ne matcheront jamais !), on envoie d'abord uniquement la **liste des clés de jointure** utiles de $R_1$, pour que le Site 2 **filtre $R_2$ par semi-jointure** avant de renvoyer uniquement les tuples de $R_2$ qui matchent vraiment !

**Déroulé en 3 étapes** (requête émise depuis Site 2 où est `EMP`, `DEPT` sur Site 1) :

| Site 1 (stocke `DEPT`) | Site 2 (stocke `EMP`, site demandeur) |
| :--- | :--- |
| | `T1 = σ_{poste='secretaire'}(EMP)` |
| | `T2 = Π_{noDept}(T1)` *(projection sur la clé de jointure, sans doublons !)* |
| | `Envoyer T2 à Site 1` |
| `Recevoir T2` | |
| `T3 = DEPT ⋉_{DEPT.noDept = T2.noDept} T2` *(ne garde que les depts utiles !)* | |
| `Envoyer T3 à Site 2` | |
| | `Recevoir T3` |
| | `T4 = T3 ⋈_{T3.noDept = T1.noDept} T1` |
| | `Affichage(T4)` |

### 4.3 Calcul et comparaison des coûts de communication
- **Coût en nombre de tuples transférés** : on additionne le nombre de tuples envoyés dans chaque instruction `Envoyer` !
  - Jointure directe (Site 2 → Site 1) : $\text{Coût} = |R_2'|$ *(nb de tuples de $R_2$ après filtre local)*.
  - Semi-jointure (aller-retour Site 1 → Site 2 → Site 1) : $\text{Coût} = |\Pi_{A_i}(R_1')| + |R_2' \ltimes \Pi_{A_i}(R_1')|$.
- **Attention aux doublons :** la projection algébrique $\Pi_{A_i}(R_1')$ **élimine les doublons** ! (Si 3 employés travaillent tous dans le département `10`, $\Pi_{\text{noDept}}$ ne contient qu'**1 seul** tuple : `(10)` !)
- **Quand la semi-jointure est-elle gagnante ?**
  - En **volume réel (octets/attributs)** : quand $\text{taille}(\Pi_{A_i}(R_1')) + \text{taille}(R_2' \ltimes T_2) < \text{taille}(R_2')$.
  - Elle est très avantageuse quand :
    1. La jointure est **très sélective** (peu de tuples de $R_2$ correspondent à $R_1'$),
    2. Les tuples de $R_2$ sont **larges** (beaucoup d'attributs alors que la clé de jointure est toute petite).
  - Elle peut être **moins bonne** en nombre de tuples si presque tous les tuples de $R_2$ matchent (on paie un aller-retour en plus pour presque aucune réduction !).

### 4.4 Petit rappel pratique (TP3 — BDR sous Oracle)
- Lien entre deux bases distantes :
  ```sql
  CREATE DATABASE LINK brehat CONNECT TO login IDENTIFIED BY mdp USING 'VERS_ETUSEC';
  ```
- Consulter une table distante : `SELECT * FROM EMPB@brehat;`
- Créer un schéma global homogène sur chaque site : on crée des **vues** qui reconstruisent les relations globales via `UNION` (horizontale) ou `JOIN` (verticale) entre les tables locales et `@lien`.

---

## 5. Mémo « Par cœur » pour l'examen (sans documents)

1. **Les 3 règles de simplification à écrire mot pour mot :**
   - **R1 (Frag. horizontale)** : Élimination des prédicats de restriction en contradiction avec le prédicat de fragmentation ($\rightarrow \emptyset$).
   - **R2 (Frag. horizontale)** : Élimination des opérations idempotentes (prédicat déjà garanti par le fragment).
   - **R3 (Frag. verticale)** : Élimination des projections contenant uniquement la clé.
   - **+ Frag. horizontale indirecte (`SemiJoin`)** : Distributivité de $\bowtie$ sur $\cup$ et élimination de la jointure avec un fragment dérivé d'un fragment disjoint ($\rightarrow \emptyset$).
2. **Reconstruction des fragments (pour la requête canonique) :**
   - Horizontale (directe ou indirecte) → **$\cup$**
   - Verticale → **$\bowtie$** (sur la clé primaire)
   - Mixte → **$\bowtie$** et **$\cup$**
3. **Check-list avant de rendre ta copie sur un arbre simplifié :**
   - Ai-je bien gardé les **attributs de jointure** dans toutes mes projections $\Pi$ intermédiaires ?
   - Ai-je bien mis $\sigma$ **en dessous** de $\Pi$ sur chaque feuille ?
   - Ai-je vérifié si $\sigma$ sur le fragment survivant est redondant (**R2** → supprimer) ou plus précis que le fragment (ex : `Lyon` vs `≠ Toulouse` → **garder** !) ?
   - Ai-je bien **cité les règles** à chaque suppression ?
4. **Check-list sur un plan d'exécution réparti :**
   - Ai-je bien fait les **sélections/projections locales AVANT** d'envoyer sur le réseau ?
   - Ai-je bien matérialisé les `Envoyer` / `Recevoir` entre les sites ?
   - En semi-jointure, ai-je bien pensé à **supprimer les doublons** dans $\Pi_{\text{clé}}$ lors du comptage des tuples ?
