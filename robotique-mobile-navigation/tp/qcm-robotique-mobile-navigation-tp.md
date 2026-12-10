# Compilation QCM — Robotique Mobile & Navigation (TP ROS 2)

---

### Question 1
**Qu'est-ce qui distingue une action d'un service dans ROS 2 ?**

- a. Les actions sont beaucoup plus rapides et utilisées pour les données à haute fréquence.
- b. Les actions ne sont utilisées que pour les pilotes matériels.
- c. Les services peuvent fournir un retour d'information et peuvent être interrompus.
- **d. Les actions permettent d'obtenir un retour d'information pendant leur exécution et peuvent être annulées.** ✅
- e. Les actions ne peuvent pas renvoyer de résultat.

---

### Question 3
**Un développeur travaille sur un nouveau projet de robotique utilisant ROS2 et a créé plusieurs paquets personnalisés et il a déjà créé l'espace de travail ROS (ROS workspace). Pour compiler ces paquets et générer des fichiers exécutables, quelle commande le développeur doit-il utiliser dans son espace de travail catkin ?**

- a. `ros2 pkg create --build-type ament_cmake <package_name>`
- b. `ros2_init_workspace`
- c. `ros2 run`
- d. `ros2 compile package`
- **e. `colcon build`** ✅

---

### Question 4
**Vous avez compilé (avec success) un package ROS appelé 'my_package', vous tentez de lancer un fichier de lancement `rosrun my_package ex` mais l'erreur suivante apparaît :**
`[rospack] Error : package 'my_package' not found`
**Laquelle des options suivantes permettrait de résoudre le problème ?**

- a. Modifier le fichier CMakeLists.txt du paquet
- b. Modifier le fichier package.xml du paquet
- c. Changer le nom du paquet
- d. Faire un colcon build
- **e. Source de setup.bash du paquet** ✅

---

### Question 5
**Le service `/turtle1/set_pen` a pour type `turtlesim/SetPen`. La commande `rossrv show turtlesim/SetPen` a pour résultat :**
```
uint8 r
uint8 g
uint8 b
uint8 width
uint8 off
---
```
**Quelles sont *TOUTES* les commandes qui permettent d'appeller set_pen avec les valeurs suivantes r=0, g=0, b=0, width=4, off=0 ?**

- **a. `ros2 service call /turtle1/set_pen "{r: 0, g: 0, b: 0, width: 4, 'off': 0}"`** ✅
- b. `ros2 service call /turtle1/set_pen  0 0 0 4  0`
- c. `ros2 param set /turtle1/set_pen="{r: 0, g: 0, b: 0, width: 4, 'off': 0}"`
- d. `export /turtle1/set_pen="{r: 0, g: 0, b: 0, width: 4, 'off': 0}"`
- e. `ros2 topic pub /turtle1/set_pen "{r: 0, g: 0, b: 0, width: 4, 'off': 0}"`

---

### Question 6
**Si je veux remapper ce qui est posté sur `/topic1` vers `/topic2`, que dois-je faire ? (sur un fichier `.launch`)**

- a. `ros2 mv /topic1 /topic2`
- b. `<remap from="input" to="/topic1"/> <remap from="output" to="/topic2"/>`
- c. `<group ns="turtlesim1"><node pkg="turtlesim" name="sim" type="turtlesim_node"/ from="/topic1" to "/topic2"></group>`
- d. `<node pkg="turtlesim" name="sim" type="turtlesim_node" from="/topic1" to="/topic2">`
- **e. `<remap from="/topic1" to="/topic2"/>`** ✅

---

### Question 8
**La structure du message transmis sur le topic `/turtle1/pose` de type `geometry_msgs/Twist` peut être obtenues de différentes manières. Quelles sont les commandes qui permettent de l'obtenir ? (Toutes les possibilités doivent être spécifiées.)**

- a. `ros2 run turtlesim turtlesim_node`
- **b. `ros2 msg show geometry_msgs/Twist`** ✅
- c. `ros2 topic info /turtle1/pose`
- d. `ros2 msg show /turtle1/pose`
- **e. `ros2 topic echo /turtle1/pose`** ✅

---

### Question 9
**Quelles sont les informations contenues dans le fichier `package.xml` d'un paquet ROS ?**

- **a. Dépendances du paquet** ✅
- b. Quels sont les topic du paquet
- c. Quels sont les paramètres du paquet
- d. Quels sont les scripts à compiler
- e. C'est un fichier inutile pour ROS

---

### Question 10
**Pour publier une vitesse `{1.0 m/s, 0.2 m/s, 0.0, 0.0, 0.0, 1.0 rad/s }` sur le topic `/cmd_vel` quelle commande est à utiliser ?**

- a. `ros2 launch turtlebot_teleop keyboard_teleop.launch`
- b. `ros2 topic pub /turtle1/cmd_vel geometry_msgs/Twist "linear:\n  x: 1.0\n  y: 2.0\n  z: 0.0\nangular:\n  x: 0.0\n  y: 0.0\n  z: 1.0"`
- **c.** ✅
```bash
ros2 topic pub /cmd_vel geometry_msgs/Twist "linear:
  x: 1.0
  y: 0.2
  z: 0.0
angular:
  x: 0.0
  y: 0.0
  z: 1.0"
```
- d. `ros2 topic echo /cmd_vel`
- e. `ros2 topic pub /cmd_vel geometry_msgs/Twist "linear:\n  x: 1.0\n  y: 2.0\n  z: 0.0\nangular:\n  x: 0.0\n  y: 0.0\n  z: 1.0"`
- f. `ros2 run turtlebot_teleop turtlebot_teleop_key`

---

### Question 11
**Pour afficher la valeur du topic `/cmd_vel` quelle commande doit être utilisée ?**

- a. `ros2 topic see /cmd_vel`
- **b. `ros2 topic echo /cmd_vel`** ✅
- c. `see /cmd_vel`
- d. `ros2 topic type /cmd_vel`
- e. `ros2 topic bw /cmd_vel`

---

### Question 12
**Comment est utilisé le rosrun ? `ros2 run XXX YYY` — Spécifier les valeurs de XXX et YYY**

- a. XXX: nom de la distribution ros; YYY: nom du nœud
- **b. XXX: nom du paquet; YYY: nom du nœud** ✅
- c. XXX: nom du nœud; YYY: nom du paquet
- d. XXX: nom du topic; YYY: nom du nœud
- e. XXX: nom du nœud; YYY: nom du topic

---

### Question 13
**Pour obtenir le modèle d'un robot sous ROS, quelle est la commande à effectuer ?**

- a. `ros2 node info`
- b. `ros2 param set /robot_model`
- c. `ros2 param get /cmd_vel`
- **d. `ros2 param get /robot_description`** ✅
- e. `ros2 node list`
- f. `ros2 param list`
- g. `env | grep ROS`
- h. `ros2 topic list`

---

### Question 14
**Quelle est la commande pour afficher toutes les topics de votre application ?**

- a. `ros2 topic pub`
- **b. `ros2 topic list`** ✅
- c. `ros2 topic echo`
- d. `ros2 topic show topics`
- e. `env | grep rostopic`
- f. `echo rostopiclist`

---

### Question 16
**Pour lancer plusieurs nodes à la fois quelle commande faut-il utiliser ?**

- a. `ros2 param turtlebot3_slam turtlebot3_slam.launch slam_methods:=gmapping`
- b. `ros2 service turtlebot3_gazebo turtlebot3_world.launch`
- c. `ros2 run turtlesim turtlesim_node`
- **d. `ros2 launch turtlebot3_gazebo turtlebot3_world.launch`** ✅
- e. `export ROS_MASTER_URI=http://10.68.0.1:11311`

---

### Question 17
**Quelle(s) sont les informations suivantes se trouve dans le fichier `CMakeLists.txt` d'un paquetage ROS ?**

- a. Lien vers l'emplacement du ROScore ou vers le dossier principal de l'espace de travail Catkin
- b. Liste des paquets ROS à compiler
- **c. Liste des fichiers de messages/actions du paquet** ✅
- **d. Dépendances du paquet** ✅
- **e. Scripts à compiler** ✅

---

### Question 18
**Quelle est la relation entre un espace de travail (workspace) et un paquet (package) dans ROS ?**

- **a. Un workspace peut contenir plusieurs package** ✅
- b. Un package peut contenir plusieurs workspace
- c. Il s'agit de deux concepts totalement indépendants
- d. Il s'agit de la même chose

---

### Question 19
**Ce que fait `export ROS_DOMAIN ID=3` ?**

- a. À passer de ROS 1 à ROS 2 (le pont de compatibilité)
- **b. À isoler logiquement des groupes de nœuds sur un même réseau physique** ✅
- c. À donner un identifiant unique à chaque nœud (node) dans le code
- d. Aucune des autres réponses
- e. À définir l'adresse IP de l'ordinateur qui exécute

---

### Question 20
**Pour sauvegarder toutes les données publiées sur les topics quelle est la commande à utiliser ?**

- a. `ros2 run rqt_plot rqt_plot`
- **b. `ros2 bag record -a`** ✅
- c. `ros2 save -a`
- d. `ros2 msg show /turtle1/pose`
- e. `ros2 run turtlesim turtlesim_node`
