
import subprocess
import json
import yaml
import joblib
import mlflow
import mlflow.sklearn

# Lire les paramètres
P = yaml.safe_load(open('params.yaml'))

# Configurer MLflow
mlflow.set_tracking_uri('http://127.0.0.1:5000')
mlflow.set_experiment('tp2-pipeline')

# Créer une exécution parente
with mlflow.start_run(run_name='pipeline'):

    # Exécuter les trois étapes
    for etape in ['preparer', 'entrainer', 'evaluer']:

        # Créer une exécution enfant
        with mlflow.start_run(run_name=etape, nested=True):

            subprocess.run(
                ['python', f'src/{etape}.py'],
                check=True
            )

    # Charger les métriques
    mets = json.load(open('reports/metrics.json'))

    # Enregistrer les paramètres
    mlflow.log_params({
        **P['preparation'],
        **P['entrainement']
    })

    # Enregistrer les métriques
    mlflow.log_metrics(mets)

    # Enregistrer la matrice de confusion
    mlflow.log_artifact('reports/confusion.png')

    # Règle de validation
    seuil = P['validation']['seuil_f1']

    if mets['f1'] >= seuil:

        mlflow.sklearn.log_model(
            joblib.load('models/model.pkl'),
            name='model',
            registered_model_name='fraude-tp2',
            skops_trusted_types=['sklearn.tree._tree.Tree']
        )

        print(
            f"modele accepte (F1 {mets['f1']} >= {seuil}) et enregistre"
        )

    else:
        mlflow.set_tag('statut', 'refuse')
        raise SystemExit(
            f"modele refuse : F1 {mets['f1']} < seuil {seuil}"
        )
