def test_reject_empty_note_fields(client):
    r = client.post("/notes/", json={"title": "", "content": "hello"})
    assert r.status_code == 422

    r = client.post("/notes/", json={"title": "Hi", "content": ""})
    assert r.status_code == 422


def test_reject_empty_patch_payload(client):
    r = client.post("/notes/", json={"title": "Test", "content": "Body"})
    note_id = r.json()["id"]

    r = client.patch(f"/notes/{note_id}", json={})
    assert r.status_code == 422


def test_reject_invalid_sort_field(client):
    r = client.get("/notes/", params={"sort": "not_a_field"})
    assert r.status_code == 422


def test_delete_note_and_action_item(client):
    note = client.post("/notes/", json={"title": "Delete me", "content": "Soon gone"}).json()
    r = client.delete(f"/notes/{note['id']}")
    assert r.status_code == 204
    assert client.get(f"/notes/{note['id']}").status_code == 404

    item = client.post("/action-items/", json={"description": "Delete me too"}).json()
    r = client.delete(f"/action-items/{item['id']}")
    assert r.status_code == 204
    assert client.get(f"/action-items/{item['id']}").status_code == 404


def test_get_single_action_item(client):
    item = client.post("/action-items/", json={"description": "Lookup me"}).json()
    r = client.get(f"/action-items/{item['id']}")
    assert r.status_code == 200
    assert r.json()["description"] == "Lookup me"
