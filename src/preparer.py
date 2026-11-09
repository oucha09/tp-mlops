
import yaml
import os
import pandas as pd

from sklearn.model_selection import train_test_split

# Lire les paramètres
p = yaml.safe_load(open('params.yaml'))['preparation']

# Charger les données brutes
df = pd.read_csv('data/transactions.csv')

# Diviser les données en Train et Test
tr, te = train_test_split(
    df,
    test_size=p['test_size'],
    random_state=p['random_state']
)

# Créer le dossier de sortie
os.makedirs('data/prepare', exist_ok=True)

# Enregistrer les deux fichiers
tr.to_csv('data/prepare/train.csv', index=False)
te.to_csv('data/prepare/test.csv', index=False)

print('preparation :', len(tr), 'lignes train /', len(te), 'lignes test')
