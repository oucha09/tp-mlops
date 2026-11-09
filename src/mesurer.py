
import os
import json
import time
import statistics
import joblib
import pandas as pd

# Charger le modèle
m = joblib.load('models/model.pkl')

# Charger les données de test
X = pd.read_csv('data/prepare/test.csv').drop(columns='fraude')

# Mesurer la taille du modèle
taille = os.path.getsize('models/model.pkl') / 1e6

# Premier appel pour chauffer le modèle
m.predict(X)

# Mesurer le temps de prédiction 20 fois
t = []

for _ in range(20):
    debut = time.perf_counter()
    m.predict(X)
    t.append((time.perf_counter() - debut) * 1000)

# Calculer la latence médiane
latence = statistics.median(t)

# Enregistrer les mesures
json.dump(
    {
        'taille_mo': round(taille, 2),
        'latence_ms': round(latence, 1)
    },
    open('reports/mesures.json', 'w'),
    indent=2
)

print(
    f'taille : {taille:.2f} Mo | '
    f'latence : {latence:.1f} ms pour {len(X)} lignes'
)
