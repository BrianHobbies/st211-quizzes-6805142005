"""side_effect: exceptions, sequences, functions, and freezing time."""
import time
from unittest.mock import Mock, patch

import pytest

from retry import charge_with_retry


def test_succeeds_on_third_attempt():
    gateway = Mock()
    gateway.charge.side_effect = [ConnectionError(), ConnectionError(), "SUCCESS"]
    assert charge_with_retry(gateway, 100) == "SUCCESS"
    assert gateway.charge.call_count == 3


def test_gives_up_after_max_attempts():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("Network down")
    with pytest.raises(ConnectionError):
        charge_with_retry(gateway, 100)
    assert gateway.charge.call_count == 3


def test_side_effect_function():
    mock = Mock()
    mock.double.side_effect = lambda x: x * 2
    assert mock.double(21) == 42


def test_frozen_clock():
    with patch("time.time", return_value=1_000_000):
        assert int(time.time()) == 1_000_000
