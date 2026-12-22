import sys
import time
import pandas as pd
from flaml import AutoML
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score

budget = int(sys.argv[1]) if len(sys.argv) > 1 else 60

df = pd.read_csv('data/transactions.csv')
X, y = df.drop(columns='fraude'), df['fraude']

Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

t0 = time.time()
a = AutoML()

a.fit(
    Xtr, ytr,
    task='classification',
    metric='f1',
    time_budget=budget,
    verbose=0
)

duree = round(time.time() - t0, 1)
f1 = f1_score(yte, a.predict(Xte))

print('budget', budget, 's | modele', a.best_estimator, '| F1', round(f1, 4))
print('config :', a.best_config)
print('duree r?elle :', duree, 's')
