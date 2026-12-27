"""All four role/active combinations."""
from access import check_access


def test_admin_active_is_granted():
    assert check_access("admin", True) == "granted"


def test_admin_inactive_is_denied():
    assert check_access("admin", False) == "denied"


def test_user_active_is_denied():
    assert check_access("user", True) == "denied"


def test_user_inactive_is_denied():
    assert check_access("user", False) == "denied"
