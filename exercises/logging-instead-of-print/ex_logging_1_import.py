"""Lesson 6.6 · Logging instead of print · exercise 1.

Check your work with: uv run course.py 6.6-1
"""

import logging

logger = logging.getLogger(__name__)


def import_rows(rows: list[str]) -> int:
    """Count the non-empty rows, logging instead of printing.

    The old version used print for everything. Replace it with the module
    logger, using lazy %-style arguments (no f-strings):

    - DEBUG "skipping empty row %d" for each blank row (index from 0).
    - WARNING "no rows to import" when the list is empty, then return 0.
    - INFO "imported %d of %d rows" at the end.
    """
    raise NotImplementedError("Your code here")
