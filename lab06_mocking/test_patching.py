"""patch as context manager, decorator and patch.object."""
from unittest.mock import patch

import pytest

from notifications import notify_user
from payment import OrderProcessor, PaymentGateway
from weather import describe_weather


@pytest.mark.parametrize("temp,expected", [
    (-1, "Freezing"), (0, "Cold"), (14, "Cold"),
    (15, "Pleasant"), (24, "Pleasant"), (25, "Hot"),
])
def test_weather_boundaries(temp, expected):
    with patch("weather.get_temperature", return_value=temp):
        assert describe_weather() == expected


@patch("notifications.send_email", return_value=True)
def test_notify_user_sends_no_real_email(mock_send):
    assert notify_user("student@siam.ac.th") == "Notified student@siam.ac.th"
    mock_send.assert_called_once_with("student@siam.ac.th", "Welcome!")


def test_patch_gateway_method():
    with patch.object(PaymentGateway, "charge", return_value="MOCKED"):
        result = OrderProcessor(PaymentGateway()).process(50)
    assert result == "Order processed: MOCKED"
