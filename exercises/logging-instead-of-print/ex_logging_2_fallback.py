"""Lesson 7.5 · Logging instead of print · exercise 2.

Check your work with: uv run course.py 7.5-2
"""

import logging

logger = logging.getLogger(__name__)


def load_settings(text: str) -> dict[str, object]:
    """Parse JSON settings, falling back to {} when anything goes wrong.

    The old version hid failures with `except Exception: pass`. Instead,
    catch the error, log it with logger.exception("could not load settings")
    so the traceback is kept, and return an empty dict. Valid JSON that is
    not an object also counts as a failure (raise TypeError for it).
    """
    raise NotImplementedError("Your code here")
