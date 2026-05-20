from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_home():
    assert client.get("/").status_code == 200

def test_predict():
    res = client.post("/predict", json={"age": 50, "cholesterol": 220})
    assert res.status_code == 200