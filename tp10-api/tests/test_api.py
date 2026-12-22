from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["statut"] == "ok"


def test_prediction():
    response = client.post(
        "/v1/predict",
        json={
            "montant": 1500,
            "anciennete": 120,
            "freq_24h": 3,
            "nuit": 1
        }
    )
    assert response.status_code == 200
    assert "fraude" in response.json()
    assert response.json()["version_modele"] == "1.0.0"


def test_montant_negatif():
    response = client.post(
        "/v1/predict",
        json={
            "montant": -5,
            "anciennete": 120,
            "freq_24h": 3,
            "nuit": 1
        }
    )
    assert response.status_code == 422


def test_champ_manquant():
    response = client.post(
        "/v1/predict",
        json={
            "montant": 1500,
            "anciennete": 120,
            "nuit": 1
        }
    )
    assert response.status_code == 422


def test_champ_inconnu():
    response = client.post(
        "/v1/predict",
        json={
            "montant": 1500,
            "anciennete": 120,
            "freq_24h": 3,
            "nuit": 1,
            "pays": "MA"
        }
    )
    assert response.status_code == 422
