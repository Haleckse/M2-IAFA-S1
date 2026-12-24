# Fiche d'Exercices & Corrigés — TAL (M2 IAFA)
### Périmètre exact : Cours 1 à 4 (+ TP1)

> **Pourquoi cette fiche est calibrée ainsi :** Comme le mail précise que l'examen ne porte **que sur les Cours 1 à 4 et le TP1**, les vieilles annales ne couvrent qu'une partie de ton sujet (surtout la Question 1 sur les ambiguïtés + les questions sur BERT/LLM). Tu trouveras ici :
> - **Partie A** : 9 exercices ciblés couvrant **chaque grand bloc des Cours 1 à 4 et du TP1** (ambiguïtés, BPE, PMI/TF-IDF, morphologie/compositionnalité, n-grammes, embeddings/analogies, architectures/SSL/PEFT, syntaxe UD & probing/limites, et exploration mBERT/UMAP du TP1).
> - **Partie B** : Les questions des **2 annales qui restent 100 % dans ton programme** (corrigées).
> - **Partie C** : Un **sujet blanc inédit 2026 (2h)** calibré exactement sur **Cours 1 à 4**, avec corrigé complet.

---

## Partie A — Exercices ciblés sur les Cours 1 à 4

### Exercice 1 — Ambiguïtés & Niveaux linguistiques *(Cours 1 & 4)*
Pour chaque phrase, identifiez le(s) **niveau(x) d'analyse linguistique** concerné(s), les interprétations concurrentes, et l'interprétation la plus plausible :
1. *Le pilote ferme la porte.*
2. *J'ai vu le voleur avec des lunettes.*
3. *Un médecin examine chaque patient.*
4. *Bravo pour cette livraison ultra-rapide, seulement 3 semaines de retard !*
5. *La ministre sortit de Matignon. Le perron était envahi par les journalistes.* (Quel phénomène linguistique permet de comprendre « le perron » ?)

<details>
<summary><strong>Corrigé Exercice 1</strong></summary>

1. **Morpho-syntaxique (POS) + lexicale** : *ferme* = verbe (« clore la porte ») ou adjectif (« le pilote résolu la porte [elle] », avec *la* pronom et *porte* verbe). Interprétation plausible : verbe *fermer*.
2. **Syntaxique (rattachement prépositionnel / PP-attachment)** : *avec des lunettes* rattaché au verbe *vu* (j'avais des lunettes pour le voir) ou au GN *le voleur* (le voleur portait des lunettes). Les deux sont plausibles (légère préférence pour « le voleur portait des lunettes » comme trait descriptif).
3. **Sémantique (portée des quantifieurs)** : un seul médecin examine tous les patients ($\exists x \forall y$) vs chaque patient est examiné par un médecin potentiellement différent ($\forall y \exists x$, plus plausible dans un hôpital).
4. **Pragmatique (ironie / sarcasme)** : le sens littéral positif est inversé par la contradiction factuelle (*3 semaines de retard*).
5. **Pragmatique / Discours (anaphore associative / cohérence textuelle & connaissances du monde)** : *le perron* n'a pas été introduit avant, mais on comprend qu'il s'agit du perron **de Matignon** grâce à nos connaissances du monde (un bâtiment officiel possède un perron).

</details>

---

### Exercice 2 — Algorithme BPE à la main & comparaison WordPiece / Unigram *(Cours 2)*
On dispose du corpus pré-tokenisé suivant :
`("chat", 6), ("chats", 4), ("chateau", 3), ("rateau", 5)`

1. Quel est le vocabulaire initial de caractères ?
2. Effectuez les **3 premières étapes de fusion** de l'algorithme **BPE** (indiquez la paire la plus fréquente et son compte à chaque étape).
3. Avec ces 3 règles, comment BPE tokenise-t-il `"chateaux"` et `"bateau"` ?
4. Quelle différence aurait-on sur `"bateau"` avec **WordPiece** vs **Byte-level BPE** ?
5. Expliquez brièvement la différence fondamentale de principe entre **BPE** (bottom-up) et **Unigram** (top-down).

<details>
<summary><strong>Corrigé Exercice 2</strong></summary>

1. **Vocabulaire initial** : `["a", "c", "e", "h", "r", "s", "t", "u"]`.
   Corpus découpé : `(c h a t, 6)`, `(c h a t s, 4)`, `(c h a t e a u, 3)`, `(r a t e a u, 5)`.
2. **3 fusions BPE** :
   - **Étape 1** : `(a, t)` = $6+4+3+5 = \mathbf{18}$ (devant `(c,h)=13`, `(h,a)=13`, `(t,e)=(e,a)=(a,u)=8`).
     $\Rightarrow$ Règle 1 : `("a", "t") -> "at"`. Corpus : `(c h at, 6)`, `(c h at s, 4)`, `(c h at e a u, 3)`, `(r at e a u, 5)`.
   - **Étape 2** : `(c, h)` = **13** et `(h, at)` = **13** (égalité ; on choisit par ex. `("c", "h") -> "ch"`).
     $\Rightarrow$ Règle 2 : `("c", "h") -> "ch"`. Corpus : `(ch at, 6)`, `(ch at s, 4)`, `(ch at e a u, 3)`, `(r at e a u, 5)`.
   - **Étape 3** : `(ch, at)` = **13** (devant `(at,e)=(e,a)=(a,u)=8`).
     $\Rightarrow$ Règle 3 : `("ch", "at") -> "chat"`. Corpus : `(chat, 6)`, `(chat s, 4)`, `(chat e a u, 3)`, `(r at e a u, 5)`.
3. **Tokenisation BPE** (règles appliquées dans l'ordre 1 $\rightarrow$ 2 $\rightarrow$ 3) :
   - `"chateaux"` $\rightarrow$ `[chat, e, a, u, [UNK]]` (`x` inconnu).
   - `"bateau"` $\rightarrow$ `[[UNK], at, e, a, u]` (`b` inconnu).
4. **WordPiece vs Byte-level BPE** sur `"bateau"` :
   - **WordPiece** place `[UNK]` au niveau du **mot entier** : `"bateau"` $\rightarrow$ `["[UNK]"]` (car `b` est hors vocabulaire).
   - **Byte-level BPE** (GPT-2, RoBERTa) part des **256 octets** comme vocabulaire de base $\Rightarrow$ **aucun `[UNK]`**, `"b"` est représenté par son octet et le mot donne `["b", "at", "e", "a", "u"]`.
5. **BPE vs Unigram** : BPE est **bottom-up** (part des caractères et *fusionne* les paires les plus fréquentes jusqu'à atteindre $|V|$). Unigram est **top-down** (part d'un très grand vocabulaire de sous-chaînes et *supprime* itérativement les $k\%$ sous-mots qui augmentent le moins la loss d'un modèle unigramme, tout en gardant tous les caractères).

</details>

---

### Exercice 3 — PMI, TF-IDF & Loi de Zipf *(Cours 2)*
1. Expliquez ce que décrit la **loi de Zipf** et pourquoi elle pose problème aux modèles de TAL travaillant au niveau du mot.
2. Dans un corpus de $N = 1\,000\,000$ de tokens :
   - `("de", "la")` : $c = 15\,000$, $c(\text{"de"}) = 50\,000$, $c(\text{"la"}) = 40\,000$.
   - `("Voie", "lactée")` : $c = 20$, $c(\text{"Voie"}) = 100$, $c(\text{"lactée"}) = 25$.
   - `("Abaque", "Rhabdologique")` : $c = 1$, $c(\text{"Abaque"}) = 1$, $c(\text{"Rhabdologique"}) = 1$.
   Calculez $\text{PMI}$ ($\log_2$) pour chaque paire. Quelle limite de la PMI cela illustre-t-il et comment la corriger ?

<details>
<summary><strong>Corrigé Exercice 3</strong></summary>

1. **Loi de Zipf** : la fréquence d'un type de mot est inversement proportionnelle à son rang ($f(r) \propto 1/r$). Conséquence : très peu de mots sont très fréquents, et une immense majorité de mots sont très rares $\Rightarrow$ vocabulaire gigantesque (coût embeddings $|V|\times d$ et softmax), mauvaise estimation statistique sur les événements rares, gaspillage de paramètres.
2. **Calcul PMI** : $\text{PMI}(w_1, w_2) = \log_2 \frac{c(w_1, w_2) \cdot N}{c(w_1)\cdot c(w_2)}$ :
   - `("de", "la")` : $\log_2(7.5) \approx \mathbf{2.91}$ (fréquent mais mots indépendants très courants $\rightarrow$ pas une collocation forte).
   - `("Voie", "lactée")` : $\log_2(8\,000) \approx \mathbf{12.97}$ (vraie collocation).
   - `("Abaque", "Rhabdologique")` : $\log_2(10^6) \approx \mathbf{19.93}$ (score maximal pour 1 seule occurrence !).
   - **Limite** : la PMI **surestime les co-occurrences rares**. **Correction** : appliquer un **seuil de fréquence minimale** (ou utiliser $t$-test / $\chi^2$).

</details>

---

### Exercice 4 — Morphologie & Continuum de compositionnalité *(Cours 2)*
1. Pour chacun des couples suivants, indiquez s'il s'agit de **flexion** ou de **dérivation** (et précisez si la catégorie lexicale change) :
   - *manger* $\rightarrow$ *mangeaient*
   - *habile* $\rightarrow$ *habilement*
   - *faire* $\rightarrow$ *défaire*
   - *maison* $\rightarrow$ *maisons*
   - *valeur* $\rightarrow$ *valoriser* $\rightarrow$ *dévalorisation*
2. Classez les expressions suivantes sur le **continuum de compositionnalité** (*compositionnelle*, *collocation*, *locution/expression figée*) :
   *table en bois* ; *prendre une veste* ; *grippe carabinée* ; *vendre la peau de l'ours* ; *amour fou* ; *manger une poire*.

<details>
<summary><strong>Corrigé Exercice 4</strong></summary>

1. **Flexion vs Dérivation** :
   - *manger $\rightarrow$ mangeaient* : **Flexion** (conjugaison, même lemme et catégorie V).
   - *habile $\rightarrow$ habilement* : **Dérivation** (affixe lexical `-ment`, change de catégorie ADJ $\rightarrow$ ADV).
   - *faire $\rightarrow$ défaire* : **Dérivation** (affixe sémantique privatif `dé-`, change le sens, reste V).
   - *maison $\rightarrow$ maisons* : **Flexion** (pluriel, affixe agglutinant `-s`, même lemme et catégorie N).
   - *valeur $\rightarrow$ valoriser $\rightarrow$ dévalorisation* : **Dérivation empilable** (N $\rightarrow$ V $\rightarrow$ N).
2. **Continuum de compositionnalité** :
   - **Compositionnelles** : *table en bois*, *manger une poire* (sens = somme des parties).
   - **Collocations (semi-figées)** : *grippe carabinée*, *amour fou* (combinaison conventionnelle privilégiée, sens supplémentaire).
   - **Locutions / expressions figées** : *prendre une veste*, *vendre la peau de l'ours* (non compositionnelles, sens idiomatique).

</details>

---

### Exercice 5 — Modèles de langage n-grammes *(Cours 2)*
1. Écrivez la décomposition exacte de $P(\text{le}, \text{chat}, \text{dort}, \text{bien})$ en probabilités conditionnelles, puis son approximation par un modèle **bigramme** et un modèle **trigramme**.
2. Pourquoi un modèle trigramme ou 4-gramme ne suffit-il pas pour générer du texte cohérent à long terme ?

<details>
<summary><strong>Corrigé Exercice 5</strong></summary>

1. **Exacte** : $P(\text{le}) \cdot P(\text{chat}\mid \text{le}) \cdot P(\text{dort}\mid \text{le chat}) \cdot P(\text{bien}\mid \text{le chat dort})$.
   - **Bigramme** : $P(\text{le}) \cdot P(\text{chat}\mid \text{le}) \cdot P(\text{dort}\mid \text{chat}) \cdot P(\text{bien}\mid \text{dort})$.
   - **Trigramme** : $P(\text{le}) \cdot P(\text{chat}\mid \text{le}) \cdot P(\text{dort}\mid \text{le chat}) \cdot P(\text{bien}\mid \text{chat dort})$.
2. **Limites** : (a) l'hypothèse markovienne ne regarde que 2 ou 3 mots précédents $\Rightarrow$ incapable de maintenir la cohérence thématique ou des accords syntaxiques à longue distance ; (b) si on augmente $n$, explosion combinatoire ($|V|^n$) et *data sparsity* (majorité des n-grammes jamais observés dans le corpus).

</details>

---

### Exercice 6 — Sémantique distributionnelle & Embeddings *(Cours 3)*
1. Quelle différence d'effet obtient-on si l'on construit des embeddings distributionnels avec une **fenêtre étroite** (ou des dépendances syntaxiques) vs une **fenêtre large** (document) ? Illustrez avec le mot *« médecin »*.
2. Expliquez la différence entre **CBOW** et **Skip-Gram** (Word2Vec). Pourquoi dit-on que c'est déjà une forme de *Self-Supervised Learning* ?
3. Quelle est la **limite fondamentale** des embeddings statiques (Word2Vec, GloVe) et comment BERT / GPT la dépassent-ils ?

<details>
<summary><strong>Corrigé Exercice 6</strong></summary>

1. **Fenêtre étroite / dépendances** $\Rightarrow$ **similarité stricte** (synonymes / co-hyponymes : *docteur, chirurgien, spécialiste*). **Fenêtre large** $\Rightarrow$ **similarité associative / thématique** (*malade, hôpital, diagnostic, stéthoscope*).
2. **CBOW** prédit le mot cible connaissant son contexte ; **Skip-Gram** prédit le contexte connaissant le mot cible. C'est du **SSL** car on utilise du texte brut non annoté en fabriquant automatiquement des paires (entrée, cible) pour apprendre des représentations transférables.
3. **Limite** : **un seul vecteur fixe par mot** (incapable de distinguer *avocat* fruit vs juriste selon la phrase). **BERT/GPT** utilisent la **self-attention** du Transformer pour calculer une représentation **contextuelle** qui dépend dynamiquement de tous les autres mots de la phrase.

</details>

---

### Exercice 7 — Architectures Transformer, SSL, Corpus, PEFT & Évaluation *(Cours 3)*
1. Pour chacune des 3 tâches suivantes, quelle famille Transformer (**Encoder-only**, **Decoder-only**, **Encoder-Decoder**) est naturellement adaptée et pourquoi ?
   (a) Classifier des articles par thématique ; (b) Traduire du français vers l'allemand ; (c) Générer la suite d'une histoire ou dialoguer.
2. Expliquez la différence entre **MLM** (BERT), **CLM** (GPT) et **ELECTRA** (adversarial SSL).
3. Pourquoi le filtrage des corpus web (ex. Common Crawl) est-il nécessaire, et quel risque pose un filtrage *excessif* ?
4. Pourquoi utiliser **PEFT (LoRA)** plutôt qu'un fine-tuning complet sur un grand modèle ?
5. Pourquoi la **perplexité** (évaluation intrinsèque) ne suffit-elle pas pour juger un PLM ? Et quel biais a été observé sur **LLM-as-a-judge** ?

<details>
<summary><strong>Corrigé Exercice 7</strong></summary>

1. (a) **Encoder-only** (BERT/CamemBERT) : attention bidirectionnelle, lit toute la séquence, conçu pour la compréhension/classification (NLU via `[CLS]`). (b) **Encoder-Decoder** (T5/mBART) : tâche seq2seq avec entrée $\neq$ sortie (cross-attention entre phrase source et cible). (c) **Decoder-only** (GPT/Llama/Mistral) : attention causale masquée, pré-entraîné en génération mot à mot (CLM).
2. **MLM** prédit ~15% de tokens masqués en contexte bidirectionnel ; **CLM** prédit chaque token à partir des précédents (unidirectionnel) ; **ELECTRA** entraîne un discriminateur sur *100% des tokens* à détecter ceux remplacés par un générateur.
3. Le web contient bruit, spam, doublons, pubs, contenus sensibles $\Rightarrow$ besoin d'identification de langue, filtrage heuristique/URL/ML et déduplication. **Risque d'un sur-filtrage** : éliminer les variétés linguistiques, dialectes ou sujets minoritaires (biais de représentation).
4. **PEFT / LoRA** gèle les poids du modèle de base et n'entraîne qu'un petit nombre de paramètres additionnels (matrices bas rang) $\Rightarrow$ coût mémoire/calcul réduit, meilleure portabilité, limite le surapprentissage (*overfitting*) et l'oubli catastrophique (*catastrophic forgetting*).
5. La **perplexité** dépend de la tokenisation et de $|V|$, est mal définie pour le MLM, et ne corrèle pas toujours avec la performance sur les tâches finales (extrinsèques). Pour **LLM-as-a-judge**, les juges LLM favorisent les réponses longues et grammaticalement propres **même lorsqu'elles contiennent des erreurs factuelles** (Wu & Aji, 2025).

</details>

---

### Exercice 8 — Syntaxe (Constituance vs Dépendances), Probing & Limites des PLM *(Cours 4)*
1. Donnez l'analyse en **dépendances** (tête $\rightarrow$ dépendant, avec `root`, `nsubj`, `obj`, `det`, `obl:mod`, `case`) de la phrase : *Jean tape la balle avec une batte.* Pourquoi l'analyse en dépendances est-elle particulièrement utile en extraction d'information ?
2. Qu'est-ce que le **Probing** (BERTology) et quelle hiérarchie de compétences linguistiques a-t-il mise en évidence dans les couches de BERT ?
3. Quelle différence entre **Probing** et **Interprétabilité mécanistique** (*activation patching*) ?
4. Que montre l'étude d'*Ethayarajh (2019)* sur les vecteurs contextuels de BERT, et que montre l'étude *EMNLP 2023* sur la gestion de l'ambiguïté par GPT-4 ?

<details>
<summary><strong>Corrigé Exercice 8</strong></summary>

1. **Dépendances** :
   - `root` $\rightarrow$ `tape`
   - `tape` $\xrightarrow{\text{nsubj}}$ `Jean`
   - `tape` $\xrightarrow{\text{obj}}$ `balle` (`balle` $\xrightarrow{\text{det}}$ `la`)
   - `tape` $\xrightarrow{\text{obl:mod}}$ `batte` (`batte` $\xrightarrow{\text{case}}$ `avec`, `batte` $\xrightarrow{\text{det}}$ `une`)
   - *Utilité en IE* : capture directement les relations grammaticales (ex. verbe $\rightarrow$ objet) quelle que soit la distance entre les mots ou les adjectifs/adverbes insérés (*Jean tape violemment la petite balle...*), contrairement aux n-grammes.
2. **Probing** : entraîner un classifieur linéaire simple sur les représentations des couches cachées gelées d'un PLM pour tester si une propriété linguistique y est encodée. Hiérarchie observée des couches basses vers hautes : **POS $\rightarrow$ syntaxe $\rightarrow$ rôles sémantiques $\rightarrow$ coréférence**.
3. Le **probing** teste *si* une information est présente dans une couche (corrélation) ; l'**interprétabilité mécanistique** (*activation patching*) cherche *quels composants précis* (têtes d'attention, circuits) effectuent causalement le calcul (ex. circuit IOI dans GPT-2).
4. **Ethayarajh (2019)** : les représentations sont plus contextuelles dans les couches hautes et sont **hyper-spécifiques au contexte** plutôt qu'un vecteur par sens du dictionnaire (même *« the »* varie énormément). **EMNLP 2023** : même GPT-4 ne produit des désambiguïsations correctes que dans **~32 % des cas** $\Rightarrow$ les PLM ne modélisent pas vraiment l'ambiguïté.

</details>

---

### Exercice 9 — Exploration de la tokenisation & des embeddings multilingues *(TP1)*
On charge le modèle `bert-base-multilingual-cased` (**mBERT**, WordPiece, $|V| \approx 119\,547$, $d = 768$) et on extrait sa matrice `word_embeddings` (couche 0).
1. Quelle est la dimension de cette matrice ? Que représentent les préfixes `##` (dans BERT/mBERT) et `Ġ` (dans RoBERTa), ainsi que les tokens `[CLS]`, `[SEP]`, `[MASK]`, `[UNK]` ?
2. Si on tokenise tout un lexique de mots anglais avec mBERT, quel type de sous-tokens retrouve-t-on parmi les plus fréquents ? Pourquoi les mots y sont-ils généralement plus découpés qu'avec `bert-base-uncased` ?
3. On calcule la similarité cosinus entre chaque mot anglais et sa traduction française (issue de `word2word`) dans la matrice `word_embeddings` de mBERT.
   - Rappelez la formule de la **similarité cosinus**.
   - À quels mots correspondent les paires ayant une similarité exactement égale à **1.0** ?
   - Quand on projette l'espace en 2D avec **UMAP**, observe-t-on que toutes les traductions EN/FR sont superposées dès la couche 0 ? Que conclure ?
4. Comment obtient-on la représentation vectorielle d'un mot découpé en plusieurs sous-tokens à la sortie de l'encodeur Transformer (couches cachées) ?

<details>
<summary><strong>Corrigé Exercice 9</strong></summary>

1. **Dimension** : $119\,547 \times 768$ ($|V| \times d$).
   - `##` (WordPiece / BERT) : indique un sous-token de **continuation** à l'intérieur d'un mot (non précédé d'un espace).
   - `Ġ` (Byte-level BPE / RoBERTa, GPT-2) : indique qu'un **espace** précède le token (début de mot).
   - `[CLS]` = token spécial en début de séquence (utilisé pour la classification) ; `[SEP]` = séparateur de phrases / fin de séquence ; `[MASK]` = token masqué pour le pré-entraînement MLM ; `[UNK]` = token hors vocabulaire.
2. **Sous-tokens les plus fréquents** : morphèmes / affixes fréquents (`##s`, `##ing`, `##ed`, `##er`, `##ly`, `##tion`…) et sous-chaînes courtes très courantes. Avec **mBERT**, le budget de vocabulaire est partagé entre ~100 langues (et sensible à la casse), donc moins de mots anglais complets entrent dans $|V|$ que dans `bert-base-uncased` $\Rightarrow$ découpage plus fin en sous-mots.
3. **Similarité cosinus & espace multilingue** :
   - $\cos(u, v) = \frac{u \cdot v}{\|u\|\,\|v\|}$.
   - **Similarité = 1.0** : les **mots identiques / cognats exacts** entre l'anglais et le français (ex. *animal, table, nation, orange*…), qui correspondent au **même sous-token** (donc au même vecteur) dans le vocabulaire partagé de mBERT !
   - **Projection UMAP (couche 0)** : **non**, les langues restent largement séparées en clusters distincts dans la couche d'embeddings initiale (qui est statique). L'alignement sémantique cross-lingue entre traductions non-cognates (*dog* $\leftrightarrow$ *chien*) est faible en couche 0 et se construit surtout dans les **couches cachées de l'encodeur** via la self-attention.
4. **Vecteur d'un mot multi-sous-tokens (couches cachées)** : passer la phrase dans le modèle avec `output_hidden_states=True`, repérer les indices des sous-tokens appartenant au mot cible (via `encoded.word_ids()`), **sommer les couches choisies** (ex. les 4 dernières `[-4, -3, -2, -1]` ou la dernière `[-1]`), puis faire la **moyenne** sur les sous-tokens du mot.

</details>

---

## Partie B — Extraits des Annales 100 % dans ton programme (Cours 1 à 4)

### Extrait 1 — Annale 2022–2023, Question 1 (Ambiguïtés & ChatGPT)
1. *Je manque de pièces pour payer le café.*
2. *Dans mon appartement, il y a une seule grande pièce.*
3. *J'ai cassé un vase. Il y avait des pièces partout.*
4. *Je suis allé voir une pièce hier avec une amie et elle était très ennuyeuse.*
- **(a)** Identifiez les ambiguïtés, le niveau linguistique et l'interprétation la plus plausible.
- **(b)** Combien de sens de *pièce* ? Donnez un synonyme ou hyperonyme (précisez) pour chaque sens.
- **(c)** ChatGPT répond sur *« On a skié dans la soupe ce weekend »* qu'il s'agit soit de skier dans une station où un restaurant propose de la soupe, soit dans une substance ressemblant à de la soupe. Est-ce exact ? Qu'est-ce que cela révèle ?

<details>
<summary><strong>Corrigé Extrait 1</strong></summary>

- **(a)** (1) **Lexicale** (*pièces* = monnaie, plus plausible via *payer*). (2) **Lexicale** (*pièce* = salle, via *appartement*). (3) **Lexicale / pragmatique** (*pièces* = morceaux du vase brisé, plus plausible via *cassé*, ou pièces de monnaie cachées). (4) **Lexicale** (*pièce* = pièce de théâtre, via *aller voir*) **+ Pragmatique / coréférence** (*elle* = la pièce ou l'amie ; la pièce est plus plausible).
- **(b)** **4 sens** : monnaie (*hyperonyme* : monnaie/argent), salle (*synonyme* : salle/chambre), morceau (*synonyme* : fragment/débris), œuvre théâtrale (*hyperonyme* : spectacle/œuvre dramatique).
- **(c)** **Faux !** *La soupe* au ski = expression idiomatique/lexicale pour une **neige lourde et fondante**. Révèle que le LLM génère un texte fluide et apparemment logique (« bullshit machine »), mais échoue sur la sémantique idiomatique/rare, les connaissances du monde incarnées et la gestion de l'ambiguïté.

</details>

---

### Extrait 2 — Annale 2024–2025, Question 1 (Niveaux linguistiques & Traduction)
Quels problèmes posent ces phrases à un système de traduction automatique (ex. FR $\rightarrow$ EN) ? Précisez les niveaux et ambiguïtés :
1. *Le vol de l'oiseau a été très rapide.*
2. *Jean regarde la lune avec ses jumelles.*
3. *Paul aime Marie et sa sœur.*
4. *Marie a jeté son sac sur le vase. Il a cassé.*
5. *J'ai fait porter les fleurs à Marie.*
6. *Michel voulait voyager avec René, mais il préférait son frère.*

<details>
<summary><strong>Corrigé Extrait 2</strong></summary>

1. **Lexicale (homonymie)** : *vol* = *flight* (plausible avec *oiseau*) vs *theft*.
2. **Lexicale** (*jumelles* = *binoculars* vs *twin sisters*) + **Syntaxique (PP-attachment)** (*avec ses jumelles* attaché à *regarde* vs *la lune*).
3. **Pragmatique/coréférence** (*sa* = de Paul $\rightarrow$ *his sister*, ou de Marie $\rightarrow$ *her sister* : l'anglais oblige à lever l'ambiguïté !) + **syntaxique** (portée de la coordination *et*).
4. **Pragmatique / coréférence** (*Il* = *sac* ou *vase* ; connaissances du monde $\Rightarrow$ *vase*, car fragile).
5. **Syntaxique / rôles sémantiques** (*à Marie* = destinataire *delivered to Marie* vs agent *made Marie carry*).
6. **Pragmatique / double coréférence** (*il* = Michel ou René ; *son* = frère de Michel ou de René $\Rightarrow$ 4 lectures).

</details>

---

### Extrait 3 — Annale 2022–2023 Q3(d) & Annale 2024–2025 Q3(d)-(e) (Comportement BERT / LLM)
1. **BERT `[MASK]`** : *« En 1952, alors que Grace Hopper supervisait la programmation de l'ordinateur UNIVAC chez Remington Rand, `[MASK]` et son équipe ont créé le premier compilateur. »* $\rightarrow$ `"Hopper"` (98%), `"lui"` (0.4%), `"elle"` (0.1%). Pourquoi ?
2. **Gemini en extraction** : sur un texte Wikipédia sur *Gabrielle Émilie Le Tonnelier, dite Émilie du Châtelet*, Gemini répond *« Gabrielle Émilie Le Tonnelier de Breteuil, marquise du Châtelet : la figure centrale... »*. Quel problème pour créer une base de données ? Et si on lui demande ensuite *« Qui a écrit les Principia Mathematica ? »* (il existe celui de Newton et celui de Russell), que va-t-il répondre et pourquoi ?

<details>
<summary><strong>Corrigé Extrait 3</strong></summary>

1. **`"Hopper"` (98%)** : self-attention bidirectionnelle sur le nom propre *Grace Hopper* + style encyclopédique Wikipédia (voire mémorisation de la phrase du pré-entraînement). **`"lui"` > `"elle"`** : **biais de genre** hérité du corpus de pré-entraînement (contexte *1952, programmation, ordinateur, compilateur* massivement associé au masculin + fréquence supérieure de *« lui et son équipe »*).
2. **Problèmes pour une BDD** : (a) **infidélité au texte** (ajoute *de Breteuil, marquise* issu de sa mémoire paramétrique de pré-entraînement) ; (b) **sortie texte libre non structurée** (commentaires en prose, besoin de post-processing / contraintes de génération). **Question suivante** : il répondra **Newton** en priorité, car dans le dialogue multi-tours la self-attention sur le contexte immédiat active fortement *« des Principia Mathematica de Newton »* mentionné dans le texte précédent.

</details>

---

## Partie C — Sujet Blanc Inédit 2026 (2h — Calibré 100 % Cours 1 à 4)

**Documents autorisés — 3 questions indépendantes**

### Question 1 (30 min) — Linguistique, Syntaxe & Ambiguïtés *(Cours 1 & 4)*
1. Analysez les ambiguïtés des 4 phrases suivantes (niveau linguistique, interprétations possibles, interprétation la plus plausible) :
   - (a) *La petite brise la glace.*
   - (b) *Elle a trouvé un livre sur le bureau de la directrice qui datait du XIXe siècle.*
   - (c) *Le secrétaire est dans le bureau.*
   - (d) *Quel génie ! Il a encore effacé toute la base de données.*
2. Donnez l'arbre de **dépendances** (relations principales) de la phrase : *Le chercheur analyse les données avec un algorithme.* En quoi cette représentation est-elle plus avantageuse qu'un modèle de bigrammes pour relier *analyse* et *données* ?
3. Rappelez ce que montrent les études récentes (EMNLP 2023) sur la capacité des LLM comme GPT-4 à gérer l'ambiguïté.

### Question 2 (45 min) — Tokenisation, Morphologie & Modèles statistiques *(Cours 2)*
1. Expliquez pourquoi les modèles neuronaux modernes n'utilisent ni les **mots entiers** ni les **caractères individuels** comme unités d'entrée, en reliant votre réponse à la **loi de Zipf**.
2. On entraîne un tokenizer **BPE** sur le mini-corpus : `("bas", 8), ("tasse", 5), ("masse", 4), ("basses", 3)`.
   - Effectuez les **3 premières fusions** BPE.
   - Tokenisez `"classe"` et `"tasses"` avec ces 3 règles.
   - Citez une **limite linguistique** connue des sous-tokenizers statistiques (ex. Llama2).
3. Expliquez la différence entre **lemmatisation** et **stemming**, puis entre **flexion** et **dérivation**.
4. Pourquoi la **PMI** brute pose-t-elle problème pour extraire des collocations sur Wikipédia, et comment y remédier ?

### Question 3 (45 min) — Chaîne d'un modèle de langue, Embeddings & Évaluation *(Cours 3 & 4)*
Une équipe souhaite développer un assistant TAL en français pour un hôpital, avec deux usages :
- **Usage 1** : classer automatiquement des comptes rendus cliniques par spécialité médicale (cardiologie, neurologie, etc.).
- **Usage 2** : rédiger un résumé vulgarisé du compte rendu destiné au patient.

1. Pourquoi des **embeddings statiques** (Word2Vec / GloVe) sont-ils limités pour comprendre des textes médicaux ? Expliquez brièvement le principe de Word2Vec (CBOW vs Skip-Gram) et ce qu'apporte la **self-attention** du Transformer.
2. Pour chacun des 2 usages, quelle **famille d'architecture Transformer** recommandez-vous (Encoder-only, Decoder-only, Encoder-Decoder) ? Justifiez.
3. Les termes médicaux français étant rares dans un corpus web générique, quel type de pré-entraînement intermédiaire (**PTS vs CPT**) recommandez-vous ? Quelles étapes de préparation de corpus et quelles précautions éthiques/légales faut-il prendre ?
4. Pour adapter un grand modèle à l'Usage 2 avec un budget GPU limité, comparez **Fine-tuning complet**, **PEFT (LoRA)** et **Prompting (In-Context Learning)**. Quel rôle joue le **post-training (Instruction Tuning / RLHF)** ?
5. Pourquoi ne faut-il pas se contenter de la **perplexité** (ou d'un **LLM-as-a-judge** seul) pour évaluer l'Usage 2 ? Comment investiguer si le modèle encode bien les relations syntaxiques/médicales dans ses couches internes ?

---

<details>
<summary><strong>Corrigé complet du Sujet Blanc 2026</strong></summary>

#### Question 1
1. **(a)** **Morpho-syntaxique (POS) + lexicale** : *brise* (nom « vent » vs verbe « casser »), *glace* (verbe « geler » vs nom « miroir / eau gelée »), *petite* (adjectif vs nom « petite fille »), *la* (déterminant vs pronom). Deux lectures : *La petite [brise] [la] [glace]* (« le petit vent la gèle ») vs *[La petite] [brise] [la glace]* (« la petite fille casse le miroir / détend l'atmosphère » — locution figée, très plausible).
   **(b)** **Syntaxique (rattachement de relative)** : *qui datait du XIXe siècle* peut se rattacher à *un livre*, *le bureau* ou *la directrice* (biologiquement exclu par connaissances du monde ; *livre* ou *bureau* plausibles).
   **(c)** **Lexicale (polysémie/homonymie)** : *secrétaire* (personne vs meuble) et *bureau* (salle vs meuble vs organisation). Plus plausible : la personne dans la salle (ou le meuble dans la salle).
   **(d)** **Pragmatique (ironie)** : éloge littéral contredit par l'erreur catastrophique.
2. **Dépendances** : `root -> analyse`, `analyse -nsubj-> chercheur (-det-> Le)`, `analyse -obj-> données (-det-> les)`, `analyse -obl:mod-> algorithme (-case-> avec, -det-> un)`. **Avantage vs bigrammes** : relie directement le verbe à son objet indépendamment des mots intercalés (ex. *analyse attentivement les nombreuses données*), alors que les bigrammes ne voient que 2 mots adjacents.
3. **EMNLP 2023** : même GPT-4 ne produit des désambiguïsations correctes que dans **~32 % des cas**, montrant que les PLM ne modélisent pas véritablement l'ambiguïté (souvent ils choisissent une seule lecture ou confondent « peut signifier » et « signifie uniquement »).

#### Question 2
1. **Loi de Zipf** ($f \propto 1/r$) : vocabulaire immense avec une queue longue de mots rares $\Rightarrow$ au niveau **mot**, explosion de la matrice d'embeddings ($|V|\times d$) et du softmax, incapacité à gérer néologismes/fautes (`[UNK]`). Au niveau **caractère**, vocabulaire petit mais séquences beaucoup trop longues (explosion computationnelle + capture mal les régularités linguistiques). $\Rightarrow$ Solution : **sous-mots** ($|V| \approx 30\text{k--}150\text{k}$).
2. **BPE** sur `(b a s, 8), (t a s s e, 5), (m a s s e, 4), (b a s s e s, 3)` :
   - **Étape 1** : `(a, s)` = $8+5+4+3 = \mathbf{20}$ (devant `(s,s)=12`, `(s,e)=12`, `(b,a)=11`). $\Rightarrow$ `("a","s")->"as"`. Corpus : `(b as, 8), (t as s e, 5), (m as s e, 4), (b as s e s, 3)`.
   - **Étape 2** : `(as, s)` = $5+4+3 = \mathbf{12}$ ; `(s, e)` = $5+4+3 = \mathbf{12}$ (égalité ; choisissons `("as","s")->"ass"`). Corpus : `(b as, 8), (t ass e, 5), (m ass e, 4), (b ass e s, 3)`.
   - **Étape 3** : `(ass, e)` = $5+4+3 = \mathbf{12}$ (devant `(b,as)=8`). $\Rightarrow$ `("ass","e")->"asse"`. Corpus : `(b as, 8), (t asse, 5), (m asse, 4), (b asse s, 3)`.
   - **Tokenisation** : `"classe"` $\rightarrow$ `[[UNK], [UNK], asse]` (`c`, `l` inconnus) ; `"tasses"` $\rightarrow$ `[t, asse, s]`.
   - **Limite linguistique** : découpages purement statistiques sans lien avec la vraie morphologie (ex. Llama2 découpe *anticonstitutionnel* en `'ant', 'icon', 'st', 'itution', 'nel'`), dépendants du corpus d'entraînement.
3. **Lemmatisation** (forme canonique / dictionnaire, respecte la morphologie) vs **stemming** (troncature grossière de la fin des mots). **Flexion** (genre, nombre, conjugaison : même lemme et même catégorie) vs **dérivation** (affixe créant un nouveau lemme, changeant le sens ou la catégorie lexicale).
4. La **PMI** surestime les paires très rares (un hapax a une PMI maximale) $\Rightarrow$ fixer un **seuil de fréquence minimale** (ou utiliser $t$-test / $\chi^2$).

#### Question 3
1. **Limite Word2Vec/GloVe** : 1 seul vecteur fixe par mot (ne gère pas la polysémie selon le contexte, ex. *tension* artérielle vs psychologique). **CBOW** prédit le mot cible depuis son contexte ; **Skip-Gram** prédit le contexte depuis le mot cible. La **self-attention** (multi-head + positional encoding) recalcule pour chaque mot une représentation contextuelle intégrant directement tous les autres mots de la phrase.
2. **Usage 1 (classification)** : **Encoder-only** (ex. CamemBERT / FlauBERT) — bidirectionnel, conçu pour la NLU (classification via `[CLS]`). **Usage 2 (résumé vulgarisé)** : **Encoder-Decoder** (mBART, mT5, BARThez — adapté au seq2seq entrée $\neq$ sortie via cross-attention) ou **Decoder-only** (Mistral/Llama instruit — génération fluide).
3. **CPT (*Continual Pretraining*)** préférable au PTS (repart d'un modèle français existant et poursuit le pré-entraînement sur des textes médicaux, bien moins coûteux en données/calcul). **Étapes corpus** : collecte, filtrage (langue, qualité, bruit), déduplication, standardisation, revue. **Éthique/légal** : anonymisation stricte des données patients (secret médical / RGPD), licences des articles médicaux, surveillance des biais, empreinte carbone.
4. **Fine-tuning complet** (met à jour tous les poids : coûteux en GPU, risque d'overfitting/forgetting) vs **PEFT / LoRA** (gèle le modèle de base et entraîne des matrices bas rang : **recommandé sur GPU limité**, portable, moins d'overfitting) vs **Prompting / ICL** (0 coût d'entraînement mais sensible au prompt, moins spécialisé, nécessite post-traitement). **Post-training** : *Instruction Tuning* rend le modèle apte à suivre des consignes variées en 0-shot ; *RLHF* (via reward model sur préférences humaines) l'aligne pour produire des résumés clairs, sûrs et utiles au patient.
5. **Évaluation** : la **perplexité** (intrinsèque) ne garantit ni la qualité clinique ni la fidélité factuelle d'un résumé ; **LLM-as-a-judge** favorise les réponses longues/fluides même avec des **erreurs factuelles** (dangereux en médecine !) $\Rightarrow$ indispensable d'avoir une **évaluation extrinsèque + experts médecins + analyse qualitative** (détection d'hallucinations). **Investigation interne** : **Probing** (classifieur linéaire sur les couches cachées pour vérifier si la syntaxe/sémantique médicale est encodée) ou **interprétabilité mécanistique** (activation patching / analyse des têtes d'attention).

</details>
