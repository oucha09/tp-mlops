
import subprocess
import json
import yaml
import sys
import mlflow

# Nom du binôme
BINOME = sys.argv[1]

# Charger les paramètres
P = yaml.safe_load(open('params.yaml'))

# Configurer MLflow
mlflow.set_tracking_uri('http://127.0.0.1:5000')
mlflow.set_experiment('defi-tp2')

with mlflow.start_run(run_name=BINOME):

    # Exécuter les étapes
    for etape in ['valider', 'preparer', 'entrainer', 'evaluer']:
        subprocess.run(
            ['python', f'src/{etape}.py'],
            check=True
        )

    # Charger les résultats
    mets = json.load(open('reports/metrics.json'))
    mes = json.load(open('reports/mesures.json'))

    # Vérifier les contraintes
    ok = (
        mes['taille_mo'] <= P['defi']['taille_max_mo']
        and mes['latence_ms'] <= P['defi']['latence_max_ms']
    )

    # Enregistrer les résultats dans MLflow
    mlflow.log_params(P['entrainement'])
    mlflow.log_metrics({**mets, **mes})

    mlflow.set_tags({
        'binome': BINOME,
        'contraintes': 'ok' if ok else 'hors-contraintes'
    })

    print(
        f"{BINOME} : F1 {mets['f1']} | "
        f"{mes['taille_mo']} Mo | {mes['latence_ms']} ms"
        f" | contraintes {'OK' if ok else 'NON respectees'}"
    )
