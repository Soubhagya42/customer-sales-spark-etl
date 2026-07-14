from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

DATA_PATH = "data"

CUSTOMERS_FILE = f"{DATA_PATH}/customers.csv"
ORDERS_FILE = f"{DATA_PATH}/orders.csv"
PRODUCTS_FILE = f"{DATA_PATH}/products.csv"

# PostgreSQL Configuration
DB_URL = (
    f"jdbc:postgresql://"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

DB_PROPERTIES = {
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "driver": "org.postgresql.Driver"
}

JDBC_JAR = "jars/postgresql-42.7.12.jar"