# Comparaison des modèles — TP6

| Critère | Manuel (TP3) | H2O AutoML | FLAML |
|---|---|---|---|
| F1 sur le jeu test | 0.8669 | 0.8623 | 0.8359 |
| Modèle retenu | Random Forest (300 arbres) | Stacked Ensemble | LightGBM |
| Latence médiane | Non mesurée | 275.9 ms | 16.4 ms |
| Latence P95 | Non mesurée | 525.2 ms | 31.9 ms |
| Taille du modèle | 7.8 Mo (référence PDF) | 4.7 Mo (référence PDF) | 44 Ko (référence PDF) |
| Dépendances en production | Python | Python + Java + serveur H2O | Python |
| Explicabilité | Importance des variables disponible | Difficile à expliquer : combinaison de plusieurs modèles | Importance des variables et explications SHAP possibles |

## Commentaire et interprétation

Le modèle manuel du TP3 obtient le meilleur F1 avec 0.8669.
H2O AutoML arrive en deuxième position avec 0.8623, suivi de FLAML avec 0.8359.

Concernant la latence, FLAML est nettement plus rapide avec une médiane de 16.4 ms, contre 275.9 ms pour H2O. Il est donc mieux adapté aux applications nécessitant des prédictions rapides.

En termes de dépendances, H2O nécessite un serveur Java supplémentaire, tandis que FLAML fonctionne comme une bibliothèque Python.

Enfin, le Stacked Ensemble de H2O est plus difficile à interpréter, car il combine plusieurs modèles. Random Forest et LightGBM permettent notamment d'étudier l'importance des variables.

Le test de panne a montré que le service H2O dépend de la disponibilité du serveur H2O et du modèle chargé en mémoire. Après son redémarrage, les prédictions ont échoué avec une erreur 400. En revanche, FLAML a continué à fonctionner normalement.

## Conclusion

Le choix du modèle dépend du contexte de production. Le modèle manuel offre le meilleur F1, tandis que FLAML offre la meilleure latence et une architecture plus légère. H2O propose une recherche AutoML performante, mais son déploiement nécessite davantage de ressources et de dépendances.

