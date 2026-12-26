from unittest.mock import MagicMock
from myApp.app.main import app
from myApp.app.dependencies.ml_model import get_model
from fastapi.testclient import TestClient
import numpy as np
import pytest

declarated_client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_overrides():
    yield
    app.dependency_overrides.clear()

def test_anomaly_input():
    response = declarated_client.post(
        "/predict",
        json={
            "has_claws": "yes",
            "furry": "yes",
            "can_meowing": "yes",
            "n_legs": 50
        }
    )

    assert response.status_code == 422

with TestClient(app) as client:
    def test_success_predict():
        fake_model = MagicMock()
        fake_model.predict_proba.return_value = np.array([[0.2, 0.8]])
        app.dependency_overrides[get_model] = lambda: fake_model

        response = client.post(
            "/predict",
            json={
                "has_claws": "yes",
                "furry": "yes",
                "can_meowing": "yes",
                "n_legs": 4
            }
            )

        assert response.status_code == 200

    def test_rate_limiter():
        responses = []
        for i in range(20):
            response = client.post(
                "/subscribe",
                headers={
                    "Idempotency-Key": f"Halo_{i}"
                }
            )

            responses.append(response)

        assert responses[-1].status_code == 429