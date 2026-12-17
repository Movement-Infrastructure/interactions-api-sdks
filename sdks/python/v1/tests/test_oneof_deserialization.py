import pytest
from pydantic import ValidationError

from ddx_interactions_api.models.interaction_dto_channel import InteractionDtoChannel
from ddx_interactions_api.models.interaction_dto_outcomes_detailed_inner import (
    InteractionDtoOutcomesDetailedInner,
)


@pytest.mark.parametrize(
    ("model", "payload", "expected_class"),
    [
        (
            InteractionDtoChannel,
            {
                "type": "address",
                "value": {
                    "addressLine1": "1 Main St",
                    "city": "Springfield",
                    "state": "IL",
                    "postalCode": "62701",
                },
            },
            "AddressChannelDetails",
        ),
        (
            InteractionDtoChannel,
            {"type": "carrier_pigeon", "value": "coop 7"},
            "DynamicChannelDetails",
        ),
        (
            InteractionDtoOutcomesDetailedInner,
            {"type": "survey_response", "value": {"questionText": "Q", "responseText": "A"}},
            "SurveyResponseOutcomeDetails",
        ),
        (
            InteractionDtoOutcomesDetailedInner,
            {"type": "custom_outcome", "value": {"anything": 1}},
            "DynamicOutcomeDetails",
        ),
    ],
    ids=["channel-typed", "channel-untyped", "outcome-typed", "outcome-untyped"],
)
def test_from_dict_picks_the_class_for_the_type(model, payload, expected_class):
    # test instances of classes that have a type discriminator, to confirm that they resolve to the expected concrete (or fallback) type
    # - Channel with recognized type (address) -> AddressChannelDetails;
    # - Channel with unrecognized type -> DynamicChannelDetails;
    # - Outcome Details with recognized type (survey_response) -> SurveyResponseOutcomeDetails;
    # - Outcome Details with unrecognized type -> DynamicOutcomeDetails.
    result = model.from_dict(payload)

    actual_class = type(result.actual_instance).__name__
    assert actual_class == expected_class, (
        f"{model.__name__} with type {payload['type']!r} should deserialize to "
        f"{expected_class}, got {actual_class}"
    )


@pytest.mark.parametrize(
    ("model", "payload"),
    [
        (InteractionDtoChannel, {"type": "address", "value": {}}),
        (InteractionDtoOutcomesDetailedInner, {"type": "survey_response", "value": {}}),
    ],
    ids=["channel-typed", "outcome-typed"],
)
def test_from_dict_rejects_an_invalid_typed_payload(model, payload):
    # test that a known type with missing fields throws a validation error
    with pytest.raises(ValidationError):
        model.from_dict(payload)
