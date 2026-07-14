from config import (
    CUSTOMERS_FILE,
    ORDERS_FILE,
    PRODUCTS_FILE,
)
from logger import logger


def extract(spark):
    logger.info("Reading CSV files...")

    customers = spark.read.csv(
        CUSTOMERS_FILE,
        header=True,
        inferSchema=True,
    )

    orders = spark.read.csv(
        ORDERS_FILE,
        header=True,
        inferSchema=True,
    )

    products = spark.read.csv(
        PRODUCTS_FILE,
        header=True,
        inferSchema=True,
    )

    logger.info("CSV files loaded.")

    return customers, orders, products