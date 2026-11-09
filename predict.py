
import mlflow
import pandas as pd

# Connexion au serveur MLflow
mlflow.set_tracking_uri('http://127.0.0.1:5000')

# Chargement du modèle via son alias
m = mlflow.pyfunc.load_model(
    'models:/fraude-tp1@production'
)

# Nouvelle transaction
X = pd.DataFrame([{
    'montant': 8500.0,
    'anciennete': 3,
    'freq_24h': 9,
    'nuit': 1
}])

# Prédiction
prediction = m.predict(X)

print('prediction :', prediction)
