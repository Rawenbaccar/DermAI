#  DermAI – Détection du cancer de la peau par Intelligence Artificielle

DermAI est une application web développée avec Flask permettant de détecter automatiquement des lésions cutanées (bénignes ou malignes) à partir d’images, en utilisant un modèle de Deep Learning basé sur VGG16.

---
---

##  Aperçu de l'application

###  Page de connexion
<img width="1338" height="579" alt="image" src="https://github.com/user-attachments/assets/dae358e8-9880-4cc0-99a1-0cdadbdf4690" />



###  Tableau de bord
<img width="1358" height="591" alt="image" src="https://github.com/user-attachments/assets/79c2b808-027f-429e-a494-c80ec8a0ad4f" />


###  Résultat d'analyse
<img width="1326" height="579" alt="image" src="https://github.com/user-attachments/assets/5eed4be2-e0bb-491d-8ae7-7843bb38c9d2" />


###  Historique des patients
<img width="1342" height="579" alt="image" src="https://github.com/user-attachments/assets/7e0af2a8-0bf1-4479-a9a1-1aab87167ae1" />


##  Fonctionnalités principales

*  Authentification utilisateur (login / logout)
*  Tableau de bord interactif :

  * Nombre total de patients
  * Analyses effectuées aujourd’hui
  * Nombre de cas malins détectés
*  Analyse intelligente d’images dermatologiques
*  Enregistrement des patients et résultats
*  Historique complet des analyses
*  Upload et affichage des images

---

##  Modèle d’Intelligence Artificielle

Le modèle utilisé est basé sur l’architecture **VGG16** et permet de classifier les images en deux catégories :

*  **Benign (Bénin)**
*  **Malignant (Malin)**

---

##  Technologies utilisées

* **Backend** : Flask (Python)
* **Frontend** : HTML, CSS, Bootstrap
* **Base de données** : MySQL
* **Machine Learning** : TensorFlow / Keras
* **Traitement d’image** : PIL

---

##  Structure du projet

```
DermAI/
│── app.py
│── model/
│   └── vgg16_skin_cancer.h5  (non inclus)
│── templates/
│── static/
│   └── uploads/
│── README.md
```

---

##  Installation et exécution

### 1. Cloner le projet

```bash
git clone https://github.com/Rawenbaccar/DermAI.git
cd DermAI
```

---

### 2. Installer les dépendances

```bash
pip install flask tensorflow numpy mysql-connector-python pillow
```

---

### 3. Configurer la base de données

Créer la base :

```sql
CREATE DATABASE skin_cancer_db;
```

Créer les tables :

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(255)
);

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    result VARCHAR(50),
    probability FLOAT,
    image_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

##  Télécharger le modèle IA

!!!  Le modèle n’est pas inclus dans ce repository car sa taille dépasse la limite de GitHub  !!!

 Télécharger le modèle ici :
**https://drive.google.com/file/d/1Dc7BO_6BRV7YXAuRw4SxDXLboPoa2O2t/view?usp=drive_link**

Puis placer le fichier dans :

```
model/vgg16_skin_cancer.h5
```

---

##  Lancer l’application

```bash
python app.py
```

Puis ouvrir dans le navigateur :

```
http://127.0.0.1:5000
```

---

##  Remarques importantes

*  Les mots de passe ne sont pas encore sécurisés (hashage recommandé)
*  Les images uploadées sont stockées dans `static/uploads/`
*  Le modèle doit être téléchargé manuellement

---

##  Auteur

**Rawen Baccar**
Élève ingénieure en Technologies Avancées.


