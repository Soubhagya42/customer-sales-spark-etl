from pyspark.sql import SparkSession

from config import JDBC_JAR
from extract import extract
from transform import transform
from load import load
from logger import logger

logger.info("Starting Spark ETL...")

spark = (
    SparkSession.builder
    .appName("Customer Sales Spark ETL")
    .config("spark.jars", JDBC_JAR)
    .getOrCreate()
)

# Extract
customers, orders, products = extract(spark)

# Transform
sales = transform(
    customers,
    orders,
    products
)

# Load
load(sales)

spark.stop()

logger.info("Spark ETL Completed Successfully.")