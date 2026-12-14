
"""JSON structure and content validation for assistant outputs."""
import json
from jsonschema import validate, ValidationError

ALLOWED_CATEGORIES = ["Academic", "Fees", "Technical", "Laboratory"]

SCHEMA = {
    "type": "object",
    "properties": {
        "category": {"type": "string", "enum": ALLOWED_CATEGORIES},
        "response": {"type": "string", "minLength": 1},
        "valid": {"type": "boolean"}
    },
    "required": ["category", "response", "valid"],
    "additionalProperties": False
}

def validate_output(data):
    validate(instance=data, schema=SCHEMA)
    if not data["response"].strip():
        raise ValidationError("Response cannot contain only whitespace.")
    if data["valid"] is not True:
        raise ValidationError("'valid' must be true for a successful routed response.")
    return True

def validate_json_text(raw_text):
    try:
        data = json.loads(raw_text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError(f"Malformed JSON: {exc}") from exc
    validate_output(data)
    return data
