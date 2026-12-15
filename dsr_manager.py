from datetime import datetime
from uuid import UUID

# Define the request types and statuses supported by OpenDSR
VALID_REQUEST_TYPES = ["access", "portability", "erasure"]
VALID_STATUSES = ["pending", "in_progress", "completed", "cancelled"]


# Validate a Data Subject Rights request against selected OpenDSR requirements
def validate_request(request):

    # Define the mandatory fields required for this prototype
    required_fields = [
        "regulation",
        "subject_request_id",
        "subject_request_type",
        "submitted_time",
        "subject_identities"
    ]

    # Check that all mandatory fields are included in the request
    for field in required_fields:
        if field not in request:
            raise ValueError(f"Missing required field: {field}")

    # Check that the request relates to a supported regulation
    if request["regulation"] not in ["gdpr", "ccpa"]:
        raise ValueError("Invalid regulation")

    # Check that the request type is supported by OpenDSR
    if request["subject_request_type"] not in VALID_REQUEST_TYPES:
        raise ValueError("Invalid request type")

    # Check that the request has a valid UUID version 4 identifier
    try:
        request_id = UUID(request["subject_request_id"])

        if request_id.version != 4:
            raise ValueError("Request ID must be UUID version 4")

    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid request ID")

    # Check that the submission timestamp is a valid date and time
    try:
        datetime.fromisoformat(
            request["submitted_time"].replace("Z", "+00:00")
        )

    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid submission timestamp")

    # Check that identity information has been provided
    identities = request["subject_identities"]

    if not isinstance(identities, list) or not identities:
        raise ValueError("At least one identity is required")

    # Check that each identity contains the required information
    for identity in identities:

        if not all(
            field in identity
            for field in [
                "identity_type",
                "identity_value",
                "identity_format"
            ]
        ):
            raise ValueError("Invalid identity information")

    # Return True when all validation checks have passed
    return True


# Validate a request status change
def update_status(current_status, new_status):

    # Check that the current status is recognised
    if current_status not in VALID_STATUSES:
        raise ValueError("Invalid current status")

    # Check that the new status is recognised
    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid new status")

    # Return the new status if both values are valid
    return new_status
