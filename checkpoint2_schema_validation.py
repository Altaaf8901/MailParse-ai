import json

ALLOWED_EMAIL_TYPES = {
    "order_confirmation",
    "inquiry",
    "notification",
}

REQUIRED_FIELDS = {
    "email_type",
    "from_name",
    "from_email",
    "subject",
    "summary",
    "action_requested",
    "key_entities",
}


def validate_mailparse_phase1_extraction_v1(raw_json: str) -> dict:
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as e:
        return {
            "valid": False,
            "error": f"invalid JSON: {e.msg}"
        }

    if not isinstance(data, dict):
        return {
            "valid": False,
            "error": "root must be a JSON object"
        }

    actual_fields = set(data.keys())

    missing_fields = REQUIRED_FIELDS - actual_fields
    if missing_fields:
        return {
            "valid": False,
            "error": f"missing required field(s): {sorted(missing_fields)}"
        }

    extra_fields = actual_fields - REQUIRED_FIELDS
    if extra_fields:
        return {
            "valid": False,
            "error": f"extra top-level field(s) not allowed: {sorted(extra_fields)}"
        }

    for field in [
        "email_type",
        "from_name",
        "from_email",
        "subject",
        "summary",
        "action_requested",
    ]:
        value = data[field]

        if value is None:
            return {
                "valid": False,
                "error": f"{field} must not be null"
            }

        if not isinstance(value, str):
            return {
                "valid": False,
                "error": f"{field} must be a string"
            }

    email_type = data["email_type"]
    if email_type not in ALLOWED_EMAIL_TYPES:
        return {
            "valid": False,
            "error": (
                "email_type must be one of: "
                f"{sorted(ALLOWED_EMAIL_TYPES)}"
            )
        }

    if data["summary"].strip() == "":
        return {
            "valid": False,
            "error": "summary must not be empty after trimming"
        }

    if data["action_requested"] is None:
        return {
            "valid": False,
            "error": "action_requested must not be null"
        }

    if data["action_requested"].strip() == "":
        return {
            "valid": False,
            "error": 'action_requested must not be empty after trimming; use "none" if no action exists'
        }

    key_entities = data["key_entities"]

    if key_entities is None:
        return {
            "valid": False,
            "error": "key_entities must not be null"
        }

    if not isinstance(key_entities, list):
        return {
            "valid": False,
            "error": "key_entities must be an array"
        }

    for i, item in enumerate(key_entities):
        if item is None:
            return {
                "valid": False,
                "error": f"key_entities[{i}] must be a string, not null"
            }

        if not isinstance(item, str):
            return {
                "valid": False,
                "error": f"key_entities[{i}] must be a string"
            }

    return {
        "valid": True,
        "error": None
    }


TEST_CASES = [
    (
        "valid_case",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175", "March 22, 2026", "student portal"]
        }"""
    ),
    (
        "invalid_json",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"]
        """
    ),
    (
        "missing_field",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "key_entities": ["Billing Office", "$175", "March 22, 2026"]
        }"""
    ),
    (
        "extra_field",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"],
          "priority": "high"
        }"""
    ),
    (
        "wrong_type",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": 123,
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"]
        }"""
    ),
    (
        "invalid_email_type",
        """{
          "email_type": "payment_reminder",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"]
        }"""
    ),
    (
        "empty_summary",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "   ",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"]
        }"""
    ),
    (
        "empty_action_requested",
        """{
          "email_type": "notification",
          "from_name": "Billing Office",
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "   ",
          "key_entities": ["Billing Office", "$175"]
        }"""
    ),
    (
        "invalid_key_entities_item_type",
        """{
          "email_type": "order_confirmation",
          "from_name": "Shop Team",
          "from_email": "",
          "subject": "Order Confirmation #48291",
          "summary": "This email confirms an order and gives delivery details.",
          "action_requested": "none",
          "key_entities": ["Shop Team", 48291, "$43.27", "March 20, 2026"]
        }"""
    ),
    (
        "null_field_value",
        """{
          "email_type": "notification",
          "from_name": null,
          "from_email": "",
          "subject": "Payment Reminder",
          "summary": "This email reminds the recipient about a payment due date.",
          "action_requested": "Submit payment through the student portal.",
          "key_entities": ["Billing Office", "$175"]
        }"""
    ),
]


def main():
    for name, raw_json in TEST_CASES:
        result = validate_mailparse_phase1_extraction_v1(raw_json)
        status = "VALID" if result["valid"] else "INVALID"
        print(f"{name}: {status}")
        if result["error"]:
            print(f"  rule_failed: {result['error']}")


if __name__ == "__main__":
    main()
