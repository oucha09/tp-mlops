
import json
import joblib
import pandas as pd

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt

from sklearn.metrics import (
    f1_score,
    precision_score,
    recall_score,
    ConfusionMatrixDisplay
)

# Charger les données de test
te = pd.read_csv('data/prepare/test.csv')

# Séparer X et y
X = te.drop(columns='fraude')
y = te['fraude']

# Charger le modèle entraîné
m = joblib.load('models/model.pkl')

# Effectuer les prédictions
pred = m.predict(X)

# Calculer les métriques
mets = {
    'f1': round(f1_score(y, pred), 4),
    'precision': round(precision_score(y, pred), 4),
    'recall': round(recall_score(y, pred), 4)
}

# Sauvegarder les métriques
json.dump(mets, open('reports/metrics.json', 'w'), indent=2)

# Générer la matrice de confusion
ConfusionMatrixDisplay.from_predictions(y, pred)

plt.savefig(
    'reports/confusion.png',
    dpi=110,
    bbox_inches='tight'
)

print('evaluation :', mets)
