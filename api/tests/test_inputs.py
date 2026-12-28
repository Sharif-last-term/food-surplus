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


def test_ordered_times_are_accepted():
    assert offer()


@pytest.mark.parametrize("end", [EARLY, "2027-01-01T07:00:00Z"])
def test_offer_deadline_must_follow_preparation(end):
    with pytest.raises(ValidationError, match="pickup deadline"):
        offer(pickup_deadline=end)


@pytest.mark.parametrize("portions", [20, "20", "۲۰", "٢٠"])
def test_portions_accept_persian_and_latin_digits(portions):
    assert food_request(portions).portions == 20


@pytest.mark.parametrize("portions", ["۰", "-۱", "۲٫۵", "بیست", "", True, False])
def test_invalid_portions_are_rejected(portions):
    with pytest.raises(ValidationError):
        food_request(portions)


def test_database_text_rejects_null_characters():
    with pytest.raises(ValidationError, match="food_type"):
        FoodRequestInput(food_type="ri\x00ce", portions=20, receive_from=EARLY, receive_until=LATE)
