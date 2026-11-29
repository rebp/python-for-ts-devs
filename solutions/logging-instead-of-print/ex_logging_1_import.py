"""Reference solution for exercise 6.6-1."""

import logging

logger = logging.getLogger(__name__)


def import_rows(rows: list[str]) -> int:
    """Count the non-empty rows and log what happened."""
    if not rows:
        logger.warning("no rows to import")
        return 0
    imported = 0
    for index, row in enumerate(rows):
        if not row.strip():
            logger.debug("skipping empty row %d", index)
            continue
        imported += 1
    logger.info("imported %d of %d rows", imported, len(rows))
    return imported
