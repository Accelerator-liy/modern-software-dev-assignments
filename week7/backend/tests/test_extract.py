from backend.app.services.extract import extract_action_items


def test_extract_action_items():
    text = """
    This is a note
    - TODO: write tests
    - ACTION: review PR
    - Ship it!
    Not actionable
    """.strip()
    items = extract_action_items(text)
    assert "TODO: write tests" in items
    assert "ACTION: review PR" in items
    assert "Ship it!" in items


def test_extract_checkbox_and_numbered_items():
    text = """
    - [ ] Add pagination tests
    - [x] Already done item
    1. Ship the release
    2. Already done item
    """.strip()
    items = extract_action_items(text)
    assert "Add pagination tests" in items
    assert "Already done item" in items
    assert "Ship the release" in items
    assert len(items) == 3


def test_extract_action_verbs_and_deduplication():
    text = """
    We need to update docs
    We need to update docs
    Team should review the API shape
    """.strip()
    items = extract_action_items(text)
    assert items == ["We need to update docs", "Team should review the API shape"]
