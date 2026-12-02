# Fiche Complète de Révision QCM — TPs Robotique Mobile & Navigation (ROS 2 & TIAGo)

> **Objectif :** Réussir le **QCM portant sur les TPs (ROS 2, simulation Gazebo, RViz et navigation sur robot réel TIAGo)** en couvrant 100 % des notions, commandes, fichiers et pièges classiques.
>
> **Sources utilisées :**
> - [ROS2-intro.pdf](./tp/ROS2-intro.pdf) — Cours ROS 2 Partie 1 (Marco Cognetti)
> - [ROS2-intro2.pdf](./tp/ROS2-intro2.pdf) — Cours ROS 2 Partie 2 : `colcon`, C++/Python, Launch, Bags, RViz (Marco Cognetti)
> - [TP-instructions.pdf](./tp/TP-instructions.pdf) — Sujet de TP Simulation & Robot réel TIAGo
> - [Polycopie_ROS_Introduction_2022.pdf](./tp/Polycopie_ROS_Introduction_2022.pdf) — URDF/SDF, ROS 2, Chapitre 14 TIAGo Navigation (Olivier Stasse)

---

## Sommaire

1. [Fondamentaux de ROS 2 & Environnement](#1-fondamentaux-de-ros-2--environnement)
2. [Architecture en graphe : les 6 composants clés](#2-architecture-en-graphe--les-6-composants-clés)
3. [Workspace, Packages, `colcon` et Code C++ / Python](#3-workspace-packages-colcon-et-code-c--python)
4. [Outils ROS 2 : Launch, Bags, RQT, RViz, Gazebo, URDF/SDF](#4-outils-ros-2--launch-bags-rqt-rviz-gazebo-urdfsdf)
5. [TP TIAGo : Matériel, Réseau, Téléop, SLAM, Localisation & Navigation](#5-tp-tiago--matériel-réseau-téléop-slam-localisation--navigation)
6. [Mémento Express des Commandes CLI (spécial veille de QCM)](#6-mémento-express-des-commandes-cli-spécial-veille-de-qcm)
7. [Entraînement : QCM Blanc (20 questions avec corrigé)](#7-entraînement--qcm-blanc-20-questions-avec-corrigé)

---

## 1. Fondamentaux de ROS 2 & Environnement

### 1.1 Qu'est-ce que ROS 2 ?
- **ROS = Robot Operating System**, mais **PIÈGE QCM : ce n'est PAS un système d'exploitation** (l'OS reste Linux/Ubuntu).
- C'est un **middleware robotique open-source** (couche logicielle intermédiaire + bibliothèques + outils) qui sert de standard de fait pour développer des applications robotiques.
- **Historique :** ROS 1 a débuté en 2007-2008 (Stanford AI Lab → Willow Garage → Open Source Robotics Foundation / OSRF). ROS 2 est conçu pour être plus robuste, temps réel et distribué.
- **Distributions LTS citées dans le cours :**
  - **Humble Hawksbill** (Ubuntu 22.04, mai 2022 – maintenue jusqu'en mai 2027)
  - **Jazzy Jalisco** (Ubuntu 24.04, mai 2024 – maintenue jusqu'en mai 2029, utilisée par la branche `jazzy` du dépôt `tiago_harmonic`)

### 1.2 Caractéristiques clés de ROS 2
- **Modulaire :** une application est découpée en petits programmes indépendants (*nodes*), chacun ayant une seule responsabilité précise.
- **Pair-à-pair (*Peer-to-Peer*) & sans Master central :** contrairement à ROS 1 qui reposait sur un processus central (`roscore` / ROS Master = point unique de défaillance), ROS 2 s'appuie sur le protocole **DDS (*Data Distribution Service*)** qui gère automatiquement la découverte et les échanges entre nœuds.
- **Distribué :** les nœuds peuvent tourner sur plusieurs machines reliées en réseau (ex. le robot TIAGo + un PC portable).
- **Multilingue :** des nœuds écrits en langages différents communiquent librement via des bibliothèques clientes :
  - **`rclcpp`** pour **C++** *(en ROS 1 c'était `roscpp`)*
  - **`rclpy`** pour **Python** *(en ROS 1 c'était `rospy`)*
- **Léger (*Light-weight*) :** les bibliothèques autonomes sont simplement encapsulées dans une fine couche ROS.

### 1.3 Variables d'environnement & Sourcing (TRÈS fréquent en QCM)

| Commande / Variable | Rôle exact | Piège QCM |
| :--- | :--- | :--- |
| `source /opt/ros/<distro>/setup.bash` | Charge l'environnement ROS 2 global (rend la commande `ros2` accessible). | À exécuter dans **chaque nouveau terminal** (ou à ajouter dans `~/.bashrc`). |
| `source install/setup.bash` (ou `install/local_setup.bash`) | Charge les packages que tu viens de compiler dans ton workspace (`colcon build`). | Sans cela, `ros2 run mon_pkg ...` échoue (*package not found*). |
| `printenv \| grep -i ROS` | Affiche les variables ROS actives (`ROS_VERSION=2`, `ROS_PYTHON_VERSION=3`, `ROS_DISTRO=humble` ou `jazzy`). | — |
| `export ROS_DOMAIN_ID=<0..232>` | Numéro utilisé par **DDS** pour calculer les **ports UDP** de découverte et de communication. Isole des groupes de robots sur un même réseau local. | Deux machines avec des `ROS_DOMAIN_ID` différents **ne se voient pas** ! Sur le TIAGo du TP : `ROS_DOMAIN_ID=3`. |
| `export ROS_LOCALHOST_ONLY=1` | Limite toute communication ROS 2 à la machine locale (`localhost`). | Par défaut, la communication ROS 2 est **ouverte au réseau local** (non limitée à localhost). Ne **pas** mettre à `1` pour parler au robot réel ! |
| `export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` | Choisit l'implémentation du middleware DDS (**RMW = ROS Middleware**), ici **CycloneDDS**. | Doit correspondre à celle du robot TIAGo pour assurer la compatibilité réseau. *(Note : le PDF du TP contient une coquille `RWM_IMPLEMENTATION`, le vrai nom de variable ROS 2 est `RMW_IMPLEMENTATION`.)* |

---

## 2. Architecture en graphe : les 6 composants clés

Un système ROS 2 en fonctionnement est un **graphe** où les processus sont des **nœuds** reliés par des canaux de communication (**topics**, **services**, **actions**).

### 2.1 Nodes (Nœuds)
- **Définition :** instance en cours d'exécution d'un programme ROS 2 dédié à **une tâche unique et modulaire** (ex. pilote LIDAR, contrôleur moteurs, SLAM).
- **Spécificité ROS 2 :** un même exécutable (programme C++ ou Python) peut contenir **plusieurs nœuds**.
- **Commandes :**
  - `ros2 pkg executables <package>` : liste les exécutables d'un package (ex. `turtlesim`).
  - `ros2 run <package_name> <executable_name>` : lance un exécutable.
  - `ros2 node list` : liste les nœuds actifs.
  - `ros2 node info <node_name>` : affiche les subscribers, publishers, services et actions d'un nœud.
- **Remapping (`--ros-args --remap`) :** permet de réassigner au lancement un nom de nœud, de topic ou de service **sans modifier le code source** :
  - Renommer un nœud : `ros2 run turtlesim turtlesim_node --ros-args --remap __node:=my_turtle`
  - Rediriger un topic : `ros2 run turtlesim turtle_teleop_key --ros-args --remap turtle1/cmd_vel:=turtle2/cmd_vel`
- **Namespace (espace de noms) :** préfixe ajouté aux noms de nœuds/topics (ex. `/turtlesim1/turtle1/cmd_vel` vs `/turtlesim2/turtle1/cmd_vel`) pour lancer plusieurs instances identiques sans conflit de noms.

### 2.2 Topics & Messages (`*.msg`)
- **Modèle :** **Publish / Subscribe** (éditeur / abonné), **asynchrone**, **unidirectionnel**, **1-vers-N** ou **N-vers-N** (*many-to-many*).
- **Usage :** flux continu de données (capteurs, commandes de vitesse, odométrie, carte).
- **Messages (`*.msg`) :** structures de données **strictement typées** (entiers, flottants, booléens, chaînes, tableaux, ou compositions d'autres messages).
  - Exemple incontournable : **`geometry_msgs/msg/Twist`** contient `linear {x, y, z}` et `angular {x, y, z}`.
  - Exemple TP : **`geometry_msgs/msg/PoseWithCovarianceStamped`** (`/initialpose`), **`geometry_msgs/msg/PoseStamped`** (`/goal_pose`), **`geometry_msgs/msg/PointStamped`** (`/clicked_point`).
  - Astuce horodatage dans `ros2 topic pub` : `header: "auto"` remplit automatiquement le timestamp d'un `std_msgs/msg/Header`, et `"now"` remplit un champ `builtin_interfaces/msg/Time`.
- **Commandes :**
  - `ros2 topic list` / `ros2 topic list -t` (avec les types de messages)
  - `ros2 topic type <topic>`
  - `ros2 topic info <topic>` (nombre de publishers et subscribers)
  - `ros2 topic echo <topic>` (crée un nœud abonné temporaire `/_ros2cli_...` et affiche les messages en direct)
  - `ros2 topic hz <topic>` (affiche la fréquence de publication en Hz)
  - `ros2 topic pub --once <topic> <msg_type> '<yaml>'` (publie une seule fois puis quitte)
  - `ros2 topic pub --rate 1 <topic> <msg_type> '<yaml>'` (ou `-r 1` : publie en continu à 1 Hz)

### 2.3 Services (`*.srv`)
- **Modèle :** **Request / Response** (Client / Serveur), **synchrone**, ponctuel et rapide.
- **Usage :** déclencher une action brève ou poser une question ponctuelle qui renvoie une réponse (ex. `/clear`, `/spawn`, `/reset`, `/map_server/load_map`, `/set_initial_pose`).
- **Structure (`*.srv`) :** 2 blocs séparés par `---` :
  - **Au-dessus de `---`** : champs de la **Requête** (*Request*).
  - **En dessous de `---`** : champs de la **Réponse** (*Response*).
  - Exemple : `std_srvs/srv/Empty` ne contient que `---` (aucun argument, aucune donnée de retour).
- **Note ROS 2 :** presque chaque nœud expose automatiquement 6 services liés aux paramètres (`describe_parameters`, `get_parameters`, `set_parameters`, etc.).
- **Commandes :**
  - `ros2 service list` / `ros2 service list -t`
  - `ros2 service type <service_name>`
  - `ros2 service find <type_name>`
  - `ros2 interface show <type_name>`
  - `ros2 service call <service_name> <service_type> "<yaml>"`

### 2.4 Actions (`*.action`)
- **Modèle :** **Client / Serveur** orienté objectif pour les **tâches longues** (*long running, goal-oriented tasks*).
- **Pourquoi une Action plutôt qu'un Service ?** Une Action permet en plus :
  1. De recevoir du **Feedback** en continu sur l'avancement de la tâche.
  2. D'**annuler (*Cancel / Preempt*)** la tâche en cours d'exécution.
- **Implémentation interne :** en interne, une Action ROS 2 est construite au-dessus d'un ensemble de **topics et services** (Goal, Cancel, Status, Feedback, Result).
- **Structure (`*.action`) :** 3 blocs séparés par `---` :
  1. **Goal** : objectif à accomplir (ex. `PoseStamped` de destination).
  2. **Result** : résultat final envoyé **une seule fois** à la fin de l'action.
  3. **Feedback** : état intermédiaire envoyé **périodiquement** pendant l'exécution (ex. position courante sur le chemin).
- **Exemples :** `/turtle1/rotate_absolute` (`turtlesim/action/RotateAbsolute`, annulable avec `F`), et dans le TP TIAGo : **`/navigate_to_pose`**.
- **Commandes :**
  - `ros2 action list` / `ros2 action list -t`
  - `ros2 action info <action_name>`
  - `ros2 interface show <action_type>`
  - `ros2 action send_goal <action_name> <action_type> "<yaml>" [--feedback]` (chaque goal reçoit un **ID unique**).

### 2.5 Paramètres (*Parameters*)
- **Définition :** valeurs de configuration propres à chaque nœud (entiers, flottants, booléens, chaînes, listes). En ROS 2, **chaque nœud gère ses propres paramètres** *(il n'y a plus de serveur global centralisé comme en ROS 1)*.
- **Commandes :**
  - `ros2 param list`
  - `ros2 param get <node_name> <param_name>`
  - `ros2 param set <node_name> <param_name> <value>` (modifiable à chaud pendant l'exécution)
  - `ros2 param dump <node_name> > config.yaml` (sauvegarde)
  - `ros2 param load <node_name> config.yaml` (charge sur un nœud déjà lancé)
  - `ros2 run <pkg> <exec> --ros-args --params-file config.yaml` (lance le nœud avec un fichier de paramètres)

### 2.6 Tableau récapitulatif : Topic vs Service vs Action

| Critère | Topic (`*.msg`) | Service (`*.srv`) | Action (`*.action`) |
| :--- | :--- | :--- | :--- |
| **Modèle** | Publish / Subscribe (asynchrone) | Request / Response (synchrone) | Goal / Feedback / Result (+ Cancel) |
| **Cardinalité** | 1-to-1, 1-to-N, N-to-N | N clients → 1 serveur | N clients → 1 serveur |
| **Durée / Nature** | Flux continu (capteurs, vitesses) | Tâche ponctuelle et rapide | Tâche longue orientée objectif |
| **Retour de progression** | Non (flux unidirectionnel) | Non (juste 1 réponse finale) | **Oui (Feedback continu)** |
| **Annulable en cours ?** | Non applicable | Non | **Oui (Cancel / Preempt)** |
| **Exemples TP TIAGo** | `/cmd_vel`, `/joy`, `/joy_priority`, `/map`, `/initialpose`, `/goal_pose` | `/map_server/load_map`, `/set_initial_pose` | `/navigate_to_pose` |

---

## 3. Workspace, Packages, `colcon` et Code C++ / Python

### 3.1 Structure d'un Workspace ROS 2
Un workspace (ex. `ros2_ws/` ou `tiago_ws/`) contient un dossier `src/` où l'on place les packages. Après compilation avec `colcon build` (toujours exécuté **à la racine du workspace**), 3 dossiers sont générés :

```text
ros2_ws/
├── src/          <-- Code source de tes packages (seul dossier que tu crées/édites)
├── build/        <-- Fichiers intermédiaires de compilation (CMake, etc.)
├── install/      <-- Exécutables, bibliothèques et scripts setup.bash installés
└── log/          <-- Logs de chaque exécution de colcon
```

- **Commandes `colcon` et `rosdep` à connaître :**
  - `rosdep install -i --from-path src --rosdistro humble -y` : vérifie et installe les dépendances manquantes avant de compiler.
  - `colcon build` : compile tous les packages du workspace.
  - `colcon build --packages-select <pkg>` : compile uniquement le package spécifié.
  - `colcon build --symlink-install` : installe des liens symboliques (pratique en Python/launch pour ne pas recompiler à chaque petite modif).
  - `colcon test` : lance les tests unitaires.
  - `source install/setup.bash` (ou `install/local_setup.bash`) : indispensable après compilation !

### 3.2 Créer et configurer un Package : C++ (`ament_cmake`) vs Python (`ament_python`)

Un même workspace peut mélanger des packages C++ et Python. La commande de création se lance depuis **`src/`** :

| Élément | Package C++ (`ament_cmake`) | Package Python (`ament_python`) |
| :--- | :--- | :--- |
| **Création** | `ros2 pkg create --build-type ament_cmake --license Apache-2.0 <pkg>` | `ros2 pkg create --build-type ament_python --license Apache-2.0 <pkg>` |
| **Fichiers clés** | `package.xml`, `CMakeLists.txt`, `src/`, `include/<pkg>/` | `package.xml`, `setup.py`, `setup.cfg`, `resource/<pkg>`, `<pkg>/__init__.py` |
| **Métadonnées & dépendances** | `package.xml` (`<depend>rclcpp</depend>`, `<depend>std_msgs</depend>`) | `package.xml` (`<exec_depend>rclpy</exec_depend>`, `<exec_depend>std_msgs</exec_depend>`) |
| **Déclarer un exécutable pour `ros2 run`** | Dans **`CMakeLists.txt`** :<br>`find_package(rclcpp REQUIRED)`<br>`add_executable(talker src/pub.cpp)`<br>`ament_target_dependencies(talker rclcpp std_msgs)`<br>`install(TARGETS talker DESTINATION lib/${PROJECT_NAME})` | Dans **`setup.py`** (`entry_points`) :<br>`'console_scripts': ['talker = py_pubsub.pub:main']`<br>+ **`setup.cfg`** (`script_dir` / `install_scripts` vers `$base/lib/<pkg>`) |

### 3.3 Anatomie du code d'un Node (C++ & Python)

Éléments clés à reconnaître dans un QCM sur un extrait de code :
- **Héritage :** un nœud est généralement une classe héritant de `rclcpp::Node` (C++) ou `rclpy.node.Node` (Python).
- **Initialisation & boucle d'événements :**
  - `rclcpp::init(argc, argv)` / `rclpy.init(args=args)` : initialise la communication ROS 2.
  - **`spin(node)`** (`rclcpp::spin(...)` / `rclpy.spin(...)`) : **maintient le nœud en vie** et exécute en boucle les **callbacks** (timers, messages reçus, requêtes de services). Sans `spin`, le programme se termine immédiatement ou ne traite aucun message !
  - **`spin_until_future_complete(node, future)`** : utilisé dans un **Service Client** pour attendre la réponse asynchrone du serveur.
  - `rclcpp::shutdown()` / `rclpy.shutdown()` : arrête proprement ROS 2.
- **Méthodes principales sur un Node :**
  - **Publisher :** `create_publisher<MsgType>("topic", 10)` (C++) / `self.create_publisher(MsgType, 'topic', 10)` (Python). Le `10` correspond à la **profondeur de la file d'attente (QoS / queue size)**.
  - **Timer :** `create_wall_timer(500ms, callback)` / `self.create_timer(0.5, self.timer_callback)` pour publier périodiquement.
  - **Subscriber :** `create_subscription<MsgType>("topic", 10, callback)` / `self.create_subscription(MsgType, 'topic', self.listener_callback, 10)`.
  - **Service Server :** `create_service<SrvType>("add_two_ints", callback)` / `self.create_service(SrvType, 'add_two_ints', self.callback)`.
  - **Service Client :** `create_client<SrvType>("add_two_ints")`, boucle `while not client.wait_for_service(timeout_sec=1.0):` pour vérifier que le serveur existe, puis `async_send_request(req)`.
- **Logs :** `RCLCPP_INFO(this->get_logger(), ...)` en C++, `self.get_logger().info(...)` en Python.

---

## 4. Outils ROS 2 : Launch, Bags, RQT, RViz, Gazebo, URDF/SDF

### 4.1 Fichiers Launch (`ros2 launch`)
- **Rôle :** démarrer **plusieurs nœuds** en une seule commande, configurer leurs **paramètres**, définir des **namespaces** et effectuer des **remappings**.
- **Format en ROS 2 :** principalement écrits en **Python** (`*.launch.py` ou `*_launch.py`, avec la fonction `generate_launch_description()` qui retourne un `LaunchDescription([...])` contenant des `launch_ros.actions.Node(...)`), aussi possibles en XML/YAML.
- **Où créer le fichier launch ?**
  - Dans un dossier **`launch/` à la racine du package** : `ros2_ws/src/<mon_package>/launch/mon_fichier.launch.py`.
- **Comment le rendre trouvable par `ros2 launch <mon_package> <mon_fichier.launch.py>` ?**
  1. Ajouter `<exec_depend>ros2launch</exec_depend>` dans `package.xml`.
  2. Si package **Python (`setup.py`)** : ajouter le dossier `launch/` dans `data_files` (ex. `(os.path.join('share', package_name), glob('launch/*.launch.py'))`).
  3. Si package **C++ (`CMakeLists.txt`)** : ajouter `install(DIRECTORY launch DESTINATION share/${PROJECT_NAME}/)` avant `ament_package()`.
  4. Compiler (`colcon build`) et sourcer (`source install/setup.bash`).
- **Lancement direct (sans package) :** depuis le dossier contenant le fichier, `ros2 launch mon_fichier.launch.py` fonctionne directement.

### 4.2 ROS Bags (`ros2 bag`)
- **Rôle :** enregistrer en format **binaire** les **messages publiés sur les topics** pour pouvoir les inspecter et les rejouer plus tard hors-ligne (sans le robot), pour débugger ou tester des algorithmes (ex. SLAM sur des données enregistrées).
- **Attention piège QCM :** `ros2 bag` enregistre **uniquement les messages de topics** (pas les services, ni les logs console texte).
- **Commandes :**
  - `ros2 bag record <topic1> <topic2>` : enregistre des topics précis (nom par défaut = date et heure).
  - `ros2 bag record -o <nom> <topic1> ...` : choisit le nom du dossier/bag de sortie (ex. `-o subset`).
  - `ros2 bag record --all` (ou `-a`) : enregistre **tous** les topics actifs.
  - `ros2 bag info <bag>` : affiche durée, taille, topics et nombre de messages.
  - `ros2 bag play <bag>` : rejoue les messages sur les topics d'origine.
  - **Options de `play` :** `--rate <facteur>` (ex. `0.5` = ralenti, `2.0` = accéléré), `--loop` (boucle infinie), `--clock` (publie l'horloge enregistrée ; nécessite le paramètre `use_sim_time` à `true`).

### 4.3 RQT (`rqt`, `rqt_graph`, `rqt_console`)
- **`rqt`** : interface graphique modulaire (plugins) pour visualiser/appeler des services, topics, courbes (Multiplot), etc.
- **`rqt_graph`** : affiche en direct le **graphe d'exécution** : les **nodes** (ovales) reliés par les **topics** (flèches). Outil n°1 pour vérifier qui publie/s'abonne à quoi.
- **`rqt_console`** (`ros2 run rqt_console rqt_console`) : affiche et filtre les messages de log des nœuds.
  - **Les 5 niveaux de sévérité (du plus grave au plus détaillé) :**
    1. **`FATAL`** : arrêt imminent pour protéger le système.
    2. **`ERROR`** : erreur sérieuse empêchant le bon fonctionnement (sans danger physique).
    3. **`WARN`** : situation inhabituelle / non idéale, le système continue de fonctionner.
    4. **`INFO`** *(niveau par défaut)* : événements normaux confirmant le bon fonctionnement.
    5. **`DEBUG`** : détails pas à pas pour le débogage (masqués par défaut car inférieurs à `INFO`).
  - Changer le niveau au lancement : `ros2 run turtlesim turtlesim_node --ros-args --log-level WARN` (n'affichera que `WARN`, `ERROR`, `FATAL`).

### 4.4 Gazebo vs RViz & Formats URDF vs SDF (PIÈGE QCM INCONTOURNABLE)

| Critère | **Gazebo** | **RViz (`rviz2`)** |
| :--- | :--- | :--- |
| **Nature** | **Simulateur physique 3D** | **Outil de visualisation 3D** (et d'interaction) |
| **Rôle** | Simule la gravité, les collisions, les frottements, les actionneurs et les **capteurs virtuels** (faux LIDAR, fausse caméra). | **Ne simule rien !** S'abonne à des topics ROS 2 pour afficher ce que le robot perçoit/calcule (carte, laser, particules AMCL, chemin) et permet de publier des commandes interactives. |
| **En simulation** | **Utilisé** (remplace le robot et la pièce réels) | **Utilisé** |
| **Sur robot réel** | **NON utilisé** | **Utilisé** |

- **URDF (*Universal Robot Description Format*)** : fichier **XML** décrivant le **robot** — son arbre cinématique composé de corps rigides (**`<link>`**) reliés par des articulations (**`<joint>`**), ses propriétés inertielles, sa géométrie visuelle et de collision, et ses capteurs.
- **SDF (*Simulation Description Format*)** : format XML natif de **Gazebo** décrivant un **monde simulé complet** (lumières, gravité, sol, obstacles, plugins Gazebo + robots).

### 4.5 Les 3 boutons interactifs de RViz utilisés dans le TP
Dans RViz (`ros2 run rviz2 rviz2`, `Fixed Frame` généralement réglé sur **`map`**), la barre supérieure contient 3 boutons qui publient directement sur des topics ROS 2 :

| Bouton dans RViz | Topic publié par défaut | Type de message | Usage dans le TP |
| :--- | :--- | :--- | :--- |
| **`2D Pose Estimate`** | `/initialpose` | `geometry_msgs/msg/PoseWithCovarianceStamped` | Indiquer à la localisation (AMCL) la position + orientation initiale estimée du robot sur la carte. |
| **`2D Goal Pose` / `Goal position`** | `/goal_pose` | `geometry_msgs/msg/PoseStamped` | Donner un point d'arrivée (+ orientation) pour la navigation autonome. |
| **`Publish Point`** | `/clicked_point` | `geometry_msgs/msg/PointStamped` | Cliquer un point sur la carte pour lire ses coordonnées `(x, y, z)` en bas à gauche de RViz. |

---

## 5. TP TIAGo : Matériel, Réseau, Téléop, SLAM, Localisation & Navigation

*(Basé sur [TP-instructions.pdf](./tp/TP-instructions.pdf) et [Polycopie_ROS_Introduction_2022.pdf](./tp/Polycopie_ROS_Introduction_2022.pdf) ch. 14)*

### 5.1 Le robot TIAGo (PAL Robotics)
- **Base mobile à entraînement différentiel (*differential drive*)** :
  - 2 roues motrices indépendantes + roues folles.
  - **Non-holonome** : peut avancer/reculer (`linear.x`) et pivoter sur place ou en roulant (`angular.z`), mais **ne peut pas se déplacer latéralement en crabe** (`linear.y = 0`).
- **LIDAR 2D (*Hokuyo UTM-30LX*)** :
  - Balaye dans un **seul plan horizontal** près du sol.
  - Capteur principal pour le **SLAM 2D** et la **localisation AMCL**.
  - **Limite :** ne détecte **pas** les obstacles au-dessus ou en dessous de son plan laser (ex. plateau d'une table dont il ne voit que les pieds).
- **Caméra 3D / RGB-D (*ASUS Xtion Pro Live*)** :
  - Située dans la tête du robot, fournit couleur + profondeur (nuage de points 3D).
  - **Rôle complémentaire en navigation :** ses points 3D sont projetés au sol en un scan artificiel (affiché en magenta dans RViz) pour détecter les obstacles 3D invisibles au LIDAR et les ajouter dans les costmaps.
- **Bras robotique à 7 degrés de liberté (7 DDL)** (+ torse élévateur + tête), contrôlable manuellement via l'interface web `10.68.0.1/control-joint`.

### 5.2 Simulation vs Robot réel : mise en route
- **En simulation :**
  - Simulateur **Gazebo** + **ROS 2**, dépôt `https://github.com/Tiago-Harmonic/tiago_harmonic` (branche `jazzy`), workspace `tiago_ws`.
  - Les 4 tâches : (1) Téléopérer au clavier → (2) Cartographier via SLAM → (3) Sauvegarder la carte → (4) Naviguer de manière autonome d'un point A à un point B.
- **Sur le robot réel :**
  - Connexion filaire **Ethernet**, IP du robot : **`10.68.0.1`**.
  - Variables ROS 2 : `export ROS_DOMAIN_ID=3` et `export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`.
  - Connexion SSH : **`ssh -Y pal@10.68.0.1`** (mot de passe `pal`).
  - **PIÈGE QCM — Pourquoi `-Y` ?** Active le **X11 Forwarding** (transfert d'affichage graphique). Sans `-Y`, impossible d'afficher la fenêtre graphique **RViz** lancée depuis la session SSH du robot !

### 5.3 Téléopération (Clavier & Joystick)
- **Clavier :** `ros2 run key_teleop key_teleop`
- **Joystick (TI 155) :**
  - Vérifier que le joystick fonctionne : `ros2 topic echo /joy` (les valeurs bougent quand on touche les manettes/boutons).
  - **Gestion de priorité :** le bouton **`Start`** bascule la main entre le **joystick** et la **navigation autonome**.
  - Vérifier qui a la main : `ros2 topic echo /joy_priority` :
    - **`true`** → le **joystick a la main** (la navigation autonome est bloquée !).
    - **`false`** → la **navigation a la main**.
  - Piloter : maintenir **`RB`** (bouton homme-mort de sécurité) + **joystick gauche** (avant/arrière) + **joystick droit** (rotations gauche/droite).
  - Redémarrer le module joystick si besoin : `pal module start/stop/restart joystick`.
  - *(De même en simulation, un nœud `key_teleop` actif a une priorité plus élevée et peut empêcher le robot de bouger en navigation autonome.)*

### 5.4 Cartographie (SLAM) & Sauvegarde de carte
- **SLAM = *Simultaneous Localization And Mapping*** : le robot construit la carte d'un environnement inconnu tout en estimant simultanément sa propre position à l'intérieur de cette carte (à partir de l'odométrie + scans LIDAR).
- **Procédure sur TIAGo :**
  ```bash
  pal module stop localization
  pal module start slam
  rviz2 -d /opt/pal/ROS_DISTRO/share/tiago_2dnav/config/rviz/navigation.rviz
  ```
- **RÈGLE CRITIQUE (PIÈGE QCM MAJEUR) :**
  > **Les modules `slam` et `localization` ne doivent JAMAIS être lancés en même temps !**
  > **Pourquoi ?** Tous les deux estiment la position globale du robot dans la carte et publient la **même transformation de repère (`map` → `odom` via TF)** ainsi que `/map`. Les lancer ensemble provoque un conflit de repères / de topics qui fait « sauter » la position du robot et corrompt la carte ou la localisation.
- **Sauvegarde de la carte :**
  ```bash
  ros2 run nav2_map_server map_saver_cli -t /map -f /path-to-my_map --free 0.196 --occ 0.65
  ```
  - `-t /map` : topic sur lequel la carte est publiée.
  - `-f /path-to-my_map` : chemin et préfixe des fichiers de sortie.
  - **`--free 0.196`** et **`--occ 0.65`** : seuils de probabilité de la **grille d'occupation (*Occupancy Grid*)** :
    - Probabilité $< 0.196$ → cellule **libre** (blanc).
    - Probabilité $> 0.65$ → cellule **occupée / obstacle** (noir).
    - Entre les deux → **inconnu** (gris).
  - **2 fichiers générés :**
    1. **`my_map.pgm`** : l'image 2D en niveaux de gris de la carte.
    2. **`my_map.yaml`** : les métadonnées (nom de l'image `.pgm`, `resolution` en mètres/pixel, `origin` `[x, y, yaw]`, `occupied_thresh`, `free_thresh`, `negate`).

### 5.5 Localisation (AMCL)
- **Procédure sur TIAGo :**
  ```bash
  pal module stop slam
  pal module start localization
  rviz2 -d /opt/pal/ROS_DISTRO/share/tiago_2dnav/config/rviz/navigation.rviz
  ```
- **Charger la carte manuellement (via un Service) :**
  ```bash
  ros2 service call /map_server/load_map nav2_msgs/srv/LoadMap "map_url: '/home/pal/my_map.yaml'"
  ```
  *(On passe bien le fichier **`.yaml`**, pas directement le `.pgm`, car le `.yaml` contient l'échelle/origine et pointe vers le `.pgm` !)*
- **Principe d'AMCL (*Adaptive Monte Carlo Localization*) :**
  - Algorithme de **filtre à particules** (visualisé par un **nuage de petites flèches rouges** dans RViz).
  - Chaque particule est une **hypothèse** de la pose `(x, y, θ)` du robot dans la carte.
  - Quand le robot se déplace et compare son **scan LIDAR réel** à la **carte statique**, les particules cohérentes avec le laser survivent et le nuage **converge** vers la vraie position du robot.
- **Donner la pose initiale (3 façons équivalentes dans le TP) :**
  1. Bouton **`2D Pose Estimate`** dans RViz (clique-glisse position + orientation).
  2. Publier sur le **topic `/initialpose`** (`geometry_msgs/msg/PoseWithCovarianceStamped`, avec `--once`, dans `frame_id: 'map'`).
  3. Appeler le **service `/set_initial_pose`** (`nav2_msgs/srv/SetInitialPose`).
- **Détails du message `PoseWithCovarianceStamped` :**
  - `frame_id: 'map'` : la pose est exprimée dans le repère de la carte.
  - `orientation: {x: 0.0, y: 0.0, z: 0.0, w: 1.0}` : l'orientation est codée en **quaternion** (`(0, 0, 0, 1)` = rotation nulle, angle $0$).
  - `covariance: [...]` : tableau de **36 flottants** (matrice $6 \times 6$) représentant l'incertitude sur les 6 DDL `(x, y, z, roll, pitch, yaw)`.

### 5.6 Navigation Autonome (Nav2)
- **Prérequis :**
  1. Le robot est localisé dans sa carte (nuage de particules convergé, scans laser alignés sur les murs de la carte).
  2. Le **joystick n'a PAS la main** (vérifier `/joy_priority` = `false` ; sinon appuyer sur **`Start`**).
- **Les 2 cartes de coûts (*Costmaps*) et les 2 planificateurs (TRÈS fréquent en QCM) :**

| Composant | Rôle exact | Capteurs / Données utilisés |
| :--- | :--- | :--- |
| **Costmap globale** | Carte complète de l'environnement avec zones de sécurité (*inflation*) autour des obstacles pour que le robot ne frôle pas les murs. | Carte statique chargée + obstacles détectés. |
| **Planificateur global** (*Global Planner*) | Calcule l'itinéraire complet (chemin géométrique, ligne bleue dans RViz) du robot jusqu'au but en évitant les obstacles connus. | Utilise la **costmap globale**. |
| **Costmap locale** | Petite fenêtre qui **se déplace avec le robot** en temps réel pour prendre en compte les **nouveaux obstacles / obstacles dynamiques** (une personne, une chaise déplacée). | **Scan LIDAR** + **scan RGB-D projeté** en direct. |
| **Planificateur local** (*Local Planner / Controller*) | Suit le chemin global tout en générant les commandes de vitesse `/cmd_vel` pour éviter dynamiquement les obstacles imprévus dans la fenêtre proche. | Utilise la **costmap locale**. |

- **Envoyer un objectif de navigation (3 méthodes dans le TP) :**
  1. Bouton **`Goal position`** (`2D Goal Pose`) dans RViz.
  2. Publier la destination sur le **topic `/goal_pose`** (`PoseStamped`).
  3. Appeler l'**action server `/navigate_to_pose`** (permet suivi par feedback + annulation).
- **Astuce coordonnée :** utiliser **`Publish Point`** dans RViz pour lire `(x, y)` en bas à gauche avant d'envoyer un goal en ligne de commande.
- **Dépannage en cas d'erreur `"Goal position rejected"` :**
  1. Fermer RViz.
  2. Relancer les modules :
     ```bash
     pal module restart localization
     pal module restart navigation
     ```
  3. Recharger la carte et renvoyer un objectif.
  *(En cas de costmaps polluées après une mauvaise localisation initiale, on efface les costmaps — ex. service `clear_costmaps`.)*

---

## 6. Mémento Express des Commandes CLI (spécial veille de QCM)

```bash
# --- Environnement ---
source /opt/ros/<distro>/setup.bash
source install/setup.bash
printenv | grep -i ROS
export ROS_DOMAIN_ID=3
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
export ROS_LOCALHOST_ONLY=1

# --- Packages & Compilation ---
ros2 pkg create --build-type ament_cmake --license Apache-2.0 <pkg>
ros2 pkg create --build-type ament_python --license Apache-2.0 <pkg>
ros2 pkg executables <pkg>
rosdep install -i --from-path src --rosdistro humble -y
colcon build [--packages-select <pkg>] [--symlink-install]

# --- Nodes & Remapping ---
ros2 run <pkg> <exec>
ros2 run <pkg> <exec> --ros-args --remap __node:=<nouveau_nom>
ros2 run <pkg> <exec> --ros-args --remap <ancien_topic>:=<nouveau_topic>
ros2 run <pkg> <exec> --ros-args --log-level WARN
ros2 node list
ros2 node info <node>

# --- Topics ---
ros2 topic list [-t]
ros2 topic type <topic>
ros2 topic info <topic>
ros2 topic echo <topic>
ros2 topic hz <topic>
ros2 topic pub [--once | --rate 1] <topic> <msg_type> '<yaml>'

# --- Services & Interfaces ---
ros2 service list [-t]
ros2 service type <service>
ros2 service find <type>
ros2 interface show <msg_or_srv_or_action_type>
ros2 service call <service> <srv_type> '<yaml>'

# --- Actions ---
ros2 action list [-t]
ros2 action info <action>
ros2 action send_goal <action> <action_type> '<yaml>' [--feedback]

# --- Paramètres ---
ros2 param list
ros2 param get <node> <param>
ros2 param set <node> <param> <val>
ros2 param dump <node> > file.yaml
ros2 param load <node> file.yaml

# --- Launch, Bags & Outils ---
ros2 launch <pkg> <file.launch.py>      # ou: ros2 launch <file.launch.py>
ros2 bag record -o <nom> <t1> <t2>      # ou: ros2 bag record -a
ros2 bag info <bag>
ros2 bag play [--rate 0.5] [--loop] [--clock] <bag>
rqt  |  rqt_graph  |  ros2 run rqt_console rqt_console  |  ros2 run rviz2 rviz2

# --- Robot réel TIAGo ---
ssh -Y pal@10.68.0.1
pal module stop localization && pal module start slam
pal module stop slam && pal module start localization
pal module restart localization && pal module restart navigation
pal module start/stop/restart joystick
ros2 run nav2_map_server map_saver_cli -t /map -f /path-to-my_map --free 0.196 --occ 0.65
ros2 service call /map_server/load_map nav2_msgs/srv/LoadMap "map_url: '/home/pal/my_map.yaml'"
```

---

## 7. Entraînement : QCM Blanc (20 questions avec corrigé)

Teste-toi sans regarder les réponses, puis déroule le corrigé en bas !

1. **Qu'est-ce que ROS 2 ?**
   - A) Un système d'exploitation temps réel remplaçant Ubuntu
   - B) Un middleware open-source modulaire et distribué basé sur DDS
   - C) Un langage de programmation dérivé de C++
   - D) Un simulateur physique 3D

2. **Quelle est une différence architecturale majeure entre ROS 1 et ROS 2 ?**
   - A) ROS 2 ne supporte plus Python
   - B) ROS 2 supprime le ROS Master centralisé (`roscore`) au profit de DDS (pair-à-pair)
   - C) ROS 2 interdit les topics 1-vers-N
   - D) ROS 2 n'a plus besoin de compiler les packages C++

3. **Quelles sont les bibliothèques clientes officielles de ROS 2 en C++ et Python ?**
   - A) `roscpp` et `rospy`
   - B) `rclcpp` et `rclpy`
   - C) `ros2_c` et `ros2_py`
   - D) `ddscpp` et `ddspy`

4. **Quel mécanisme ROS 2 choisir pour une tâche longue orientée objectif, avec retour de progression et possibilité d'annulation ?**
   - A) Un Topic
   - B) Un Service
   - C) Une Action
   - D) Un Paramètre

5. **Dans la définition d'un fichier `.srv`, à quoi sert le séparateur `---` ?**
   - A) À commenter une ligne
   - B) À séparer les champs de la Requête (au-dessus) de ceux de la Réponse (en dessous)
   - C) À séparer le Goal, le Result et le Feedback
   - D) À indiquer la fin du fichier

6. **Quelle commande permet de connaître la fréquence (en Hz) à laquelle des messages arrivent sur un topic `/scan` ?**
   - A) `ros2 topic info /scan`
   - B) `ros2 topic echo /scan`
   - C) `ros2 topic hz /scan`
   - D) `ros2 topic type /scan`

7. **Tu viens de lancer `colcon build` dans `~/ros2_ws`, mais dans un nouveau terminal `ros2 run mon_pkg mon_node` indique que le package est introuvable. Pourquoi ?**
   - A) Il fallait lancer `colcon build` depuis `~/ros2_ws/src`
   - B) Tu n'as pas exécuté `source install/setup.bash` dans ce terminal
   - C) Il manque `roscore`
   - D) Les packages Python ne s'exécutent pas avec `ros2 run`

8. **Dans un package ROS 2 Python (`ament_python`), dans quel fichier déclare-t-on les points d'entrée (`console_scripts`) pour `ros2 run` ?**
   - A) `CMakeLists.txt`
   - B) `setup.py`
   - C) `package.xml`
   - D) `__init__.py`

9. **Dans un nœud ROS 2, à quoi sert l'appel `rclpy.spin(node)` (ou `rclcpp::spin(node)`) ?**
   - A) À faire pivoter les roues du robot sur place
   - B) À compiler le nœud en arrière-plan
   - C) À maintenir le nœud actif et traiter en continu ses callbacks (timers, messages, services)
   - D) À fermer proprement la connexion DDS

10. **Que peut enregistrer `ros2 bag record` ?**
    - A) Uniquement les messages publiés sur les topics
    - B) Uniquement les appels de services
    - C) Le code source des nœuds
    - D) Uniquement les niveaux de log `ERROR` de `rqt_console`

11. **Quel est le niveau de sévérité par défaut des logs dans ROS 2 (`rqt_console`) ?**
    - A) `DEBUG`
    - B) `INFO`
    - C) `WARN`
    - D) `ERROR`

12. **Quelle affirmation compare correctement Gazebo et RViz ?**
    - A) RViz est le simulateur physique et Gazebo affiche les topics
    - B) On lance Gazebo sur le robot réel pour voir sa carte
    - C) Gazebo simule la physique et les capteurs ; RViz visualise les données ROS 2 (sans rien simuler)
    - D) Ils sont strictement identiques

13. **Pourquoi ajoute-t-on l'option `-Y` dans `ssh -Y pal@10.68.0.1` sur le TP TIAGo ?**
    - A) Pour accepter automatiquement le mot de passe `pal`
    - B) Pour activer le transfert graphique X11 afin d'afficher RViz sur son PC portable
    - C) Pour fixer automatiquement `ROS_DOMAIN_ID=3`
    - D) Pour forcer l'utilisation de CycloneDDS

14. **Quel est le rôle de la variable `ROS_DOMAIN_ID` ?**
    - A) Définir l'adresse IP du robot
    - B) Calculer les ports UDP utilisés par DDS pour isoler des groupes de nœuds ROS 2 sur un même réseau
    - C) Choisir entre C++ et Python
    - D) Limiter la vitesse maximale du robot

15. **Pour commander la base mobile à entraînement différentiel du TIAGo via `geometry_msgs/msg/Twist`, quels champs sont utiles ?**
    - A) `linear.x` et `linear.y`
    - B) `linear.x` et `angular.z`
    - C) `linear.z` et `angular.x`
    - D) `angular.x` et `angular.y`

16. **Pourquoi la navigation du TIAGo combine-t-elle un LIDAR 2D et une caméra RGB-D 3D ?**
    - A) Le LIDAR ne fonctionne pas dans le noir
    - B) La caméra 3D détecte les obstacles situés au-dessus ou en dessous du plan horizontal du LIDAR (ex. plateau de table)
    - C) Le LIDAR ne sert qu'en simulation Gazebo
    - D) La caméra remplace les roues motrices

17. **Pourquoi ne faut-il JAMAIS lancer les modules `slam` et `localization` en même temps sur le TIAGo ?**
    - A) Cela vide la batterie en 2 minutes
    - B) Tous deux estiment la pose du robot dans la carte et publient en conflit la même transformation (`map -> odom`) / carte
    - C) Le joystick est désactivé
    - D) RViz ne peut afficher qu'un seul topic à la fois

18. **Que produit la commande `ros2 run nav2_map_server map_saver_cli -t /map -f my_map --free 0.196 --occ 0.65` ?**
    - A) Un fichier `.bag` contenant les scans laser
    - B) Une image `.pgm` (grille d'occupation) et un fichier `.yaml` (métadonnées : résolution, origine, seuils)
    - C) Un fichier `.urdf` du bâtiment
    - D) Un exécutable C++ de navigation

19. **Dans RViz, à quoi correspond le nuage de petites flèches rouges pendant la localisation ?**
    - A) Les commandes du joystick
    - B) Les particules du filtre AMCL représentant les hypothèses de position/orientation du robot
    - C) Les rayons du LIDAR
    - D) Le chemin calculé par le planificateur global

20. **Tu cliques sur `Goal position` dans RViz mais le TIAGo réel ne bouge pas. Tu fais `ros2 topic echo /joy_priority` et tu lis `true`. Que dois-tu faire ?**
    - A) Relancer Gazebo
    - B) Appuyer sur le bouton `Start` du joystick pour rendre la main à la navigation (`false`)
    - C) Démarrer le module `slam` en plus de `localization`
    - D) Passer `ROS_LOCALHOST_ONLY=1`

<details>
<summary><strong>Afficher le corrigé du QCM (20/20)</strong></summary>

1. **B** — ROS 2 est un middleware open-source modulaire/distribué basé sur DDS, pas un OS.
2. **B** — Plus de `roscore`/ROS Master en ROS 2 : découverte décentralisée via DDS.
3. **B** — `rclcpp` (C++) et `rclpy` (Python). (`roscpp`/`rospy` c'est ROS 1.)
4. **C** — Une Action (Goal / Feedback / Result + Cancel).
5. **B** — Dans `.srv` : Requête `---` Réponse. *(C'est dans `.action` qu'il y a deux `---` pour Goal / Result / Feedback.)*
6. **C** — `ros2 topic hz <topic>`.
7. **B** — Il faut sourcer `install/setup.bash` dans chaque nouveau terminal (et `colcon build` se lance bien à la racine du workspace).
8. **B** — `setup.py` (section `entry_points` → `console_scripts`).
9. **C** — `spin` garde le nœud vivant et exécute les callbacks au fil des événements.
10. **A** — Uniquement les messages publiés sur les topics.
11. **B** — `INFO` (affiche `INFO`, `WARN`, `ERROR`, `FATAL`, mais masque `DEBUG`).
12. **C** — Gazebo = simulateur physique (uniquement en simulation) ; RViz = visualiseur 3D (simulation ET robot réel).
13. **B** — `-Y` active le transfert X11 pour afficher les fenêtres graphiques (RViz) sur le PC.
14. **B** — DDS utilise `ROS_DOMAIN_ID` (0 à 232) pour calculer les ports UDP et isoler les systèmes ROS 2 sur un réseau.
15. **B** — Entraînement différentiel (non-holonome) : avance/recule (`linear.x`) et tourne autour de Z (`angular.z`), pas de glissement latéral `linear.y`.
16. **B** — Le LIDAR 2D ne balaie qu'un plan horizontal bas ; la caméra RGB-D projette les obstacles 3D (plateaux de table, etc.) dans les costmaps.
17. **B** — Conflit sur l'estimation de pose et la transformation TF `map -> odom`.
18. **B** — `.pgm` (image de la carte) + `.yaml` (métadonnées). On charge ensuite le `.yaml` avec `/map_server/load_map`.
19. **B** — Les particules du filtre AMCL (*Adaptive Monte Carlo Localization*).
20. **B** — `/joy_priority` à `true` signifie que le joystick garde la priorité sur la navigation ; appuyer sur `Start` redonne la main à la navigation.

</details>
