"""Positive and negative testing."""
import pytest

from validators import validate_age, validate_email


def test_valid_email_is_accepted():
    assert validate_email("student@siam.ac.th") is True


def test_email_without_at_is_rejected():
    with pytest.raises(ValueError):
        validate_email("notanemail.com")


def test_boundary_ages_are_accepted():
    assert validate_age(0) is True
    assert validate_age(150) is True


def test_age_out_of_range_is_rejected():
    with pytest.raises(ValueError):
        validate_age(151)


def test_age_as_string_is_rejected():
    with pytest.raises(TypeError):
        validate_age("twenty")
