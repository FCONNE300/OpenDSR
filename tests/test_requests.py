
from dsr_manager import validate_request

# Test1 - checking a valid data access request is accepted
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
