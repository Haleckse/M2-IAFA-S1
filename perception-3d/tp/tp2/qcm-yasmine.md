# QCM — TP2 Segmentation & Recalage 3D (ICP)

> Extrait de [Quiz TP segmentation _ relecture de tentative _ moodle.utoulouse.fr.htm](file:///home/haleckse/M2-IAFA-S1/perception-3d/tp/tp2/Quiz%20TP%20segmentation%20_%20relecture%20de%20tentative%20_%20moodle.utoulouse.fr.htm).  
> *(Note : la page Moodle n'affiche pas directement la correction textuelle, mais les notes obtenues sur chaque question permettent de déduire/confirmer les bonnes réponses.)*

---

### Question 1 *(choix multiples — note obtenue : 1,00 / 2,00 avec uniquement la 1re cochée)*
**Entre deux itérations ICP, la mise à jour porte :**

- **A un seul nuage de points 3D** ✅ *(bonne réponse)*
- **Le six-tuplet de localisation** ✅ *(bonne réponse)*
- Aux deux nuages de points 3D

> *Explication :* À chaque itération, le nuage de référence reste fixe ; on met à jour le nuage source (en lui appliquant la transformation) ainsi que l'estimation de sa pose 6-DDL $(t_x, t_y, t_z, r_x, r_y, r_z)$.

---

### Question 2 *(choix multiples — note obtenue : 1,00 / 2,00 avec les 3 cochées)*
**Justifier l’appellation ICP (pour « Iterative Closest Point »)**

- **Il s’appuie sur les points 3D les plus proches dans les deux nuages** ✅ *(bonne réponse)*
- C’est un processus itératif avec un nombre maximum et fixé a priori d’itérations *(discutable : `max_iterations` existe dans l'implémentation, mais une seule des deux propositions sur le nombre d'itérations est attendue)*
- **C’est un processus itératif avec un nombre variable d’itérations** ✅ *(bonne réponse probable, car l'algorithme s'arrête dès que le critère de convergence est atteint, cf. Q8 et Q9)*

---

### Question 3 *(choix multiples — note obtenue : 2,00 / 2,00)*
**Le critère d'arrêt de ICP est fonction de :**

- L’erreur moyenne sur un sous-ensemble désigné de points 3D appariés.
- **L’erreur moyenne entre toutes les paires de points 3D appariés des deux nuages de points** ✅ *(bonne réponse)*

---

### Question 4 *(choix unique — note obtenue : 0,00 / 2,00 avec « Ni l'un ni l'autre »)*
**L'algorithme ICP requiert un calcul de...**

- **Localisation 3D/3D** ✅ *(bonne réponse)*
- Ni l'un ni l'autre
- Localisation 2D/3D

> *Explication :* ICP recale deux nuages de points 3D l'un par rapport à l'autre, ce qui revient à estimer une transformation rigide 3D/3D (rotation $R$ et translation $t$).

---

### Question 5 *(choix unique — note obtenue : 2,00 / 2,00)*
**L'algorithme ICP est plutôt adapté à...**

- Peu importe...
- **Des nuages denses de points 3D** ✅ *(bonne réponse)*
- Des nuages éparses de points 3D

---

### Question 6 *(Vrai/Faux — note obtenue : 2,00 / 2,00)*
**L'algorithme ICP peut être utilisé pour un processus de modélisation incrémentale 3D ?**

- **Vrai** ✅ *(bonne réponse)*
- Faux

---

### Question 7 *(Vrai/Faux — note obtenue : 2,00 / 2,00)*
**La segmentation 3D peut s’effectuer par des techniques de traitement d’images appliquées à l’image de disparité ?**

- **Vrai** ✅ *(bonne réponse)*
- Faux

---

### Question 8 *(Vrai/Faux — note obtenue : 2,00 / 2,00)*
**Le nombre d’itérations nécessaire à la convergence de ICP est-il fonction de la condition initiale sur la localisation ?**

- **Vrai** ✅ *(bonne réponse)*
- Faux

---

### Question 9 *(Vrai/Faux — note obtenue : 2,00 / 2,00)*
**ICP est un algorithme qui converge à temps constant ?**

- Vrai
- **Faux** ✅ *(bonne réponse)*

---

### Question 10 *(Vrai/Faux — note obtenue : 2,00 / 2,00)*
**Entre deux itérations successives ICP, les appariements de points 3D sont toujours les mêmes ?**

- Vrai
- **Faux** ✅ *(bonne réponse)*
