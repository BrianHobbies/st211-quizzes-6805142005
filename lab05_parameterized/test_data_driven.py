"""Data-driven tests from JSON and CSV files."""
import csv
import json
from pathlib import Path

import pytest

from validate import is_valid_login

HERE = Path(__file__).parent


def load_json_cases():
    data = json.loads((HERE / "test_cases.json").read_text())
    return [(c["input"], c["expected"]) for c in data]


def load_login_cases():
    with open(HERE / "logins.csv", newline="") as f:
        return [(r["username"], r["password"], r["valid"] == "True")
                for r in csv.DictReader(f)]


@pytest.mark.parametrize("text,expected", load_json_cases())
def test_uppercase(text, expected):
    assert text.upper() == expected


@pytest.mark.parametrize("username,password,expected", load_login_cases())
def test_login_validation(username, password, expected):
    assert is_valid_login(username, password) == expected


def test_login_data_has_valid_and_invalid_cases():
    assert {case[2] for case in load_login_cases()} == {True, False}
