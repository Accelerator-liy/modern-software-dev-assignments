def test_create_tag_and_attach_to_note(client):
    note = client.post("/notes/", json={"title": "Tagged note", "content": "Body"}).json()
    tag = client.post("/tags/", json={"name": "backend"}).json()
    assert tag["name"] == "backend"

    r = client.post(f"/tags/{tag['id']}/notes/{note['id']}")
    assert r.status_code == 200

    r = client.get("/tags/")
    assert r.status_code == 200
    tags = r.json()
    assert any(item["name"] == "backend" for item in tags)

    r = client.delete(f"/tags/{tag['id']}/notes/{note['id']}")
    assert r.status_code == 204


def test_reject_duplicate_tag(client):
    client.post("/tags/", json={"name": "duplicate"})
    r = client.post("/tags/", json={"name": "duplicate"})
    assert r.status_code == 409
