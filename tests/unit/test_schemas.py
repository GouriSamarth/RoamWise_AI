
import pytest

from pydantic import ValidationError

from app.models.schemas import TravelPlanRequest


def test_valid_travel_request():

    request = TravelPlanRequest(
        destination="Himachal Pradesh",
        duration_days=5,
        budget=20000,
        interests=["mountains", "adventure"],
        travelers=2
    )

    assert request.destination == "Himachal Pradesh"
    assert request.duration_days == 5
    assert request.travelers == 2


def test_invalid_duration():

    with pytest.raises(ValidationError):

        TravelPlanRequest(
            destination="Himachal Pradesh",
            duration_days=50,
            budget=20000
        )


def test_invalid_budget():

    with pytest.raises(ValidationError):

        TravelPlanRequest(
            destination="Himachal Pradesh",
            duration_days=5,
            budget=0
        )
