"""Injected mocks and verifying interactions."""
from unittest.mock import Mock, create_autospec

import pytest

from payment import OrderProcessor, PaymentGateway


def test_processor_charges_correct_amount():
    gateway = create_autospec(PaymentGateway, instance=True)
    gateway.charge.return_value = "OK"
    assert OrderProcessor(gateway).process(250) == "Order processed: OK"
    gateway.charge.assert_called_once_with(250)


def test_no_charge_for_invalid_amount():
    gateway = Mock(spec=PaymentGateway)
    with pytest.raises(ValueError):
        OrderProcessor(gateway).process(-10)
    gateway.charge.assert_not_called()


def test_spec_rejects_misspelled_method():
    gateway = Mock(spec=PaymentGateway)
    with pytest.raises(AttributeError):
        gateway.chrage(100)


def test_misspelled_assertion_raises():
    # Python rejects unknown attributes that start with "assert"
    mock = Mock()
    with pytest.raises(AttributeError):
        mock.save.assert_called_onse()
