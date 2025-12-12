# Systeme-Anti-Spam-Intelligent# Système Anti-Spam Intelligent

Projet de classification d'emails (spam / ham) avec notebooks d'analyse, pipeline de prétraitement
et modèle sauvegardé pour déploiement via une application Streamlit.

Objectif
-------

Fournir une base reproductible pour :
- Explorer et analyser un jeu d'emails
- Prétraiter et transformer le texte
- Entraîner, sélectionner et évaluer des modèles de classification
- Déployer le modèle via une interface Streamlit

Arborescence importante
-----------------------

- `data/`
  - `raw/` : dataset original (ne pas versionner si volumineux)
  - `processed/` : dataset nettoyé et prêt pour l'entraînement
  - `emails_sample.csv` : petit exemple pour tests rapides
- `notebooks/`
  - `01_EDA.ipynb` : exploration des données (statistiques, WordCloud, exemples)
  - `02_Preprocessing.ipynb` : nettoyage, tokenisation, stopwords, stemming/lemmatisation
  - `03_Model_Training.ipynb` : entraînement, sélection d'hyperparamètres et évaluation
- `src/`
  - `preprocessing.py` : fonctions de nettoyage et transformation
  - `train_model.py` : script d'entraînement et d'évaluation
  - `utils.py` : helpers (chargement, métriques, plots)
  - `predict.py` : wrapper pour charger le modèle et prédire un email
- `models/`
  - `spam_classifier_pipeline.joblib` : pipeline final (vectorizer + classifieur)
- `app/`
  - `streamlit_app.py` : interface utilisateur pour tester des emails

Installation
------------

1. Créez un environnement virtuel Python (recommandé) :

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Installez les dépendances :

```powershell
pip install -r requirements.txt
```

Préparer les données
--------------------

Placez vos fichiers bruts dans `data/raw/`. Utilisez `notebooks/02_Preprocessing.ipynb` ou
`src/preprocessing.py` pour nettoyer et produire `data/processed/DataSet_Emails_cleaned_final.csv`.

Utilisation rapide
------------------

- Exécutez les notebooks dans l'ordre : `01_EDA` → `02_Preprocessing` → `03_Model_Training`.
- IMPORTANT : faites le `train_test_split` AVANT toute recherche d'hyperparamètres (GridSearch)
  pour éviter toute fuite de données.
- Lancer l'interface Streamlit locale :

```powershell
streamlit run app/streamlit_app.py
```

Exemples d'utilisation (ligne de commande)
-----------------------------------------

- Pour tester rapidement une phrase avec le pipeline sauvegardé :

```python
from joblib import load
pipe = load('models/spam_classifier_pipeline.joblib')
print(pipe.predict(['Votre message ici']))
```

Points importants / Bonnes pratiques
-----------------------------------

- Split sur texte brut (pas sur matrice TF-IDF) avant GridSearch.
- Sauvegarder le pipeline complet (`joblib.dump(best_pipeline, 'models/...')`) pour
  conserver vectorizer + classifieur ensemble.
- Si le modèle prédit toujours la même classe : vérifiez l'équilibre des classes,
  les paramètres du vectorizer (ex. `min_df`) et l'absence de fuite de données.

Scripts et points d'entrée
-------------------------

- `src/preprocessing.py` : pour reproduire le prétraitement.
- `src/train_model.py` : script CLI possible pour entraîner et sauvegarder le modèle.
- `src/predict.py` : fonction utilitaire `predict_email(text)` qui charge le pipeline et prédit.

Prochaines étapes proposées
--------------------------

- Ajout d'exemples d'exécution détaillés (commandes, outputs attendus).
- Génération d'un script `train_model.py` complet et testable.
- Ajout d'un petit test/unittest pour `predict.py`.
- Optionnel : badge CI, badge license, et instructions pour packaging.

Licence
-------

Ajouter un fichier `LICENSE` (ex. MIT) à la racine si vous comptez partager ce projet publiquement.

---

Si vous voulez, je peux remplacer l'ancien `README.md` par ce fichier (`README_FULL.md`) ou
adapter le contenu (ajouter des exemples ou un mode d'emploi plus détaillé). Indiquez votre préférence.
