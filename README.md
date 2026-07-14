# Customer Sales ETL Pipeline using PySpark

## Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using **PySpark**.

The pipeline extracts customer sales data from CSV files, performs data cleaning and transformations using Spark DataFrames, and loads the processed data into a PostgreSQL database running inside Docker using JDBC.

This project follows a modular ETL architecture similar to production data engineering pipelines.

---

## Tech Stack

* Python 3
* PySpark
* PostgreSQL
* Docker
* JDBC
* WSL (Ubuntu)
* VS Code

---

## Project Architecture

```text
                CSV Files
                    │
                    ▼
             Extract (Spark)
                    │
                    ▼
          Transform (Spark SQL)
                    │
                    ▼
        Cleaned Sales DataFrame
                    │
              JDBC Connection
                    │
                    ▼
     PostgreSQL (Docker Container)
```

---

## Project Structure

```text
customer-sales-spark-etl/

│
├── data/
│   ├── customers.csv
│   ├── orders.csv
│   └── products.csv
│
├── jars/
│   └── postgresql-42.7.12.jar
│
├── src/
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── config.py
│   └── logger.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ETL Workflow

### Extract

Reads multiple CSV datasets into Spark DataFrames.

Datasets:

* Customers
* Orders
* Products

---

### Transform

The transformation layer performs:

* Data cleaning
* Remove duplicate customers
* Handle missing values
* Standardize city names
* Join Customers + Orders
* Join Products
* Create Total Amount column
* Aggregate sales by city

Example calculated column:

```python
total_amount = quantity * price
```

---

### Load

The final transformed dataset is written into PostgreSQL using Spark JDBC.

Target table:

```
sales_summary
```

Write Mode:

```
overwrite
```

---

## Features

* Modular ETL architecture
* Spark DataFrame transformations
* Multi-table joins
* Aggregations
* JDBC integration
* Dockerized PostgreSQL
* Logging
* Configuration-driven design

---

## Skills Demonstrated

This project demonstrates practical knowledge of:

* PySpark DataFrames
* Data Cleaning
* Data Transformation
* Data Aggregation
* Joins
* JDBC
* PostgreSQL
* Docker
* Linux (WSL)
* Python Project Structure
* ETL Pipeline Design

---

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate

Windows

```powershell
.venv\Scripts\activate
```

Linux (WSL)

```bash
source .venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Start PostgreSQL Docker Container

```bash
docker start postgres-db
```

---

### 5. Run the ETL Pipeline

```bash
python src/main.py
```

---

## Sample Output

The ETL pipeline loads processed customer sales data into PostgreSQL.

Example columns:

* order_id
* customer_name
* city
* product_name
* category
* quantity
* price
* total_amount

---

## Key Learnings

While building this project, I learned:

* Building modular ETL pipelines
* Spark DataFrame operations
* DataFrame immutability
* Spark joins and aggregations
* JDBC connectivity
* Docker networking
* PostgreSQL integration
* Running Spark in Linux using WSL
* Production-style project organization

---

## Future Improvements

* Read data directly from PostgreSQL instead of CSV
* Add Airflow orchestration
* Add unit tests
* Containerize the Spark application
* Deploy using Docker Compose
* Store data in Parquet before loading
* Add CI/CD pipeline using GitHub Actions

---

## Author

**Soubhagya**

Aspiring Data Engineer
