"""Receiving window rules for P07, independent of sessions and PostgreSQL."""

import pytest
from pydantic import ValidationError

from app.features.requests.models import FoodRequestInput

START = "2027-01-01T08:00:00Z"


def food_request(end):
    return FoodRequestInput(food_type="rice", portions=20, receive_from=START, receive_until=end)


def test_ordered_times_are_accepted():
    assert food_request("2027-01-01T12:00:00Z")


@pytest.mark.parametrize("end", [START, "2027-01-01T07:00:00Z"])
def test_receiving_window_must_be_ordered(end):
    with pytest.raises(ValidationError, match="receiving window"):
        food_request(end)
