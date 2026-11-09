
import mlflow
from mlflow import MlflowClient

# Connexion au serveur MLflow
mlflow.set_tracking_uri('http://127.0.0.1:5000')

# Remplacer par le Run ID récupéré dans MLflow
RUN_ID = '0192fd334ef54f92b3af3d2cb9c3a865'

# Enregistrer le modèle
mv = mlflow.register_model(
    f'runs:/{RUN_ID}/model',
    'fraude-tp1'
)

# Attribuer l'alias production
MlflowClient().set_registered_model_alias(
    'fraude-tp1',
    'production',
    mv.version
)

print('version', mv.version, 'promue en production')
