# Tardis - Analyse et Prédiction du retard de train

## 🎯 Présentation du projet

**TARDIS** est un projet de Data Science dont l’objectif est d’analyser et de prédire les retards de trains à partir de données historiques.

Le projet comprend :
- L’exploration et le nettoyage des données
- La mise en place d’un modèle baseline
- L’entraînement d’un modèle de Machine Learning
- L’évaluation des performances
- Un dashboard interactif avec Streamlit

## 📁 Structure du Projet

.  
├── cleaned_dataset.csv  
├── model.joblib  
├── project_dataset.csv  
├── README.md  
├── requirements.txt  
├── tardis_dashboard.py  
├── tardis_eda.ipynb  
└── tardis_model.ipynb  

## 🚀 Installation et Lancement

### Prérequis

- streamlit
- pandas
- joblib
- numpy
- matplotlib
- seaborn
- ruff

(Voir requirements.txt pour plus d'information sur les prérequis)

### Installation

1. **Cloner le dépôt**
   ```bash
   git@github.com:EpitechBachelorPromo2028/B-DAT-200-MAR-2-1-tardis-3.git
   ```

2. **Créer un Environnement Virtuel et y accéder**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Installer les dépendences**
    ```bash
    pip install streamlit pandas joblib numpy matplotlib seaborn scikit-learn ruff
    ```

4. **Lancement dashboard**
   ```bash
   streamlit run tardis_dashboard.py
   ```

4. **Accéder à l'application**
   - Ouvrez votre navigateur à l'adresse : `http://localhost:8501`

## 🔍 Exécution notebooks

Pour exécuter le notebook, il est nécessaire d'exécuter "Restart" qui redémarre l'interpréteur, puis "Run All" qui execute toutes les cellules du notebook.

## 🛠 Technologies Utilisées

- Notebook Jupyter - Interface de programation
- Python - Langage de programation


### Gestion de projet
- **Git** - Version control
- **GitHub** - Hébergement et collaboration


## 👥 Contributeurs
Ce projet a été développé dans le cadre d'un projet de Product Design à EPITECH par une équipe composée de Lorenzo, Alexia et Celia
