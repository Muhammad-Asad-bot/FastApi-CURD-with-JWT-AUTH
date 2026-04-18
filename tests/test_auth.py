def test_register_and_login(client):
    resp = client.post("/auth/register", json={"email": "a@a.com", "password": "secret123"})
    assert resp.status_code == 200
    assert resp.json()["email"] == "a@a.com"

    login = client.post(
        "/auth/login",
        data={"username": "a@a.com", "password": "secret123"},
    )
    assert login.status_code == 200
    assert "access_token" in login.json()
