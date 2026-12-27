"""Fixture scope: count how often each fixture runs. Tests run in file order."""
import pytest

calls = {"function": 0, "module": 0}


@pytest.fixture
def function_resource():
    calls["function"] += 1
    return calls["function"]


@pytest.fixture(scope="module")
def module_resource():
    calls["module"] += 1
    return calls["module"]


def test_first_use(function_resource, module_resource):
    assert (function_resource, module_resource) == (1, 1)


def test_second_use(function_resource, module_resource):
    assert (function_resource, module_resource) == (2, 1)


def test_third_use(function_resource, module_resource):
    assert (function_resource, module_resource) == (3, 1)
