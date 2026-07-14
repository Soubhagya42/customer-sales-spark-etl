from pyspark.sql.functions import (
    col,
    initcap,
    sum,
    count,
    avg,
    desc
)

from logger import logger


def transform(customers, orders, products):

    logger.info("Starting transformation...")

    # ------------------------------------
    # Customers Cleaning
    # ------------------------------------

    customers = (
        customers
        .dropDuplicates(["customer_id"])
        .dropna()
        .withColumn(
            "city",
            initcap(col("city"))
        )
    )

    # ------------------------------------
    # Join Orders + Customers
    # ------------------------------------

    sales = (
        orders
        .join(
            customers,
            on="customer_id",
            how="inner"
        )
    )

    # ------------------------------------
    # Join Products
    # ------------------------------------

    sales = (
        sales
        .join(
            products,
            on="product_id",
            how="inner"
        )
    )

    # ------------------------------------
    # Derived Column
    # ------------------------------------

    sales = sales.withColumn(
        "total_amount",
        col("quantity") * col("price")
    )

    # ------------------------------------
    # Select Required Columns
    # ------------------------------------

    sales = sales.select(
        "order_id",
        "customer_name",
        "city",
        "product_name",
        "category",
        "quantity",
        "price",
        "total_amount"
    )

   

    # ------------------------------------
    # Aggregation Example
    # ------------------------------------

    city_summary = (
        sales
        .groupBy("city")
        .agg(
            count("*").alias("total_orders"),
            sum("total_amount").alias("total_revenue"),
            avg("total_amount").alias("avg_order_value")
        )
        .orderBy(desc("total_revenue"))
        .limit(5)
    )

    return sales