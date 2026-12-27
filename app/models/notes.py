import logging
import os
import time

import psycopg

logger = logging.getLogger(__name__)


def get_connection():
    """Open a new database connection using DATABASE_URL."""

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "DATABASE_URL environment variable is not configured."
        )

    return psycopg.connect(database_url)


def init_db(retries=10, delay=2):
    """Create the notes table with database connection retries."""

    for attempt in range(1, retries + 1):
        try:
            with get_connection() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        content TEXT NOT NULL
                    )
                    """
                )

            logger.info("Database initialized successfully.")
            return

        except psycopg.OperationalError:
            if attempt == retries:
                logger.exception(
                    "Database connection failed after %s attempts.",
                    retries
                )
                raise

            logger.warning(
                "Database not ready. Retrying (%s/%s)...",
                attempt,
                retries
            )

            time.sleep(delay)