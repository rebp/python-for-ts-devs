"""Reference solution for exercise 6.6-2."""

import json
import logging

logger = logging.getLogger(__name__)


def load_settings(text: str) -> dict[str, object]:
    """Parse JSON settings, logging any failure and returning {}."""
    try:
        data = json.loads(text)
        if not isinstance(data, dict):
            raise TypeError(f"expected an object, got {type(data).__name__}")
        return data
    except Exception:
        logger.exception("could not load settings")
        return {}
