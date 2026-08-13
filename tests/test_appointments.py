def create_patient(client):
    return client.post(
        "/patients",
        json={"name": "Alice", "email": "alice@example.com", "phone": "999"},
    ).json()


def create_doctor(client):
    return client.post(
        "/doctors",
        json={"name": "Dr. Smith", "specialization": "Cardiology"},
    ).json()


def appointment_payload(patient_id, doctor_id, start, end):
    return {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": start,
        "appointment_end": end,
    }


def test_successful_appointment_creation_and_get(client):
    patient = create_patient(client)
    doctor = create_doctor(client)

    payload = appointment_payload(
        patient["id"], doctor["id"], "2026-08-20T10:00:00", "2026-08-20T11:00:00"
    )
    response = client.post("/appointments", json=payload)
    assert response.status_code == 201
    appointment = response.json()

    assert client.get("/appointments").status_code == 200
    assert client.get(f"/appointments/{appointment['id']}").status_code == 200


def test_overlapping_appointment_rejected(client):
    patient = create_patient(client)
    doctor = create_doctor(client)

    first = appointment_payload(
        patient["id"], doctor["id"], "2026-08-20T10:00:00", "2026-08-20T11:00:00"
    )
    assert client.post("/appointments", json=first).status_code == 201

    overlap = appointment_payload(
        patient["id"], doctor["id"], "2026-08-20T10:30:00", "2026-08-20T11:30:00"
    )
    response = client.post("/appointments", json=overlap)
    assert response.status_code == 409


def test_back_to_back_appointment_allowed(client):
    patient = create_patient(client)
    doctor = create_doctor(client)

    first = appointment_payload(
        patient["id"], doctor["id"], "2026-08-20T10:00:00", "2026-08-20T11:00:00"
    )
    second = appointment_payload(
        patient["id"], doctor["id"], "2026-08-20T11:00:00", "2026-08-20T12:00:00"
    )

    assert client.post("/appointments", json=first).status_code == 201
    assert client.post("/appointments", json=second).status_code == 201


def test_missing_patient_or_doctor_rejected(client):
    response = client.post(
        "/appointments",
        json=appointment_payload(999, 999, "2026-08-20T10:00:00", "2026-08-20T11:00:00"),
    )
    assert response.status_code == 404


def test_invalid_appointment_range(client):
    patient = create_patient(client)
    doctor = create_doctor(client)

    response = client.post(
        "/appointments",
        json=appointment_payload(
            patient["id"], doctor["id"], "2026-08-20T11:00:00", "2026-08-20T10:00:00"
        ),
    )
    assert response.status_code == 422


def test_missing_appointment(client):
    assert client.get("/appointments/999").status_code == 404
