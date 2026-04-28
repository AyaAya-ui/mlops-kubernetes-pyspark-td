# Lyon 2 — MLOps & Data Engineering — Rendus TD 2026

## 📁 Structure du projet

```
rendu/
├── kubernetes/              # TD Kubernetes — Orchestration de conteneurs
├── lyon2-nosql-main/        # TD NoSQL — Redis, MongoDB, OrientDB
├── pyspark-tutorial-master/ # TD PySpark — RDD, SparkSQL, Machine Learning
└── mlops_iris/              # Projet Iris MLOps
```

---

## 1. 🐳 Kubernetes

Déploiement et orchestration d'applications conteneurisées avec Kubernetes.

### Sections couvertes :

**1-quickstart** — API REST FastAPI déployée en 3 versions (`v0.1.0`, `v0.2.0`, `v0.3.0`) avec Pods, Deployments (10 replicas), Services NodePort et Namespaces (dev / qualif / prod).

**2-iris** — Application fullstack de classification Iris : backend ML (Logistic Regression, Random Forest, SVM) + frontend Streamlit, le tout déployé sur Kubernetes avec services ClusterIP et NodePort.

**3-strategies** — Trois stratégies de déploiement sans interruption de service :
- **Rolling Update** : mise à jour progressive des pods
- **Blue/Green** : bascule instantanée entre deux versions
- **Canary** : déploiement progressif (90% stable / 10% nouvelle version)

**4-advanced** — Pratiques avancées : ConfigMaps et Secrets pour l'injection de variables d'environnement, PersistentVolumeClaim avec PostgreSQL pour la persistance des données, et CronJob pour les tâches planifiées.

**5-ai-workloads** — Agent IA avec le modèle Mistral (via Ollama) connecté à un serveur MCP (FastMCP) exposant des outils mathématiques. L'agent pose 5 questions et utilise les outils pour calculer les réponses. Déployé via Docker Compose et Kubernetes.

---

## 2. 🗄️ NoSQL

Prise en main de trois bases de données NoSQL aux paradigmes différents.

**1-redis** — Base de données clé-valeur : manipulation de chaînes, listes, ensembles triés (leaderboard) et hachages. Utilisation du client Python `redis-py`.

**2-mongo** — Base de données orientée documents : insertion de films et utilisateurs, requêtes de filtrage, agrégations et système de recommandation basé sur les achats communs avec PyMongo.

**3-orientdb** — Base de données graphe : création d'un graphe de dieux grecs (Zeus, Héra, Poséidon...) avec relations de parenté, puis d'un système de recommandation e-commerce basé sur les achats. Requêtes de traversée de graphe avec pyorient.

---

## 3. ⚡ PySpark

Traitement de données distribuées avec Apache Spark.

**1-novice — Initiation RDD** — Manipulation des RDD (Resilient Distributed Datasets) : chargement de fichiers CSV, transformations (`map`, `flatMap`, `filter`), actions (`reduce`, `count`, `collect`), jointures et agrégations sur un dataset d'assurances.

**2-novice — Word Count** — Comptage de mots classique avec PySpark : `flatMap` + `map` + `reduceByKey`, illustration du paradigme MapReduce distribué.

**3-advanced — SparkSQL** — DataFrames et SQL distribué : création de DataFrames depuis des RDD, requêtes SQL avec `groupBy` + `avg`, lecture de CSV avec inférence de schéma, agrégations par comté sur un dataset d'assurances.

**3-advanced — ML avec Spark** — Pipeline de Machine Learning complet sur le dataset Titanic : nettoyage des données (`fillna`, suppression de colonnes), extraction de la civilité (regex), encodage one-hot, assemblage de features et entraînement de modèles de régression logistique (MLlib et ML) avec AUC > 0.70.

---

## 🛠️ Technologies utilisées

| Catégorie | Technologies |
|-----------|-------------|
| Orchestration | Kubernetes, Docker, Docker Compose |
| API & Frontend | FastAPI, Streamlit, uvicorn |
| IA | PydanticAI, FastMCP, Ollama (Mistral) |
| NoSQL | Redis, MongoDB, OrientDB |
| Big Data | Apache Spark (PySpark 4.0), SparkSQL, MLlib |
| ML | scikit-learn (LogisticRegression, RandomForest, SVM) |
| Langage | Python 3.9 / 3.11 |

---

## 🚀 Lancement rapide

### Kubernetes
```bash
cd kubernetes
# Voir README.md dans ce dossier pour les instructions complètes
```

### NoSQL (Docker requis)
```bash
docker run -d --name redis -p 6379:6379 redis:7
docker run -d --name mongodb -p 27017:27017 mongo:6
docker run -d --name orientdb -p 2424:2424 -p 2480:2480 \
  -e ORIENTDB_ROOT_PASSWORD=root orientdb:2.2
```

### PySpark
```bash
conda activate pyspark39
set JAVA_HOME=C:\Program Files\Java\jdk-17
set PYSPARK_PYTHON=C:\Users\ayame\anaconda3\envs\pyspark39\python.exe
jupyter notebook
```
