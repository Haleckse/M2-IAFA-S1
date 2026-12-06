# Cahier d'exercices — Bases de Données Réparties (BDR)

> **Mode d'emploi :**
> - Ce cahier contient **6 exercices progressifs** couvrant **100 % des types de questions d'examen** (cours, architecture/schémas, fragmentation, localisation/simplification d'arbres algébriques, plans d'exécution directe vs semi-jointure et coûts de communication).
> - Fais chaque exercice **sur papier, sans regarder la fiche ni les corrigés** (conditions d'examen !).
> - Tous les **corrigés détaillés** se trouvent dans la **Partie 2** en bas de ce fichier.

---

# PARTIE 1 — ÉNONCÉS

---

## Exercice 1 — Échauffement : Cours, Fragmentation & Reconstruction *(10 min)*

1. Quels sont les **3 composants** qui constituent un SGBD réparti sur chaque site ?
2. Quelle est la différence entre le **Schéma Global (SG)**, un **Schéma Externe (SE)** et le **Schéma de Placement (SP)** ?
3. Pour le **dictionnaire de données (DD)**, donne un avantage et un inconvénient de chacun des 3 modes de gestion : *centralisée*, *dupliquée*, *répartie*.
4. On donne la base globale :
   - `Etudiants(numEtu, nom, prenom, filiere, bourse, rib)`
   - `Inscriptions(numEtu, codeUE, note)`

   Et les fragments suivants :
   - `Etu1 = Π_{numEtu, bourse, rib}(Etudiants)`
   - `Etu2 = σ_{filiere='IAFA'}(Π_{numEtu, nom, prenom, filiere}(Etudiants))`
   - `Etu3 = σ_{filiere≠'IAFA'}(Π_{numEtu, nom, prenom, filiere}(Etudiants))`
   - `Insc1 = SemiJoin(Inscriptions, Etu2, Inscriptions.numEtu = Etu2.numEtu)`
   - `Insc2 = SemiJoin(Inscriptions, Etu3, Inscriptions.numEtu = Etu3.numEtu)`

   a) Quel est le **type de fragmentation** de `Etudiants` ? Et de `Inscriptions` ?
   b) Écris la **règle de reconstruction** exacte de `Etudiants` et de `Inscriptions`.
   c) Pourquoi `numEtu` apparaît-il obligatoirement dans `Etu1`, `Etu2` et `Etu3` ?

---

## Exercice 2 — Conception de BDR : Schémas SG, SE et SP *(15 min — type TD1)*

Une chaîne d'hôtels possède **3 établissements** à **Toulouse**, **Bordeaux** et **Nice**. Le siège administratif est situé à **Toulouse**.
- Chaque **hôtel** est identifié par un numéro (`noHotel`), une ville (`ville`) et un nombre d'étoiles (`nbEtoiles`).
- Chaque **chambre** est identifiée par un numéro de chambre dans son hôtel (`noHotel`, `noChambre`), possède un type (`typeCh`) et un prix par nuit (`prixNuit`).
- Chaque **client** est identifié par un numéro (`noClient`), un nom (`nomC`), un email (`email`) et un numéro de passeport (`numPasseport`). Un client peut réserver dans n'importe quel hôtel.
- Une **réservation** concerne un client, une chambre d'un hôtel, une date de début (`dateDeb`), un nombre de nuits (`nbNuits`) et un montant facturé (`montant`).
- Chaque **employé** (`noEmp`, `nomE`, `poste`, `salaire`, `noHotel`) travaille dans un seul hôtel. Les salaires ne sont gérés que par le siège de Toulouse.

Deux applications existent :
- **Application A1 (Réception d'hôtel)** : consulter les chambres disponibles d'un hôtel, enregistrer une réservation pour un client (avec son numéro de passeport).
- **Application A2 (Direction / RH au siège)** : consulter le nom, le poste et le salaire des employés, calculer le chiffre d'affaires (`montant`) par hôtel.

**Questions :**
1. Définir le **Schéma Global (SG)** (en soulignant les clés primaires et en préfixant les clés étrangères par `#`).
2. Définir les **Schémas Externes (SE1 pour A1, SE2 pour A2)**.
3. Proposer un **Schéma de Placement (SP)** pertinent (en précisant le type de fragmentation ou de réplication de chaque relation et sur quel(s) site(s) placer chaque fragment).

---

## Exercice 3 — Localisation (Niveau 1 : Horizontale directe + Verticale) *(15 min)*

On considère le schéma global d'une médiathèque répartie entre le site **Nord** et le site **Sud** :
- `Livres(isbn, titre, auteur, categorie, prixAchat, nbExemplaires)`
- `Prets(noPret, #isbn, nomAdherent, sitePret, datePret)`

Fragmentation :
- **Site Nord :**
  - `LivresN = Π(Livres, isbn, titre, auteur, categorie)`
  - `PretsN = σ(Prets, sitePret = 'Nord')`
- **Site Sud :**
  - `LivresS = Π(Livres, isbn, prixAchat, nbExemplaires)`
  - `PretsS = σ(Prets, sitePret = 'Sud')`

**Questions :**
1. Quel est le type de fragmentation de `Livres` et de `Prets` ?
2. Donner l'**arbre algébrique de la requête canonique** correspondant à :
   *« Titre et auteur des livres de catégorie `'SF'` empruntés sur le site `'Nord'` le `'10/11/2026'` »*.
3. Donner l'**arbre algébrique simplifié** associé à cette requête en détaillant les étapes (descente des opérations unaires + règles **R1, R2, R3** appliquées).

---

## Exercice 4 — Localisation (Niveau Examen : Directe + Indirecte + Verticale) *(20 min — type Annale 2023)*

On considère le schéma global d'une entreprise de livraison express répartie sur **Lyon**, **Marseille** et **Lille** :
- `Colis(numColis, poids, contenu, valeurAssuree, coutTransport)`
- `Camions(immat, marque, energie, capacite)`
- `Livraisons(numColis, immat, dateLiv)` *(un colis livré par un camion à une date donnée)*

*(Les attributs `numColis`, `immat`, et `(numColis, immat)` sont les clés primaires.)*

Fragmentation :
- **Site de Lyon :**
  - `ColisL = Π(Colis, numColis, poids, contenu)`
  - `CamionsL = σ(Camions, energie = 'Electrique')`
  - `LivraisonsL = semiJointure(Livraisons, CamionsL, Livraisons.immat = CamionsL.immat)`
- **Site de Marseille :**
  - `CamionsM = σ(Camions, energie ≠ 'Electrique')`
  - `LivraisonsM = semiJointure(Livraisons, CamionsM, Livraisons.immat = CamionsM.immat)`
- **Site de Lille :**
  - `ColisLi = Π(Colis, numColis, valeurAssuree, coutTransport)`

**Questions :**
1. Donner l'**arbre algébrique de la requête canonique** :
   *« Contenu et poids des colis livrés par des camions électriques (`energie = 'Electrique'`) »*.
2. Donner l'**arbre algébrique simplifié** en précisant formellement **toutes les règles appliquées** à chaque étape.
3. **Question bonus :** Que changerait-il dans l'arbre simplifié si la requête demandait les colis livrés par des camions roulant à l'**`'Hydrogene'`** (`energie = 'Hydrogene'`) ? *(Attention au piège sur R2 !)*

---

## Exercice 5 — Localisation (Niveau Boss : Fragmentation Mixte + Indirecte) *(20 min — type TD4 Ex 2)*

On considère le schéma d'une plateforme de billetterie répartie sur **Toulouse**, **Nantes** et **Paris** :
- `Concerts(idConcert, artiste, genre, villeConcert, prixPlace, nbPlacesMax)`
- `Clients(idClient, nomClient, regionClient)`
- `Billets(idBillet, #idConcert, #idClient, dateAchat)`

Fragmentation :
- **Toulouse :**
  - `ConcertsT = σ(Π(Concerts, idConcert, artiste, genre, villeConcert), genre = 'Rock')`
  - `ClientsT = σ(Clients, regionClient = 'Occitanie')`
  - `BilletsT = semiJointure(Billets, ClientsT, Billets.idClient = ClientsT.idClient)`
- **Nantes :**
  - `ConcertsN = σ(Π(Concerts, idConcert, artiste, genre, villeConcert), genre ≠ 'Rock')`
  - `ClientsN = σ(Clients, regionClient ≠ 'Occitanie')`
  - `BilletsN = semiJointure(Billets, ClientsN, Billets.idClient = ClientsN.idClient)`
- **Paris :**
  - `ConcertsP = Π(Concerts, idConcert, prixPlace, nbPlacesMax)`

**Questions :**
1. Identifier le type de fragmentation de chacune des 3 relations et écrire leur formule de reconstruction.
2. Donner l'**arbre algébrique de la requête canonique** :
   *« Artiste et ville des concerts de `'Jazz'` pour lesquels des clients d'`'Occitanie'` ont acheté un billet »*.
3. Donner l'**arbre algébrique simplifié** en justifiant rigoureusement chaque étape avec les règles de réduction.

---

## Exercice 6 — Plans d'exécution répartis & Coûts de communication *(20 min — type TD5)*

On considère deux relations réparties sur deux sites :
- **Site 1** stocke `Medecin(noMed, nomMed, specialite, #noHop)`
- **Site 2** stocke `Hopital(noHop, nomHop, ville, nbLits)`

Voici le contenu actuel des deux tables :

**`Medecin` (Site 1)**

| noMed | nomMed | specialite | noHop |
| :---: | :--- | :--- | :---: |
| 1 | Martin | Cardio | 10 |
| 2 | Bernard | Neuro | 10 |
| 3 | Petit | Cardio | 20 |
| 4 | Robert | Cardio | 10 |
| 5 | Richard | Dermato | 30 |
| 6 | Durand | Neuro | 40 |

**`Hopital` (Site 2)**

| noHop | nomHop | ville | nbLits |
| :---: | :--- | :--- | :---: |
| 10 | Purpan | Toulouse | 800 |
| 20 | Rangueil | Toulouse | 400 |
| 30 | Pellegrin | Bordeaux | 900 |
| 40 | Timone | Marseille | 1000 |
| 50 | Bichat | Paris | 700 |

**Requête (émise depuis le Site 1) :**
*« Afficher `noMed, nomMed, noHop, nomHop, nbLits` pour les médecins de spécialité `'Cardio'` travaillant dans un hôpital ayant plus de 500 lits (`nbLits > 500`). »*

**Questions :**
1. En utilisant les opérateurs algébriques et en matérialisant clairement les communications entre le Site 1 et le Site 2 (tableau 2 colonnes), donner **2 plans d'exécution** différents :
   - **Plan A :** jointure directe (exécutée sur le Site 1).
   - **Plan B :** jointure à base de semi-jointure.
2. Calculer le **coût de communication en nombre de tuples transférés** pour les deux plans. Quel plan gagne ici en nombre de tuples ?
3. *(Réflexion examen)* Suppose maintenant que `Hopital` contienne **100 hôpitaux** de plus de 500 lits (au lieu de 4), et que les médecins `'Cardio'` du Site 1 ne travaillent toujours que dans **2 hôpitaux** (`10` et `20`). Recalcule le coût des Plans A et B : que constates-tu ?

---
---

# PARTIE 2 — CORRIGÉS DÉTAILLÉS

---

## Corrigé — Exercice 1

1. **Les 3 composants d'un SGBDR sur chaque site :**
   - Un **gérant de communication**
   - Un **gérant de données réparties**
   - Un **SGBD local**
2. **Différence entre les 3 schémas :**
   - **SG (Schéma Global)** : décrit de manière unifiée toutes les relations de la BDR, indépendamment de leur répartition physique.
   - **SE (Schéma Externe)** : vue partielle du SG adaptée aux besoins d'une application ou d'une classe d'utilisateurs (assure l'indépendance logique).
   - **SP (Schéma de Placement)** : décrit la localisation des données (règles de fragmentation, de réplication et d'allocation sur les sites).
3. **Gestion du Dictionnaire de Données :**
   - **Centralisée :** *(+) Administration et MAJ simples* / *(-) Point unique de panne (BDR inutilisable si le site tombe), goulot d'étranglement, accès distant pour chaque requête.*
   - **Dupliquée :** *(+) Analyse et évaluation des requêtes très rapides (locales)* / *(-) Problème de cohérence lors des MAJ du DD, contraire à l'autonomie des sites.*
   - **Répartie :** *(+) Respecte l'autonomie des sites, accès rapide aux infos locales* / *(-) Accès aux données distantes complexe (localiser le site contenant la définition).*
4. **Fragmentation de `Etudiants` et `Inscriptions` :**
   - a) `Etudiants` : **fragmentation mixte (ou hybride)** *(verticale puis horizontale directe sur l'un des fragments)*. `Inscriptions` : **fragmentation horizontale indirecte (ou dérivée)** *(via semi-jointures avec `Etu2` et `Etu3`)*.
   - b) Règles de reconstruction :
     - $\text{Etudiants} = \text{Etu1} \bowtie_{\text{numEtu}} (\text{Etu2} \cup \text{Etu3})$
     - $\text{Inscriptions} = \text{Insc1} \cup \text{Insc2}$
   - c) `numEtu` est la **clé primaire** de `Etudiants` : elle doit figurer dans tous les fragments verticaux pour garantir une **reconstruction sans perte** par jointure ($\bowtie$).

---

## Corrigé — Exercice 2

1. **Schéma Global (SG) :**
   - `Hotel(`**`noHotel`**`, ville, nbEtoiles)`
   - `Chambre(`**`#noHotel, noChambre`**`, typeCh, prixNuit)`
   - `Client(`**`noClient`**`, nomC, email, numPasseport)`
   - `Reservation(`**`#noHotel, #noChambre, dateDeb`**`, #noClient, nbNuits, montant)`
   - `Employe(`**`noEmp`**`, nomE, poste, salaire, #noHotel)`

2. **Schémas Externes (SE) :**
   - **SE1 (Application A1 — Réception) :** ne garde que ce qui est utile aux réservations (pas les employés ni les salaires !)
     - `SE1_Hotel(`**`noHotel`**`, ville)`
     - `SE1_Chambre(`**`#noHotel, noChambre`**`, typeCh, prixNuit)`
     - `SE1_Client(`**`noClient`**`, nomC, numPasseport)`
     - `SE1_Reservation(`**`#noHotel, #noChambre, dateDeb`**`, #noClient, nbNuits)`
   - **SE2 (Application A2 — Direction / RH) :**
     - `SE2_Hotel(`**`noHotel`**`, ville)`
     - `SE2_Employe(`**`noEmp`**`, nomE, poste, salaire, #noHotel)`
     - `SE2_Reservation(`**`#noHotel, #noChambre, dateDeb`**`, montant)`

3. **Schéma de Placement (SP) :** *(sites : Toulouse, Bordeaux, Nice ; $X \in \{\text{Toulouse, Bordeaux, Nice}\}$)*
   - **`Hotel`** — *Fragmentation horizontale directe* :
     `Hotel_X = σ_{ville = X}(Hotel)` placé sur le site $X$.
   - **`Chambre`** — *Fragmentation horizontale indirecte* :
     `Chambre_X = Chambre ⋉_{noHotel} Hotel_X` placé sur le site $X$. *(Permet de joindre localement hôtels et chambres.)*
   - **`Reservation`** — *Fragmentation horizontale indirecte* :
     `Resa_X = Reservation ⋉_{noHotel} Hotel_X` placé sur le site $X$. *(Chaque hôtel gère ses propres réservations en local.)*
   - **`Employe`** — *Fragmentation mixte (hybride)* :
     - `Emp_Sal = Π_{noEmp, salaire}(Employe)` placé uniquement au siège de **Toulouse** *(les salaires ne sont gérés qu'au siège)*.
     - `Emp_X = Π_{noEmp, nomE, poste, #noHotel}(Employe) ⋉_{noHotel} Hotel_X` placé sur le site $X$. *(Ou horizontale directe si on met `ville` dans `Employe`, ou indirecte via `Hotel_X` comme ici !)*
   - **`Client`** — *Réplication totale* sur les 3 sites *(un client peut réserver dans n'importe quel hôtel)*.

---

## Corrigé — Exercice 3

1. **Types de fragmentation :**
   - `Livres` : **fragmentation verticale** (`Livres = LivresN ⋈_{isbn} LivresS`).
   - `Prets` : **fragmentation horizontale directe** (`Prets = PretsN ∪ PretsS`).

2. **Arbre algébrique de la requête canonique :**

```text
                      Π_{titre, auteur}
                             |
                   ⋈_{Livres.isbn = Prets.isbn}
                     /                    \
         σ_{categorie='SF'}     σ_{sitePret='Nord' et datePret='10/11/2026'}
                 |                                 |
           ⋈_{isbn}                                ∪
           /      \                             /     \
       LivresN  LivresS                     PretsN   PretsS
```

3. **Simplification pas à pas :**
   - **Étape 1 (Descente des opérations unaires $\sigma, \Pi$) :**
     - Sur `Livres` : `σ_{categorie='SF'}` descend uniquement sur `LivresN` (car `categorie` appartient à `LivresN`). La projection nécessaire avant la jointure est `Π_{isbn, titre, auteur}` : elle descend en `Π_{isbn, titre, auteur}` sur `LivresN` et en **`Π_{isbn}`** sur `LivresS`.
     - Sur `Prets` : `σ_{sitePret='Nord' et datePret='10/11/2026'}` et `Π_{isbn}` descendent sur `PretsN` et sur `PretsS`.
   - **Étape 2 (Application des règles) :**
     - **R3 (frag. verticale) sur `LivresS`** : la branche `LivresS` ne porte que `Π_{isbn}(LivresS)` (uniquement la clé primaire) → on **élimine `LivresS` et la jointure `⋈_{isbn}`**.
     - **R1 (frag. horizontale) sur `PretsS`** : `sitePret = 'Nord'` est en **contradiction** avec le prédicat de `PretsS` (`sitePret = 'Sud'`) → résultat $\emptyset$ → on **élimine `PretsS` et l'union `∪`**.
     - **R2 (frag. horizontale) sur `PretsN`** : dans `σ_{sitePret='Nord' et datePret='10/11/2026'}(PretsN)`, le prédicat `sitePret = 'Nord'` est **idempotent** (déjà garanti par `PretsN = σ_{sitePret='Nord'}(Prets)`) → on le supprime ! Il ne reste que `σ_{datePret='10/11/2026'}(PretsN)`.

   **Arbre algébrique simplifié :**

```text
                Π_{titre, auteur}
                        |
            ⋈_{LivresN.isbn = PretsN.isbn}
               /                  \
    Π_{isbn, titre, auteur}     Π_{isbn}
              |                    |
       σ_{categorie='SF'}   σ_{datePret='10/11/2026'}
              |                    |
           LivresN              PretsN
```

*(Tout s'exécute désormais uniquement sur le site Nord !)*

---

## Corrigé — Exercice 4

1. **Arbre algébrique de la requête canonique :**
   - `Colis = ColisL ⋈_{numColis} ColisLi` *(verticale)*
   - `Camions = CamionsL ∪ CamionsM` *(horizontale directe)*
   - `Livraisons = LivraisonsL ∪ LivraisonsM` *(horizontale indirecte)*

```text
                      Π_{contenu, poids}
                              |
                ⋈_{Colis.numColis = Livraisons.numColis}
                   /                         \
             ⋈_{numColis}            ⋈_{Livraisons.immat = Camions.immat}
              /        \                 /                       \
          ColisL     ColisLi            ∪              σ_{energie='Electrique'}
                                     /     \                      |
                             LivraisonsL  LivraisonsM             ∪
                                                               /     \
                                                         CamionsL  CamionsM
```

2. **Simplification pas à pas (avec règles formelles) :**
   - **Étape 1 (Descente des $\sigma$ et $\Pi$) :**
     - Sur `Colis` : on a besoin de `numColis, contenu, poids`. Descente de $\Pi$ : `Π_{numColis, poids, contenu}(ColisL)` et `Π_{numColis}(ColisLi)`.
     - Sur `Camions` : descente de `σ_{energie='Electrique'}` et `Π_{immat}` sur `CamionsL` et `CamionsM`.
     - Sur `Livraisons` : descente de `Π_{numColis, immat}` sur `LivraisonsL` et `LivraisonsM`.
   - **Étape 2 (Application des règles) :**
     - **R3 (frag. verticale) sur `ColisLi`** : la projection `Π_{numColis}(ColisLi)` ne contient **que la clé primaire** → on **élimine `ColisLi` et la jointure `⋈_{numColis}`**. Il ne reste que `ColisL` *(et comme `ColisL` a exactement les colonnes `numColis, poids, contenu`, on peut garder `ColisL` directement)*.
     - **R1 (frag. horizontale) sur `CamionsM`** : `energie = 'Electrique'` est en **contradiction** avec `energie ≠ 'Electrique'` (`CamionsM`) → $\emptyset$ → on **élimine `CamionsM` et `∪`**.
     - **R2 (frag. horizontale) sur `CamionsL`** : `σ_{energie='Electrique'}(CamionsL)` est **idempotent** car `CamionsL` est défini par `energie = 'Electrique'` → on **élimine `σ_{energie='Electrique'}`**.
     - **Distributivité de `⋈` sur `∪` + élimination de jointure entre fragments disjoints (frag. horizontale indirecte / R1 étendue)** :
       - On a `(LivraisonsL ∪ LivraisonsM) ⋈_{immat} Π_{immat}(CamionsL)`
       - Par distributivité : `(LivraisonsL ⋈ CamionsL) ∪ (LivraisonsM ⋈ CamionsL)`.
       - Or `LivraisonsM = Livraisons ⋉ CamionsM`, et `CamionsM ∩ CamionsL = ∅` → donc **`LivraisonsM ⋈ CamionsL = ∅`** !
       - On **élimine `LivraisonsM` et `∪`**.
     - *(Remarque bonus très appréciée !)* Comme `LivraisonsL = Livraisons ⋉ CamionsL`, **tous** les tuples de `LivraisonsL` ont déjà un `immat` qui existe dans `CamionsL` et on n'affiche aucun attribut de `Camions` ! La jointure `LivraisonsL ⋈ Π_{immat}(CamionsL)` est donc même **redondante** (elle renvoie exactement `LivraisonsL`) — mais même si tu la laisses dans l'arbre simplifié, l'essentiel est d'avoir éliminé `ColisLi`, `CamionsM` et `LivraisonsM` ! *(Mentionne la remarque si tu l'identifies, ça rapporte des points !)*

   **Arbre algébrique simplifié :**

```text
               Π_{contenu, poids}
                       |
        ⋈_{ColisL.numColis = LivraisonsL.numColis}
              /                   \
          ColisL              Π_{numColis}
                                   |
                        ⋈_{LivraisonsL.immat = CamionsL.immat}
                             /               \
                    Π_{numColis, immat}    Π_{immat}
                             |                 |
                        LivraisonsL        CamionsL
```
*(Version ultra-simplifiée si l'on note que `LivraisonsL ⋈ Π_{immat}(CamionsL) = LivraisonsL` par définition de la semi-jointure : `Π_{contenu, poids}(ColisL ⋈_{numColis} Π_{numColis}(LivraisonsL))`, 100 % sur Lyon !)*

3. **Question bonus (`energie = 'Hydrogene'`) :**
   - Par **R1**, `CamionsL` (`energie = 'Electrique'`) est éliminé → on garde **`CamionsM`** (`energie ≠ 'Electrique'`).
   - **MAIS PAS DE R2 sur `CamionsM` !** En effet, `energie ≠ 'Electrique'` ne garantit **pas** `energie = 'Hydrogene'` (il y a aussi Diesel, Essence...). On **DOIT GARDER** `σ_{energie='Hydrogene'}` au-dessus de `CamionsM` !
   - Par distributivité + disjonction sur la semi-jointure, `LivraisonsL ⋈ CamionsM = ∅` → on élimine `LivraisonsL` et on garde `LivraisonsM` *(et cette fois la jointure avec `σ_{energie='Hydrogene'}(CamionsM)` est **obligatoire**, car `LivraisonsM` contient aussi Diesel et Essence !)*.

   **Arbre algébrique simplifié obtenu (`energie = 'Hydrogene'`) :**

```text
               Π_{contenu, poids}
                       |
        ⋈_{ColisL.numColis = LivraisonsM.numColis}
              /                   \
          ColisL              Π_{numColis}
           (Lyon)                  |
                        ⋈_{LivraisonsM.immat = CamionsM.immat}
                             /               \
                    Π_{numColis, immat}    Π_{immat}
                             |                 |
                        LivraisonsM     σ_{energie='Hydrogene'}
                        (Marseille)            |
                                           CamionsM
                                          (Marseille)
```

---

## Corrigé — Exercice 5

1. **Types de fragmentation et reconstruction :**
   - `Concerts` : **fragmentation mixte (hybride)** (verticale + horizontale directe).
     $$\text{Concerts} = \text{ConcertsP} \bowtie_{\text{idConcert}} (\text{ConcertsT} \cup \text{ConcertsN})$$
   - `Clients` : **fragmentation horizontale directe**.
     $$\text{Clients} = \text{ClientsT} \cup \text{ClientsN}$$
   - `Billets` : **fragmentation horizontale indirecte (dérivée)**.
     $$\text{Billets} = \text{BilletsT} \cup \text{BilletsN}$$

2. **Arbre algébrique de la requête canonique :**

```text
                      Π_{artiste, villeConcert}
                                 |
                   ⋈_{Concerts.idConcert = Billets.idConcert}
                     /                              \
           σ_{genre='Jazz'}                ⋈_{Billets.idClient = Clients.idClient}
                  |                          /                         \
           ⋈_{idConcert}                    ∪                 σ_{regionClient='Occitanie'}
            /         \                   /   \                            |
      ConcertsP        ∪            BilletsT  BilletsN                     ∪
                     /   \                                               /   \
              ConcertsT  ConcertsN                                 ClientsT  ClientsN
```

3. **Simplification pas à pas :**
   - **Descente des $\sigma$ et $\Pi$ :**
     - Sur `Concerts` : `σ_{genre='Jazz'}` descend sur `ConcertsT` et `ConcertsN` *(car `genre` n'est pas dans `ConcertsP`)*. La projection `Π_{idConcert, artiste, villeConcert}` descend en `Π_{idConcert}` sur `ConcertsP`, et en `Π_{idConcert, artiste, villeConcert}` sur `ConcertsT` et `ConcertsN`.
     - Sur `Clients` : `σ_{regionClient='Occitanie'}` et `Π_{idClient}` descendent sur `ClientsT` et `ClientsN`.
     - Sur `Billets` : `Π_{idConcert, idClient}` descend sur `BilletsT` et `BilletsN`.
   - **Règles appliquées :**
     1. **R3 sur `ConcertsP`** : `Π_{idConcert}(ConcertsP)` ne contient que la clé primaire → on **élimine `ConcertsP` et `⋈_{idConcert}`**.
     2. **R1 sur `ConcertsT`** : `genre = 'Jazz'` est en **contradiction** avec `genre = 'Rock'` (`ConcertsT`) → on **élimine `ConcertsT` et `∪`**. On garde `ConcertsN` **avec `σ_{genre='Jazz'}`** *(pas de R2 car `genre ≠ 'Rock'` n'implique pas `'Jazz'`)*.
     3. **R1 sur `ClientsN`** : `regionClient = 'Occitanie'` contredit `regionClient ≠ 'Occitanie'` → on **élimine `ClientsN` et `∪`**.
     4. **R2 sur `ClientsT`** : `σ_{regionClient='Occitanie'}(ClientsT)` est **idempotent** (déjà vrai dans `ClientsT`) → on **supprime `σ_{regionClient='Occitanie'}`**.
     5. **Distributivité de `⋈` sur `∪` + élimination de jointure disjointe (frag. indirecte)** : `(BilletsT ∪ BilletsN) ⋈ ClientsT = (BilletsT ⋈ ClientsT) ∪ (BilletsN ⋈ ClientsT)`. Or `BilletsN = Billets ⋉ ClientsN` et `ClientsN ∩ ClientsT = ∅` → `BilletsN ⋈ ClientsT = ∅` → on **élimine `BilletsN` et `∪`**.

   **Arbre algébrique simplifié :**

```text
                  Π_{artiste, villeConcert}
                              |
              ⋈_{ConcertsN.idConcert = BilletsT.idConcert}
                 /                              \
   Π_{idConcert, artiste,                Π_{idConcert}
       villeConcert}                           |
            |                       ⋈_{BilletsT.idClient = ClientsT.idClient}
      σ_{genre='Jazz'}                  /                  \
            |                   Π_{idConcert, idClient}   Π_{idClient}
        ConcertsN                       |                      |
                                    BilletsT               ClientsT
```
*(Remarque bonus : ici aussi, comme `BilletsT = Billets ⋉ ClientsT` et qu'aucune restriction supplémentaire ne s'applique sur `ClientsT`, `BilletsT ⋈ Π_{idClient}(ClientsT) = BilletsT` !)*

---

## Corrigé — Exercice 6

### 1. Les deux plans d'exécution (requête émise depuis le Site 1)

#### Plan A — Jointure directe (exécutée sur le Site 1)
On applique d'abord les **sélections et projections locales** sur chaque site avant d'envoyer les données !

| Site 1 (`Medecin`, site demandeur) | Site 2 (`Hopital`) |
| :--- | :--- |
| `T1 = Π_{noMed, nomMed, noHop}(σ_{specialite='Cardio'}(Medecin))` | `T2 = Π_{noHop, nomHop, nbLits}(σ_{nbLits>500}(Hopital))` |
| | `Envoyer T2 à Site 1` |
| `Recevoir T2` | |
| `T3 = T1 ⋈_{T1.noHop = T2.noHop} T2` | |
| `Affichage(T3)` | |

#### Plan B — Jointure à base de semi-jointure

| Site 1 (`Medecin`, site demandeur) | Site 2 (`Hopital`) |
| :--- | :--- |
| `T1 = Π_{noMed, nomMed, noHop}(σ_{specialite='Cardio'}(Medecin))` | `H1 = Π_{noHop, nomHop, nbLits}(σ_{nbLits>500}(Hopital))` |
| `T2 = Π_{noHop}(T1)` *(clés uniques !)* | |
| `Envoyer T2 à Site 2` | |
| | `Recevoir T2` |
| | `T3 = H1 ⋉_{H1.noHop = T2.noHop} T2` |
| | `Envoyer T3 à Site 1` |
| `Recevoir T3` | |
| `T4 = T1 ⋈_{T1.noHop = T3.noHop} T3` | |
| `Affichage(T4)` | |

---

### 2. Calcul des coûts de communication (en nombre de tuples)

Déroulons les résultats intermédiaires sur les données de l'énoncé :
- Sur **Site 1** :
  - `T1 = σ_{specialite='Cardio'}(Medecin)` contient **3 tuples** : `(1, Martin, 10)`, `(3, Petit, 20)`, `(4, Robert, 10)`.
  - `T2 = Π_{noHop}(T1)` *(sans doublons !)* contient **2 tuples** : `{(10), (20)}`.
- Sur **Site 2** :
  - `H1` (ou `T2` du Plan A) = `σ_{nbLits>500}(Hopital)` contient **4 tuples** :
    - `(10, Purpan, 800)` ✅
    - `(20, Rangueil, 400)` ❌ *(400 ≤ 500)*
    - `(30, Pellegrin, 900)` ✅
    - `(40, Timone, 1000)` ✅
    - `(50, Bichat, 700)` ✅
  - Semi-jointure `T3 = H1 ⋉ {(10), (20)}` ne garde que l'hôpital `10` → **1 tuple** : `{(10, Purpan, 800)}`.

**Comparaison des coûts :**
- **Plan A (jointure directe)** : transfert de `T2` (Site 2 → Site 1) = **4 tuples** *(de 3 attributs chacun, soit 12 valeurs)*.
- **Plan B (semi-jointure)** :
  - Aller `T2` (Site 1 → Site 2) = **2 tuples** *(de 1 seul attribut : `noHop`)*
  - Retour `T3` (Site 2 → Site 1) = **1 tuple** *(de 3 attributs)*
  - **Total Plan B = 2 + 1 = 3 tuples** *(soit seulement 5 valeurs transférées !)*

➡️ **Le Plan B (semi-jointure) gagne** : **3 tuples** contre **4 tuples** (et en volume d'attributs, c'est encore plus net : 5 valeurs contre 12 !).

*(Résultat final affiché sur Site 1 : `(1, Martin, 10, Purpan, 800)` et `(4, Robert, 10, Purpan, 800)`.)*

---

### 3. Question de réflexion (passage à l'échelle : 100 hôpitaux > 500 lits)
- **Plan A (jointure directe)** : le Site 2 doit envoyer les **100 tuples** au Site 1 → coût = **100 tuples**.
- **Plan B (semi-jointure)** :
  - Aller `T2` = **2 tuples** (`10` et `20`)
  - Retour `T3` = **1 tuple** (l'hôpital `10`, ou au max 2)
  - Total = **3 tuples** !
- **Conclusion :** Plus la table distante est grande et la jointure sélective, plus la **jointure à base de semi-jointure écrase la jointure directe** en réduisant drastiquement le trafic réseau !
