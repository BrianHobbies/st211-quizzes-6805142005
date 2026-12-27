"""Parametrized fixtures: every test runs once per value."""
import pytest

BROWSERS = ["chrome", "firefox", "safari"]


@pytest.fixture(params=BROWSERS)
def browser(request):
    yield request.param


def test_browser_is_supported(browser):
    assert browser in BROWSERS


def test_browser_name_is_lowercase(browser):
    assert browser.islower()


def test_browser_name_is_not_empty(browser):
    assert browser
