
import sys
import pandas as pd

# Choisir le fichier à vérifier
fichier = (
    sys.argv[1]
    if len(sys.argv) > 1
    else 'data/transactions.csv'
)

df = pd.read_csv(fichier)

erreurs = []

# Vérifier les colonnes attendues
colonnes = ['montant', 'anciennete', 'freq_24h', 'nuit', 'fraude']

if not set(colonnes).issubset(df.columns):
    erreurs.append('colonnes attendues manquantes')

else:
    # Vérifier les valeurs manquantes
    if df.isnull().any().any():
        erreurs.append(
            f"valeurs manquantes : {int(df.isnull().sum().sum())}"
        )

    # Vérifier les montants
    if (df['montant'] <= 0).any():
        erreurs.append(
            f"montants <= 0 : {int((df['montant'] <= 0).sum())} lignes"
        )

    # Vérifier la colonne nuit
    if not df['nuit'].isin([0, 1]).all():
        erreurs.append('nuit doit valoir 0 ou 1')

    # Vérifier la fréquence
    if (df['freq_24h'] < 1).any():
        erreurs.append('freq_24h doit être >= 1')

    # Vérifier le taux de fraude
    taux = df['fraude'].mean()

    if not 0.01 <= taux <= 0.50:
        erreurs.append('taux de fraude hors limites')

# Afficher les erreurs ou valider
if erreurs:
    print('VALIDATION ECHOUEE')

    for e in erreurs:
        print(' -', e)

    sys.exit(1)

print(
    f'validation OK : {len(df)} lignes, '
    f'taux de fraude {df.fraude.mean():.1%}'
)
