"""Boolean, comparison, membership and None assertions."""


def test_boolean():
    assert True
    assert not False


def test_comparison():
    assert 10 > 5
    assert 3 <= 3


def test_membership():
    assert "a" in "apple"
    assert 2 in [1, 2, 3]
    assert "key" in {"key": "value"}


def test_none():
    assert {}.get("missing") is None
