import ast
import json
import re
from typing import Any


def parse_request_body(raw_body: str) -> dict[str, Any]:
    """
    Parse a request body that may be valid JSON or a JavaScript-like object.
    """
    if not raw_body or not raw_body.strip():
        return {}

    body = raw_body.strip()

    for candidate in (body, _quote_unquoted_keys(body)):
        try:
            parsed = json.loads(candidate)
            return parsed if isinstance(parsed, dict) else {"value": parsed}
        except json.JSONDecodeError:
            continue

    try:
        parsed = ast.literal_eval(_quote_unquoted_keys(body))
        return parsed if isinstance(parsed, dict) else {"value": parsed}
    except (SyntaxError, ValueError):
        return {"raw": raw_body}


def describe_request_body(raw_body: str) -> dict[str, Any]:
    """
    Return a compact description of the request body for the model.
    """
    body = parse_request_body(raw_body)
    return {
        "body": body,
        "fields": [
            {
                "name": key,
                "type": type(value).__name__,
                "empty": value in ("", None, [], {}),
            }
            for key, value in body.items()
        ],
    }


def _quote_unquoted_keys(value: str) -> str:
    return re.sub(r"([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)(\s*:)", r'\1"\2"\3', value)
