def test_patient_api(client):
    response = client.post(
        "/patients",
        json={"name": "Alice", "email": "alice@example.com", "phone": "9999999999"},
    )
    assert response.status_code == 201
    patient = response.json()
    assert patient["name"] == "Alice"

    assert client.get("/patients").status_code == 200
    assert client.get(f"/patients/{patient['id']}").status_code == 200
    assert client.get("/patients/999").status_code == 404


def test_duplicate_patient_email(client):
    payload = {"name": "Alice", "email": "alice@example.com", "phone": "111"}
    assert client.post("/patients", json=payload).status_code == 201
    assert client.post("/patients", json=payload).status_code == 409


def test_invalid_patient_request(client):
    response = client.post(
        "/patients",
        json={"name": "", "email": "not-an-email", "phone": ""},
    )
    assert response.status_code == 422
