def _create_notes(client, count: int) -> list[dict]:
    notes = []
    for index in range(count):
        response = client.post(
            "/notes/",
            json={"title": f"Note {index}", "content": f"Content {index}"},
        )
        assert response.status_code == 201
        notes.append(response.json())
    return notes


def _create_action_items(client, descriptions: list[str]) -> list[dict]:
    items = []
    for description in descriptions:
        response = client.post("/action-items/", json={"description": description})
        assert response.status_code == 201
        items.append(response.json())
    return items


def test_notes_pagination_with_skip_and_limit(client):
    _create_notes(client, 5)
    all_notes = client.get("/notes/", params={"limit": 50}).json()
    page = client.get("/notes/", params={"skip": 2, "limit": 2}).json()

    assert len(page) == 2
    assert [note["id"] for note in page] == [item["id"] for item in all_notes[2:4]]


def test_notes_sorting_ascending_and_descending(client):
    notes = _create_notes(client, 3)
    ascending = client.get("/notes/", params={"sort": "id", "limit": 10}).json()
    descending = client.get("/notes/", params={"sort": "-id", "limit": 10}).json()

    assert [note["id"] for note in ascending] == sorted(note["id"] for note in notes)
    assert [note["id"] for note in descending] == sorted(
        (note["id"] for note in notes),
        reverse=True,
    )


def test_action_items_pagination_and_completed_filter(client):
    _create_action_items(client, ["Open one", "Open two", "Open three"])
    completed_item = client.post("/action-items/", json={"description": "Done"}).json()
    client.put(f"/action-items/{completed_item['id']}/complete")

    open_items = client.get(
        "/action-items/",
        params={"completed": False, "skip": 1, "limit": 1},
    ).json()
    done_items = client.get(
        "/action-items/",
        params={"completed": True, "limit": 10, "sort": "id"},
    ).json()

    assert len(open_items) == 1
    assert open_items[0]["completed"] is False
    assert len(done_items) == 1
    assert done_items[0]["completed"] is True


def test_list_endpoints_return_empty_page_when_skip_past_results(client):
    _create_notes(client, 2)
    page = client.get("/notes/", params={"skip": 10, "limit": 5}).json()
    assert page == []

    items = client.get("/action-items/", params={"skip": 10, "limit": 5}).json()
    assert items == []
