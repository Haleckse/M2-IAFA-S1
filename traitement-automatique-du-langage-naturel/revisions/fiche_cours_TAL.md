# Fiche de Révision Officielle — TAL (M2 IAFA)
### Périmètre exact : Cours 1 à 4 (+ TP1) — **Documents autorisés à l'examen**

> **Mode d'emploi le jour J :** Cette fiche couvre **100 % des notions des Cours 1 à 4**, structurée par thème avec les formules exactes, tableaux comparatifs, exemples du cours et réflexes de rédaction. *(Tout ce qui relevait de chapitres hors programme dans les vieilles annales a été retiré pour aller droit à l'essentiel.)*

---

## 1. Introduction au TAL & Niveaux d'analyse linguistique *(Cours 1 & Cours 4)*

### 1.1 Enjeux, applications et difficultés du langage naturel
- **TAL (NLP / Computational Linguistics)** : 2 angles — *NLP* (ingénierie, tâches, évaluation expérimentale) vs *Linguistique computationnelle* (science, modèles explicatifs).
- **Applications** : extraction d'information, analyse d'opinions/biais, réponse aux questions (ex. IBM Watson / Jeopardy!), traduction automatique (DeepL, Linguee), résumé (extractif vs abstractif), détection de *fake news*, dialogue, construction d'ontologies ; et aujourd'hui les LLM comme médiation universelle.
- **Pourquoi le langage est difficile à automatiser ?**
  1. **Formes équivalentes pour un même sens** : *L'aspirine traite le mal de tête* $\equiv$ *L'acide acétylsalicylique soigne les céphalées* $\rightarrow$ besoin de normaliser.
  2. **Ambiguïtés à tous les niveaux** (*Le médecin traite le patient de tous les noms*).
  3. **Implicite, inférence et connaissances du monde** (*Le café est un meilleur médicament que le chocolat. Il guérit le mal de tête.* $\Rightarrow$ `Il` = café + causalité + implicite que le chocolat ne guérit pas).
  4. **Segmentation en unités** (*la ligne Bordeaux Saint-Jean-Mont-de-Marsan*), **locutions** (*jeter l'éponge*), **entités nommées** (*Le facteur Cheval*, *Une journée en enfer*), **langue non standard** (*j'croibi1k G1 pb*), **néologismes / emprunts** (*biopic, tweet*).
  5. **Loi de Zipf** : beaucoup de phénomènes rares (queue longue).
- **Discipline empirique & impacts sociétaux** :
  - Importance des corpus (représentativité), des annotations humaines, de l'**analyse qualitative** des erreurs et de la **diversité des langues** (*WALS* — attention à la domination de l'anglais).
  - **Enjeux éthiques** : forte **empreinte carbone**, accentuation de **biais sociaux**, exclusion de populations/langues minoritaires, surveillance / données personnelles, perte de compétences humaines (*dette cognitive*).

### 1.2 Les 5 niveaux d'analyse linguistique & Diagnostic d'ambiguïtés

| Niveau | Objet d'étude | Exemples clés du cours |
| :--- | :--- | :--- |
| **Phonologie** | Sons (oral, langue non standard) | Homophones : *vers / ver / vert / verre* ; *fruits confits / qu'on fit* |
| **Morphologie & Lexique** | Forme interne des mots & sens individuel | Homonymes/homographes (*car*, *vol*, *avocat*, *pièce*, *secrétaire*, *bureau*, *bats*), polysémie |
| **Syntaxe** | Catégories grammaticales (POS) et structure hiérarchique de la phrase | POS (*La petite **brise** la **glace***), rattachement prépositionnel (*Jean tape l'homme **avec un chapeau*** / *Mon frère a séduit la jeune fille **avec des fleurs*** / *Groucho Marx : shot an elephant **in my pajamas***), rôle sujet/objet (*Le poulet est prêt à manger*) |
| **Sémantique** | Sens littéral **en isolation** (lexicale + compositionnelle) | Portée des quantifieurs (*Toutes les 10 minutes, un homme se fait renverser... Il commence à en avoir assez*), *Aucun étudiant n'a réussi son examen* |
| **Pragmatique & Discours** | Sens **en contexte** (discours, situation, connaissances du monde) | **Coréférence/anaphore** (*Quand Jeanne a aperçu Marie, **elle** n'était pas seule* ; *Barack est le mari de Michelle. Son bureau est ovale* ; *Trump appela Giuliani. L'avocat arriva...*), **ironie** (*Excellent SAV : à part la lenteur... rien à redire*), **implicature**, cohérence (*Matignon $\rightarrow$ le perron*) |

> **Méthode examen pour une question d'ambiguïté :** (1) Nommer le **niveau** précis, (2) Donner les **interprétations concurrentes**, (3) Justifier la plus plausible (contexte / connaissances du monde) et, si on parle de **traduction**, expliquer pourquoi la langue cible force à choisir (*vol* $\rightarrow$ *flight* vs *theft* ; *sa sœur* $\rightarrow$ *his* vs *her*).

### 1.3 Catégories morpho-syntaxiques (POS) & Syntaxe *(Cours 4)*
- **Classes de mots (POS)** :
  - **Classes fermées** (peu de créations) : déterminants, pronoms, prépositions, conjonctions.
  - **Classes ouvertes** (productives) : noms, verbes, adjectifs, adverbes. *(Cas particuliers : nombres, interjections).*
- **Éiquetage POS (POS tagging)** : étape de pré-traitement qui détermine le lemme (*brise* = nom vs verbe *briser*) et conditionne l'analyse syntaxique. Standard multilingue : **Universal Dependencies (UD)**.
- **Grammaticalité $\neq$ vérité $\neq$ compréhensibilité $\neq$ contexte** :
  - *Cette phrase a mangé mon idée verte sans couleur qui dormait furieusement* = **grammaticalement correcte**, mais sémantiquement absurde.
- **Deux représentations syntaxiques** :
  1. **Grammaire de constituants** : regroupe les mots substituables en **syntagmes** (*phrases* en anglais : GN/NP, GV/VP, GP/PP, AdjP) sous forme d'arbre hiérarchique.
  2. **Grammaire de dépendances (UD / SpaCy)** : relations grammaticales binaires sous forme d'**arcs dirigés étiquetés de la tête vers le dépendant** (`nsubj`, `obj`, `det`, `obl:mod`, `case`) avec un nœud racine (`root`).
     - *Avantages* : encode directement les arguments du verbe (utile pour l'**extraction d'information** : abstraire le lien *Jean – tape – balle* même avec des adjectifs/relatives insérés), gère les langues à ordre de mots libre, facilite la compositionnalité.

---

## 2. Mots, Tokenisation, Morphologie & Modèles n-grammes *(Cours 2)*

### 2.1 Tokenisation en mots, segmentation en phrases & Loi de Zipf
- **Qu'est-ce qu'un mot ?** Difficile à définir par espaces/ponctuation seuls :
  - Apostrophes (*l'arrêt*, *aujourd'hui*, *I don't know*), tirets (*New-York*, *est-il*, *Paris-Toulouse*).
  - Expressions multi-mots (*in spite of*, *pomme de terre*, *San Francisco*).
  - Langues sans espaces (mandarin), mots composés géants (allemand), langues **agglutinantes** (finnois *talo-i-ssa-ni* = maison+pluriel+dans+mes, turc, basque).
- **Segmentation en phrases** : le point `.` est très ambigu (**47 % des points dans le Wall Street Journal sont des abréviations** : *oct.*, *M.*, *U.E.*, plus décimales, ellipses `...`, emails) $\Rightarrow$ besoin du contexte.
- **Loi de Zipf** : la fréquence des types de mots suit une loi exponentielle inversement proportionnelle au rang :
  $$f(r) \propto \frac{1}{r} \qquad (\text{droite en échelle log-log})$$
  - **Conséquence** : vocabulaire d'une langue $\approx 500\text{k--}2\text{M}$ mots (+ noms propres, fautes, néologismes, multilingue), mais **l'immense majorité des mots sont rares** $\Rightarrow$ explosion de la matrice d'embeddings ($|V| \times d$) et de la couche softmax, mauvaise utilisation des paramètres.

### 2.2 Normalisation, Informativité (TF-IDF) & Associations lexicales (PMI)
- **Normalisation** :
  - **Lemmatisation** : ramène au lemme (entrée de dictionnaire : *étaient* $\rightarrow$ *être*, *associatives* $\rightarrow$ *associatif*). Attention aux ambiguïtés (*suis* = être/suivre, *étais* = être/étayer, *USA* vs *usa*).
  - **Stemming** : tronque brutalement la fin des mots (*rarities* $\rightarrow$ *rariti*). Adapté à l'anglais, moins aux langues morphologiquement riches.
  - **Mots-outils (stopwords)** : mots fonctionnels fréquents (*le, de, et...*). Les supprimer réduit le vocabulaire, **mais attention selon l'application** (ex. négations).
- **TF-IDF** (un mot important est fréquent dans le document, mais rare dans le reste du corpus) :
  $$\text{TF}(t,d) = \frac{\text{occurrences de } t \text{ dans } d}{\text{nb total de tokens dans } d}, \qquad \text{IDF}(t) = \log\left(\frac{\text{nb total de documents}}{\text{nb de documents contenant } t}\right), \qquad \text{TF-IDF} = \text{TF} \times \text{IDF}$$
- **Information Mutuelle Pointwise (PMI)** (détection de collocations sur un corpus de taille $N$) :
  $$\text{PMI}(w_1, w_2) = \log \frac{P(w_1, w_2)}{P(w_1)\,P(w_2)} \approx \log \frac{c(w_1, w_2) \times N}{c(w_1) \times c(w_2)}$$
  - **Piège classique** : la PMI **surestime fortement les collocations rares** (ex. deux mots apparaissant 1 seule fois ensemble).
  - **Solution** : imposer un **seuil de fréquence minimale** (ex. $\ge 150$ sur Wikipédia $\rightarrow$ *Voie lactée*, *Arabie saoudite*, *acides aminés*) ou utiliser un test statistique ($t$-test, $\chi^2$).

### 2.3 Sous-tokenisation (Subword Tokenization)

Compromis entre **mots** (vocabulaire trop grand, `[UNK]`) et **caractères** (séquences trop longues $\rightarrow$ explosion de calculs, ne capture pas les régularités linguistiques). Taille cible typique : $|V| \approx 30\text{k--}150\text{k}$.

**Étapes préalables** : (1) Normalisation (minuscules, espaces, unicode) $\rightarrow$ (2) Pré-tokenisation (split en mots selon espaces/ponctuation ; ex. GPT-2 encode l'espace par `Ġ`, T5 par `_`).

| Algorithme | Sens | Critère d'apprentissage | Inférence / Spécificités | Modèles |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** (*Byte-Pair Encoding*) | Bottom-up | Part des caractères, compte les paires adjacentes, **fusionne la paire la plus fréquente**, répète jusqu'à $|V|$. | Applique les **règles de fusion dans l'ordre appris**. **Byte-level BPE** : base = octets $\Rightarrow$ **0 `[UNK]`** ! | GPT-2/3/4, RoBERTa, Llama |
| **WordPiece** | Bottom-up | Comme BPE, mais fusionne la paire avec la **meilleure information mutuelle** ($\frac{\text{freq}(a,b)}{\text{freq}(a)\cdot\text{freq}(b)}$ : évite de fusionner deux sous-tokens très fréquents séparément). | Token `[UNK]` au niveau du **mot entier** (ex. `"mug"` $\rightarrow$ `"[UNK]"` si `m` absent, alors que BPE donne `["[UNK]", "ug"]`). | BERT, FlauBERT |
| **Unigram** | Top-down | Part d'un grand vocabulaire initial, estime un modèle unigramme, **supprime itérativement les $k\%$ (ex. 20%) sous-mots qui augmentent le moins la loss** (garde tous les caractères). | Choisit la décomposition maximisant le **produit des probabilités** (ou échantillonne : *subword regularization*). | ALBERT, T5, mBART |
| **SentencePiece** | Framework | Ne sépare pas sur les espaces (encode l'espace `_`), combinable avec BPE ou Unigram. | Indépendant de la langue (chinois/japonais), **détokenisation exacte facile**. | T5, Llama, CamemBERT |

- **Limites des sous-tokenizers** : **dépendent du corpus d'entraînement**, variables d'un modèle à l'autre, **aucun lien garanti avec la vraie morphologie** (ex. Llama2 découpe *anticonstitutionnel* en `'ant', 'icon', 'st', 'itution', 'nel'` $\rightarrow$ relie à fourmi et icône en anglais !).

### 2.4 Morphologie & Compositionnalité
- **Morphologie** (structure interne des mots) :
  - **Mot simple** vs **mot construit** (par **dérivation** ou **composition**).
  - **Flexion (inflection)** : conjugaison, genre, nombre — **ne change pas la catégorie ni le lemme** (*affixes agglutinants* = 1 trait grammatical ex. `-s`, turc `ev-ler` ; *désinences* = plusieurs traits ex. latin `fec-erunt` ; *affixes de classe* bantous).
  - **Dérivation** : ajoute un affixe pour **former un nouveau lemme**, changeant le sens (*affixes sémantiques* : `dé-faire`, `re-faire`, `jaun-asse`, interfixe `ferm-et-ure`) ou la catégorie (*affixes lexicaux* : `habile-ment` ADJ$\rightarrow$ADV, `habile-té` ADJ$\rightarrow$NOM). **Empilable et productive** (*prompt-er*, *extrême-droit-isation*).
  - **Autres formations** : **composition** (racines gréco-latines *anthropo-logie* ou mots assemblés *timbre-poste*, *savoir-vivre*), **emprunts** (*clash, scanner*), **mots-valises** (*Franglais, alicament*), morphologie non linéaire (hébreu), réduplication.
  - **Diversité (WALS)** : l'anglais n'est pas représentatif des langues du monde !
- **Compositionnalité** (le sens global est-il prédictible depuis les parties ?) :
  $$\underbrace{\text{Expressions compositionnelles}}_{\text{voiture rouge, manger une pomme}} \quad > \quad \underbrace{\text{Collocations (semi-figées)}}_{\text{amour fou, fièvre de cheval, prendre une décision}} \quad > \quad \underbrace{\text{Mots composés / Locutions / Idiomes}}_{\text{chêne vert, casser sa pipe, avoir le cœur gros}}$$

### 2.5 Modèles de langage (LM) n-grammes
- **Objectif** : attribuer une probabilité à une séquence $P(w_1, \dots, w_n) = \prod_{i=1}^{n} P(w_i \mid w_1, \dots, w_{i-1})$.
- **Usages** : correction orthographique, traduction (*vents forts* > *vents hauts*), reconnaissance de parole, génération.
- **Hypothèse markovienne** (tronquer le contexte pour pouvoir estimer les probabilités) :
  - **Unigramme** : $P(w_1 \dots w_n) \approx \prod_i P(w_i)$ (sac de mots, sans ordre).
  - **Bigramme** : $P(w_i \mid w_1 \dots w_{i-1}) \approx P(w_i \mid w_{i-1})$.
  - **Trigramme** : $P(w_i \mid w_1 \dots w_{i-1}) \approx P(w_i \mid w_{i-2}, w_{i-1})$.
- **Limites** : devient trop lourd et trop creux (*sparsity*) dès que $n$ augmente, cohérence locale seulement $\Rightarrow$ les **modèles neuronaux** généralisent en approximant $p(x_t \mid x_1, \dots, x_{t-1})$ sur un long contexte.

---

## 3. Embeddings, Transformers & Chaîne complète d'un PLM *(Cours 3)*

### 3.1 Sémantique lexicale, Hypothèse distributionnelle & Embeddings statiques
- **Sémantique** = lexicale (mots) + compositionnelle (phrases) ; traite le sens **en isolation** (vs pragmatique = en usage).
- **Synonymie** (relation binaire stricte, substituable partout — rare en pratique) vs **Similarité** (continue, entre sens : *avocat$_1$* $\sim$ *juriste*, *avocat$_2$* $\sim$ *mangue*).
- **Limites des thésaurus (WordNet)** : n'existe pas pour toutes les langues, problèmes de couverture (**rappel** : mots/liens/domaines manquants), mal adapté aux verbes/adjectifs, bruit (**précision**) si semi-automatique.
- **Hypothèse distributionnelle** : *« You shall know a word by the company it keeps »* (Firth 1957 ; Harris 1954). On induit le sens d'un mot à partir de ses contextes.
- **Lien contexte $\leftrightarrow$ type de similarité** :
  - **Fenêtre étroite / relations de dépendance** $\Rightarrow$ **similarité stricte** (synonymes, co-hyponymes : *médecin $\leftrightarrow$ docteur, chirurgien*).
  - **Fenêtre large / documents** $\Rightarrow$ **similarité associative / thématique** (*médecin $\leftrightarrow$ malade, hôpital, stéthoscope*).
- **Représentations** : vecteurs sparses (matrice co-occurrences) $\rightarrow$ vecteurs denses statiques (SVD) $\rightarrow$ **Embeddings neuronaux statiques** ($v_i \in \mathbb{R}^d$, $d \approx 50\text{--}1000$, matrice $|V|\times d$) :
  - **Word2Vec (2013)** : **CBOW** (prédire le mot cible depuis le contexte) vs **Skip-Gram** (prédire le contexte depuis le mot cible) — 1re forme de *Self-Supervised Learning* + *transfert*.
  - **GloVe (2014)**, **FastText (2016)** (intègre sous-mots/caractères).
  - **Calcul d'analogies** : $\vec{a} - \vec{b} \approx \vec{c} - \vec{d}$, ex. $\vec{\text{queen}} \approx \vec{\text{king}} - \vec{\text{man}} + \vec{\text{woman}}$, cherché par $\arg\max_{d' \in V} \cos(d', c - a + b)$.
- **Limite majeure des embeddings statiques** : **une seule représentation fixe par mot** (ne gère pas la polysémie / le contexte !).
- **Solutions** : sous-mots, vecteurs par sens, puis **embeddings contextuels** : **ELMo (2018)** (bi-LSTM, next-word prediction) $\rightarrow$ **Transformers (GPT 2018, BERT 2019)**.

### 3.2 Architecture Transformer & Les 3 familles de PLM
- **Évolution** : RNN Seq2Seq (vecteur contexte fixe) $\rightarrow$ RNN + **Cross-Attention** (Bahdanau 2015, Luong 2015 : aligne l'état du décodeur sur les états pertinents de l'encodeur) $\rightarrow$ **Transformer** (*Attention is All You Need*, Vaswani et al. 2017 : plus de RNN !).
- **Briques essentielles du Transformer** :
  - **Self-Attention** : chaque token interagit directement avec tous les autres tokens de la séquence (encodage contextuel riche ; masquée dans le décodeur).
  - **Multi-Head Attention** : plusieurs mécanismes d'attention en parallèle puis concaténés (chaque tête capture un type de relation différent).
  - **Positional Encoding** : injecte l'ordre des mots (fixé ou appris), car la self-attention seule est invariante par permutation.
  - **Non-linéarités (FFN) + Connexions résiduelles + Layer Normalization**.

| Architecture | Attention | Pré-entraînement | Usages principaux | Exemples |
| :--- | :--- | :--- | :--- | :--- |
| **Encoder-only** | Bidirectionnelle (lit tout l'input d'un coup) | **MLM** (+ NSP, ou discriminateur) | **NLU** : classification de tokens, segments ou paires de segments (token `[CLS]`) | BERT, RoBERTa, CamemBERT, FlauBERT, ELECTRA |
| **Decoder-only** | Unidirectionnelle (*masked self-attention*) | **CLM** (*Next Token Prediction*) | **NLG** : génération mot à mot, dialogue, prompting 0/few-shot (et NLU via GPT-1 FT ou GPT-2+ prompting) | GPT-1/2/3/4, Llama, Mistral, Claude, Gemini |
| **Encoder-Decoder** | Bidir. (enc) + Causale + Cross-att (dec) | **Seq2SeqLM** (débruitage / span masking) | **Seq2Seq** (entrée $\neq$ sortie) : traduction, résumé, multi-tâches par préfixe | T5, mT5, BART, mBART |

### 3.3 Self-Supervised Learning (SSL) & Pré-entraînement
- **Définition SSL** : apprendre des connaissances générales sur la langue à partir de **données brutes non annotées** via une **tâche auxiliaire artificielle** générant ses propres pseudo-labels.
  - **SSL $\neq$ non supervisé** (SSL a bien une supervision automatique pour apprendre des représentations, pas juste trouver des clusters).
  - **SSL $\neq$ semi-supervisé** (pas d'annotations humaines pour une tâche cible spécifique ; vise des connaissances universelles).
- **Les 4 types de SSL** (Kalyan et al., 2022) :
  1. **Générative** : **CLM** (prédire le mot suivant : GPT), **MLM** (prédire un mot masqué : BERT), **Seq2SeqLM** (régénérer une entrée perturbée : T5, BART).
  2. **Contrastive** : apprendre par comparaison (ex. **NSP** *Next Sentence Prediction* dans BERT, **MirrorBERT** avec data augmentation).
  3. **Adversariale** : **ELECTRA** — un générateur remplace des tokens et un **discriminateur** prédit pour *chaque* token s'il est original ou remplacé.
  4. **Hybride** : combine plusieurs objectifs (ex. **BERT** = MLM + NSP).
- **Corpus de pré-entraînement** :
  - **Générique** (langue universelle) vs **Spécifique au domaine** (médical, bio, finance…).
  - **Curés / Haute qualité** (livres, arXiv, GitHub, Wikipédia — ex. *The Pile*, 97.4% anglais : qualité mais taille limitée et problèmes de licences/copyright) vs **Pages Web** (*Common Crawl, C4, RefinedWeb, mC4, CulturaX* : immense et multilingue mais très bruité).
  - **5 étapes de préparation** : (1) Collecte $\rightarrow$ (2) **Filtrage** (identification de langue, heuristiques ponctuation/mots bannis, filtrage URL, classifieur ML de qualité) $\rightarrow$ (3) **Déduplication** $\rightarrow$ (4) Standardisation $\rightarrow$ (5) Revue.
  - **Pièges / Limites** : trop de filtrage biaise contre les minorités ; domination du web/anglais ; données obsolètes ; manque de transparence ; procès sur les licences/droits d'auteur.
- **PTS (*Pretraining from Scratch*)** (poids aléatoires, très coûteux) vs **CPT (*Continual Pretraining*)** (poursuivre le pré-entraînement d'un PLM existant sur un domaine ou une langue cible).

### 3.4 Chaîne complète, Transfert & Post-Training *(Cours 1 slide 42 & Cours 3)*

```
Données ─► [Filtrage] ─► Pretraining (SSL)  [Très coûteux]
                               │
         ┌─────────────────────┴─────────────────────┐
         ▼                                           ▼
   Fine-tuning (données spécifiques)          Post-training (préférences)
   • Complet (tous les poids)                 • Instruction Tuning (T5, Flan)
   • PEFT (LoRA, Prefix/Prompt tuning)        • RLHF / DPO (alignement humain)
         │                                           │
         └───────────────► Prompting / In-Context Learning (0/few-shot)
                                      │
                           Génération + Post-processing [Peu coûteux]
```

- **Fine-tuning complet** : garde le PLM, ajoute une tête spécifique, met à jour **tous les paramètres** $\Rightarrow$ réduit fortement la quantité de données annotées nécessaires.
- **PEFT (*Parameter-Efficient Fine-Tuning*)** : on **gèle (*freeze*)** le modèle de base et on entraîne uniquement un petit jeu de paramètres additionnels (ex. **LoRA** = *Low-Rank Adaptation*, **Prompt/Prefix tuning**). **Avantages** : coût réduit, portabilité, limite l'*overfitting* et le *catastrophic forgetting*.
- **Prompting / In-Context Learning** : pas de ré-entraînement, tout passe par la requête (0-shot ou few-shot) ; nécessite de bien formuler le prompt et de nettoyer/structurer la sortie.
- **Post-training** :
  - **Instruction Tuning** : entraîner sur une grande diversité de tâches décrites en langue naturelle (Flan, xP3, Natural Instructions) $\Rightarrow$ améliore la généralisation 0-shot et rend le modèle plus coopératif.
  - **RLHF** (*Reinforcement Learning from Human Feedback*, InstructGPT/ChatGPT) : (1) des humains comparent des sorties du modèle $\rightarrow$ (2) entraînement d'un modèle de récompense (*reward model*) $\rightarrow$ (3) optimisation du LLM par RL pour aligner la génération avec les préférences humaines. *(Variante mentionnée en Cours 4 : **DPO**, Direct Preference Optimization).*

### 3.5 Évaluation des PLM *(Cours 3)*
- **Évaluation intrinsèque** : **perplexité**, entropie croisée, **BPC** (*bits-per-character*).
  - *Limites* : dépend de la tokenisation et de $|V|$, mal définie pour le MLM, **pas de corrélation claire** entre basse perplexité et bonne performance sur les tâches aval.
- **Évaluation extrinsèque** : tester sur des tâches réelles via des **benchmarks** :
  - NLU : **GLUE** (limites : biais, manque d'exhaustivité, sur-représentation de l'anglais, **contamination des données**).
  - NLG / Génératifs : encore plus dur car infinité de réponses valides ! QCM (**MMMU**), méga-benchmarks (**BIG-Bench**, **MegaBench**), préférences humaines (**Chatbot Arena** — coûteux), **LLM-as-a-judge** (*biais critique : des réponses factuellement fausses mais longues et bien écrites sont mieux notées que des réponses courtes ou avec fautes de grammaire*, Wu & Aji 2025).
- **Bonnes pratiques** : concevoir l'évaluation **avant** l'implémentation, construire des **baselines / systèmes de référence**, recourir à des experts métier, ne pas juger sur quelques exemples tirés au hasard.

---

## 4. Compétences linguistiques, Interprétabilité & Limites des PLM *(Cours 4)*

### 4.1 Représentations contextuelles internes
- Étude *Ethayarajh (EMNLP 2019)* sur BERT, ELMo et GPT-2 :
  - Au lieu d'apprendre « 1 vecteur par sens du dictionnaire », les PLM créent des **représentations hyper-spécifiques au contexte** (même des mots peu polysémiques comme *« the »* ont des vecteurs très variés).
  - **Les couches hautes** produisent des représentations **plus contextuelles** que les couches basses.
  - BERT et GPT différencient mieux des mots apparaissant dans une même phrase qu'ELMo.

### 4.2 Comment investiguer ce qu'un PLM a appris ? *(BERTology)*
1. **Probing (Prédiction)** : entraîner un classifieur linéaire simple (*probe*) sur les représentations des couches cachées pour une tâche linguistique (POS, syntaxe, rôles sémantiques, coréférence). Si le *probe* réussit, l'information est encodée dans cette couche.
   - *Résultat classique* : hiérarchie rappelant le pipeline TAL dans les couches : **POS $\rightarrow$ syntaxe $\rightarrow$ rôles sémantiques $\rightarrow$ coréférence** (les tâches complexes exploitent des couches plus hautes — *nuancé par des études ultérieures en 2022*).
2. **Interprétabilité mécanistique** : localiser précisément *où* et *comment* un calcul se fait dans l'architecture.
   - *Early decoding* (GPT-2 implémente de l'arithmétique vectorielle façon Word2Vec).
   - **Activation patching & analyse des têtes d'attention** : ex. circuit d'*Indirect Object Identification* (IOI) dans GPT-2 sur *« When Mary and John went to the store, John gave a drink to ___ »* (détecter les noms $\rightarrow$ repérer le sujet courant $\rightarrow$ sélectionner le nom non-sujet).
3. **Prompting / PET** : convertir les tâches en Q&A ou prompts (*Edge-tuning*, **PET** *Pattern-Exploiting Training* combinant instructions + fine-tuning semi-supervisé).

### 4.3 Limites fondamentales des LLM *(très probable à l'examen !)*
1. **Langage $\neq$ Pensée** (Mahowald et al., 2024) : compétence linguistique formelle $\neq$ raisonnement / compréhension réelle.
2. **« Bullshit machines »** (Cours 1) : réponses très fluides et convaincantes même lorsqu'elles sont totalement fausses ou inventées.
3. **Pragmatique & Ambiguïté** (Cours 4) :
   - Étude *We're Afraid Language Models Aren't Modeling Ambiguity* (EMNLP 2023) : même GPT-4 ne génère des désambiguïsations correctes que dans **~32 % des cas** !
   - Difficultés sur l'ironie, les implicatures, les métaphores/idiomes, la coréférence ambiguë et la traduction automatique face à l'ambiguïté (faut-il la conserver ou la lever ?).
4. **Biais & Factualité** : l'ambiguïté, le filtrage des données et les corrélations statistiques du pré-entraînement alimentent les biais sociaux et les erreurs factuelles.

---

## 5. Synthèse du TP1 : Tokenisation, Embeddings & Espace Multilingue *(Au programme !)*

> Le [tp1.ipynb](file:///home/haleckse/M2-IAFA-S1/traitement-automatique-du-langage-naturel/tp/tp1.ipynb) met en pratique les Cours 2, 3 et 4 sur `bert-base-uncased`, `roberta-base` et `bert-base-multilingual-cased` (**mBERT**).

### 5.1 Tokenisation pratique & Symboles spéciaux
- **Comparaison des 3 modèles du TP1** :

| Modèle | Tokenizer | Casse | Taille vocab $|V|$ | Dim $d$ | Marqueur sous-mot | Tokens spéciaux |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `bert-base-uncased` | WordPiece | Insensible (minuscules) | $\approx 30\,522$ | $768$ | `##` = continuation (intérieur/fin de mot) | `[CLS]`, `[SEP]`, `[PAD]`, `[UNK]`, `[MASK]` |
| `roberta-base` | Byte-level BPE | Sensible | $\approx 50\,265$ | $768$ | `Ġ` = précédé d'un espace (début de mot) | `<s>`, `</s>`, `<pad>`, `<unk>`, `<mask>` |
| `bert-base-multilingual-cased` (**mBERT**) | WordPiece (104 langues) | Sensible | $\approx 119\,547$ | $768$ | `##` = continuation | `[CLS]`, `[SEP]`, `[PAD]`, `[UNK]`, `[MASK]` |

- **Que constate-t-on sur les sous-tokens les plus fréquents d'un lexique ?**
  - Ce sont majoritairement des **affixes morphologiques courants** (`##s`, `##ing`, `##ed`, `##er`, `##ly`, `##tion`, `un`, `re`…) et des sous-chaînes courtes très fréquentes (`##e`, `##a`, `##i`…).
  - Dans un modèle **multilingue (mBERT)**, le vocabulaire étant partagé entre ~100 langues, un même mot anglais/français est souvent découpé en **davantage de petits sous-tokens** que dans un modèle monolingue.

### 5.2 Matrice d'embeddings, Similarité cosinus & Visualisation (UMAP / t-SNE)
- **Matrice d'embeddings d'entrée (couche 0)** : `model.bert.embeddings.word_embeddings` $\rightarrow$ matrice de taille **$|V| \times d$** (ex. $119\,547 \times 768$ pour mBERT).
  - **Point clé** : cette matrice d'entrée est **statique** (un vecteur fixe par sous-token du vocabulaire, *avant* toute self-attention Transformer).
- **Similarité cosinus** entre deux vecteurs $u, v \in \mathbb{R}^d$ :
  $$\cos(u, v) = \frac{u \cdot v}{\|u\|\,\|v\|} \in [-1, 1], \qquad \text{distance cosinus} = 1 - \cos(u, v)$$
  *(Invariante à la norme des vecteurs : mesure uniquement l'angle / la direction dans l'espace latent.)*
- **Réduction de dimension en 2D** :
  - **UMAP** (`n_neighbors`, `min_dist`, `n_components=2`, `metric`) : plus rapide que t-SNE en grande dimension, préserve bien les voisinages locaux et mieux la structure globale.
  - **t-SNE** (`perplexity`) : plus lent, préserve surtout les voisinages très locaux (les distances entre clusters éloignés sont peu interprétables).

### 5.3 Espace multilingue (mBERT) : Couche d'entrée vs Couches profondes *(Résultats clés à retenir)*
Lorsqu'on compare les paires de traductions EN $\leftrightarrow$ FR (via `word2word`) dans la **matrice d'embeddings initiale (couche 0)** de mBERT :
1. **Similarité cosinus $= 1$** : ce sont les **mots identiques / cognats exacts** dans les deux langues (ex. *table, animal, nation, orange, hotel*…), qui correspondent tout simplement au **même sous-token** (même indice dans le vocabulaire partagé !).
2. **Similarité élevée mais $< 1$ (0.5–0.99)** : cognats orthographiquement proches, emprunts ou traductions fréquentes partiellement alignées.
3. **Conclusion fondamentale sur l'espace latent de mBERT** :
   - Dans la **couche d'embeddings initiale (couche 0)**, les langues restent **largement regroupées par langue** (clusters anglais vs français distincts), et deux traductions non-cognates (*dog* vs *chien*) ne sont pas nécessairement très proches.
   - L'alignement sémantique cross-lingue apparaît davantage dans les **couches cachées (`hidden_states`) de l'encodeur Transformer** après le passage par la self-attention.
4. **Comment extraire le vecteur d'un mot depuis l'encodeur (Question Bonus TP1) ?**
   - Tokeniser la phrase avec `encoded = tokenizer.encode_plus(...)` et repérer tous les sous-tokens du mot via `encoded.word_ids()`.
   - Passer la phrase dans le modèle avec `output_hidden_states=True`.
   - Récupérer et **sommer les couches visées** (souvent les 4 dernières `layers = [-4, -3, -2, -1]`, ou la dernière `[-1]`), puis **moyenner sur les sous-tokens** qui composent le mot.

---

## 6. Grille express d'analyse d'un système / article TAL *(Cours 4 slide 28)*
Si une question demande de **concevoir ou analyser un système TAL** sur un cas pratique, déroule systématiquement ces 6 points :
1. **Tâche** : classification (segment / paire), étiquetage de séquence (token), ou génération (seq2seq) ?
2. **Données & Entrée/Sortie** : nature du corpus, granularité de l'entrée, pré-traitements / tokenisation (BPE/WordPiece/SentencePiece), risques de biais/représentativité.
3. **Architecture & Paradigme** : Encoder-only vs Decoder-only vs Encoder-Decoder ; embeddings statiques vs PLM ; Fine-tuning vs PEFT (LoRA) vs Prompting (0/few-shot) ; CPT si domaine spécialisé.
4. **Baselines** : comparer au minimum à une approche simple (sac de mots / TF-IDF, n-grammes, embeddings statiques) ou un modèle existant.
5. **Évaluation** : métriques extrinsèques adaptées (ne pas se fier à la perplexité seule !) + **évaluation qualitative / analyse d'erreurs**.
6. **Limites & Enjeux critiques** : ambiguïté/pragmatique, généralisation hors-domaine/autres langues, interprétabilité, coût/empreinte carbone, éthique/licences.
