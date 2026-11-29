"""Reference solution for exercise 4.6-2."""

import re


def expand(text: str, shortcuts: dict[str, str]) -> str:
    """Replace each shortcut in text with its expansion."""
    if not shortcuts:
        return text
    lookup = {key.casefold(): value for key, value in shortcuts.items()}
    keys = sorted(shortcuts, key=len, reverse=True)
    alternatives = "|".join(re.escape(key) for key in keys)
    pattern = re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.IGNORECASE)
    return pattern.sub(lambda m: lookup[m.group().casefold()], text)
