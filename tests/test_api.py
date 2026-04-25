from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SAMPLE_CSV = """name,gender,college_tier,experience,selected
Rahul Sharma,Male,1,3,1
Anita Rao,Female,2,4,0
Kiran Das,Female,3,2,0
Arjun Mehta,Male,2,5,1
"""


def test_upload_bias_metrics_and_simulate_flow():
    upload_response = client.post(
        "/upload",
        files={"file": ("dataset.csv", SAMPLE_CSV, "text/csv")},
    )
    assert upload_response.status_code == 200
    upload_data = upload_response.json()
    assert upload_data["rows"] == 4
    assert upload_data["columns"] == 5

    metrics_response = client.get("/bias-metrics")
    assert metrics_response.status_code == 200
    metrics = metrics_response.json()
    assert "gender_bias" in metrics
    assert "college_bias" in metrics
    assert set(metrics["college_bias"].keys()) == {"Tier1", "Tier2", "Tier3"}

    sim_response = client.post(
        "/simulate",
        json={
            "name": "Rahul Sharma",
            "gender": "Male",
            "college_tier": 1,
            "experience": 3,
        },
    )
    assert sim_response.status_code == 200
    sim_data = sim_response.json()
    assert set(sim_data.keys()) == {"original_result", "modified_result", "bias_detected"}


def test_fix_suggestions_endpoint():
    response = client.get("/fix-suggestions")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 3

