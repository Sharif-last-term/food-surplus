"""Input checks that need no database: ordered times, and Persian or Latin digits."""

import pytest
from pydantic import ValidationError

from app.features.offers.models import OfferInput
from app.features.requests.models import FoodRequestInput

EARLY, LATE = "2027-01-01T08:00:00Z", "2027-01-01T12:00:00Z"


def offer(prepared_at=EARLY, pickup_deadline=LATE):
    return OfferInput(
        food_type="rice",
        portions=30,
        prepared_at=prepared_at,
        pickup_deadline=pickup_deadline,
        storage="Sealed containers",
        location="Demo kitchen",
    )


def food_request(portions=20, receive_from=EARLY, receive_until=LATE):
    return FoodRequestInput(
        food_type="rice", portions=portions, receive_from=receive_from, receive_until=receive_until
    )


@pytest.mark.parametrize("build", [offer, food_request])
def test_ordered_times_are_accepted(build):
    assert build()


@pytest.mark.parametrize("end", [EARLY, "2027-01-01T07:00:00Z"])
def test_offer_deadline_must_follow_preparation(end):
    with pytest.raises(ValidationError, match="pickup deadline"):
        offer(pickup_deadline=end)


@pytest.mark.parametrize("end", [EARLY, "2027-01-01T07:00:00Z"])
def test_receiving_window_must_be_ordered(end):
    with pytest.raises(ValidationError, match="receiving window"):
        food_request(receive_until=end)


@pytest.mark.parametrize("portions", [20, "20", "۲۰", "٢٠"])
def test_portions_accept_persian_and_latin_digits(portions):
    assert food_request(portions).portions == 20


@pytest.mark.parametrize("portions", ["۰", "-۱", "۲٫۵", "بیست", ""])
def test_invalid_portions_are_rejected(portions):
    with pytest.raises(ValidationError):
        food_request(portions)
