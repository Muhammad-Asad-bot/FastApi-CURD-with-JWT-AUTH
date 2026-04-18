def test_task_crud_and_authorization(client):
    client.post("/auth/register", json={"email": "u1@u.com", "password": "pass1234"})
    login1 = client.post(
        "/auth/login",
        data={"username": "u1@u.com", "password": "pass1234"},
    )
    token1 = login1.json()["access_token"]

    p = client.post(
        "/projects/",
        json={"name": "proj1", "description": "desc"},
        headers={"Authorization": f"Bearer {token1}"},
    )
    assert p.status_code == 200
    project_id = p.json()["id"]

    t = client.post(
        "/tasks/",
        json={
            "title": "t1",
            "description": "x",
            "status": "todo",
            "due_date": "2099-01-01T00:00:00",
            "priority": "high",
            "project_id": project_id,
        },
        headers={"Authorization": f"Bearer {token1}"},
    )
    assert t.status_code == 200
    task_id = t.json()["id"]

    tasks = client.get("/tasks/", headers={"Authorization": f"Bearer {token1}"})
    assert tasks.status_code == 200
    assert len(tasks.json()) >= 1

    updated = client.put(
        f"/tasks/{task_id}",
        json={"status": "in-progress"},
        headers={"Authorization": f"Bearer {token1}"},
    )
    assert updated.status_code == 200
    assert updated.json()["status"] == "in-progress"

    client.post("/auth/register", json={"email": "u2@u.com", "password": "pass1234"})
    login2 = client.post(
        "/auth/login",
        data={"username": "u2@u.com", "password": "pass1234"},
    )
    token2 = login2.json()["access_token"]
    forbidden = client.put(
        f"/tasks/{task_id}",
        json={"status": "done"},
        headers={"Authorization": f"Bearer {token2}"},
    )
    assert forbidden.status_code == 404

    deleted = client.delete(
        f"/tasks/{task_id}", headers={"Authorization": f"Bearer {token1}"}
    )
    assert deleted.status_code == 200
    assert deleted.json()["is_deleted"] is True
