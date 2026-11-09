
import joblib
import numpy as np
import pandas as pd

from sklearn.metrics import confusion_matrix

# Coûts des erreurs
COUT_FN = 1000
COUT_FP = 50

# Charger les données de test
te = pd.read_csv('data/prepare/test.csv')

# Charger le modèle
m = joblib.load('models/model.pkl')

# Calculer les probabilités de fraude
proba = m.predict_proba(
    te.drop(columns='fraude')
)[:, 1]

# Fonction de calcul du coût
def cout(seuil):
    tn, fp, fn, tp = confusion_matrix(
        te['fraude'],
        (proba >= seuil).astype(int)
    ).ravel()

    return COUT_FN * fn + COUT_FP * fp, fn, fp

# Coût avec le seuil classique
print('seuil 0.50 :', cout(0.50))

# Rechercher le meilleur seuil
meilleur_cout = float('inf')
meilleur_seuil = None
meilleur_fn = None
meilleur_fp = None

for seuil in np.arange(0.05, 0.96, 0.01):

    resultat, fn, fp = cout(seuil)

    if resultat < meilleur_cout:
        meilleur_cout = resultat
        meilleur_seuil = seuil
        meilleur_fn = fn
        meilleur_fp = fp

print('Meilleur seuil :', round(meilleur_seuil, 2))
print('Coût minimal :', meilleur_cout, 'MAD')
print('Fraudes manquées :', meilleur_fn)
print('Fausses alertes :', meilleur_fp)
