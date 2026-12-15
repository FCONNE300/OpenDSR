import pytest
from dsr_manager import validate_request, update_status


# Test 1: Check that a valid data access request is accepted
def test_valid_access_request():

    request = {
        "regulation": "gdpr",
        "subject_request_id": "a7551968-d5d6-44b2-9831-815ac9017798",
        "subject_request_type": "access",
        "submitted_time": "2026-12-15T10:00:00Z",
        "subject_identities": [
            {
                "identity_type": "email",
                "identity_value": "test@example.com",
                "identity_format": "raw"
            }
        ]
    }

    assert validate_request(request) is True


# Test 2: Check that a request missing mandatory information is rejected
def test_missing_mandatory_information():

    request = {
        "regulation": "gdpr",
        "subject_request_id": "a7551968-d5d6-44b2-9831-815ac9017798",
        "subject_request_type": "access",
        "subject_identities": [
            {
                "identity_type": "email",
                "identity_value": "test@example.com",
                "identity_format": "raw"
            }
        ]
    }

    with pytest.raises(
        ValueError,
        match="Missing required field: submitted_time"
    ):
        validate_request(request)


# Test 3: Check that a valid data erasure request is accepted
def test_valid_erasure_request():

    request = {
        "regulation": "gdpr",
        "subject_request_id": "a7551968-d5d6-44b2-9831-815ac9017798",
        "subject_request_type": "erasure",
        "submitted_time": "2026-12-15T10:00:00Z",
        "subject_identities": [
            {
                "identity_type": "email",
                "identity_value": "test@example.com",
                "identity_format": "raw"
            }
        ]
    }

    assert validate_request(request) is True


# Test 4: Check that an invalid request type is rejected
def test_invalid_request_type():

    request = {
        "regulation": "gdpr",
        "subject_request_id": "a7551968-d5d6-44b2-9831-815ac9017798",
        "subject_request_type": "invalid_type",
        "submitted_time": "2026-12-15T10:00:00Z",
        "subject_identities": [
            {
                "identity_type": "email",
                "identity_value": "test@example.com",
                "identity_format": "raw"
            }
        ]
    }

    with pytest.raises(ValueError, match="Invalid request type"):
        validate_request(request)


# Test 6: Check that a valid request status change is accepted
def test_valid_status_update():

    current_status = "pending"
    new_status = "in_progress"

    result = update_status(current_status, new_status)

    assert result == "in_progress"
