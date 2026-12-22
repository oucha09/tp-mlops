import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

# Charger le modèle et les données
m = joblib.load('models/model.pkl')
df = pd.read_csv('data/transactions.csv')

# Séparer les variables explicatives et la cible
X, y = df.drop(columns='fraude'), df['fraude']

# Même découpage que dans les TP précédents
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Dossier de Mme Benali
CAS = pd.DataFrame([{
    'montant': 1800.0,
    'anciennete': 30,
    'freq_24h': 4,
    'nuit': 1
}])
