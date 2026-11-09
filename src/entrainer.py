
import yaml
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier

# Lire les paramètres d'entraînement
p = yaml.safe_load(open('params.yaml'))['entrainement']

# Charger les données d'entraînement
tr = pd.read_csv('data/prepare/train.csv')

# Séparer les variables explicatives et la cible
X = tr.drop(columns='fraude')
y = tr['fraude']

# Créer et entraîner le modèle
m = RandomForestClassifier(
    n_estimators=p['n_estimators'],
    max_depth=p['max_depth'],
    random_state=42
).fit(X, y)

# Enregistrer le modèle
joblib.dump(m, 'models/model.pkl')

print('entrainement : modele ecrit dans models/model.pkl')
