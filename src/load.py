from logger import logger
from config import (
    DB_URL,
    DB_PROPERTIES
)


def load(df):

    logger.info("Loading data into PostgreSQL...")

    (
        df.write
        .jdbc(
            url=DB_URL,
            table="sales_summary",
            mode="overwrite",
            properties=DB_PROPERTIES
        )
    )

    logger.info("Load completed successfully.")