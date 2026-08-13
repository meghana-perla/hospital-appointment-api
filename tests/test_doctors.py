def test_doctor_api(client):
    response = client.post(
        "/doctors",
        json={"name": "Dr. Smith", "specialization": "Cardiology"},
    )
    assert response.status_code == 201
    doctor = response.json()

    assert client.get("/doctors").status_code == 200
    assert client.get(f"/doctors/{doctor['id']}").status_code == 200
    assert client.get("/doctors/999").status_code == 404


def test_invalid_doctor_request(client):
    response = client.post("/doctors", json={"name": "", "specialization": ""})
    assert response.status_code == 422
