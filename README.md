## Tech Stack Used

- Apache Airflow
- dlt (Data Load Tool)
- dbt (Data Build Tool)
- PostgreSQL
- Docker & Docker Compose

## Prerequisites

- Docker Desktop (or Docker Engine + Docker Compose)

## Pipeline Flow
1. **Extract & Load (dlt):** Runs a Python script to extract raw data from the Jaffle Shop source and loads it into Postgres (`raw` schema).
2. **Staging (dbt):** Cleans and standardizes the raw data (`staging` schema).
3. **Marts (dbt):** Applies business logic to create dimensional models `dim_customers` (`analytics` schema).
4. **Tests (dbt):** Validates data quality and referential integrity.

## Setup & Installation

1. **Clone the repository**
```bash
git clone https://github.com/VitrGW64/jaffle_shop_airflow.git
cd jaffle_shop_airflow
```


2. **Configure Secrets & Environment**
- Configure environment file
```bash
cp .env.example .env
```

- Configure secret.toml for dlt
```bash
cd ingest/dlt/.dlt/
cp secret.toml.example secret.toml
```

3. **Start the Services**
```bash
docker compose up -d --build
```



## Running the Pipeline

1. Access the Airflow UI at `http://localhost:8080`.
- **Username:** `airflow`
- **Password:** `airflow`


2. Locate the DAG named **`elt_jaffle_shop`**.
3. Click the **Trigger DAG** (Play button) to start a manual run.

## Verifying Output

Query the Data Mart directly in the Postgres container to verify the results.

**Command:**

```bash
docker exec -it jaffle_shop_airflow-warehouse-postgres-1 psql -U warehouse -d warehouse -c "SELECT * FROM analytics_dev.dim_customers LIMIT 5;"
```

**Example Output:**

| customer_id | first_name | last_name | first_order_date | most_recent_order_date | number_of_orders | lifetime_value |
| ----------- | ---------- | --------- | ---------------- | ---------------------- | ---------------- | -------------- |
| 1           | Michael    | P.        | 2018-01-01       | 2018-02-10             | 2                | 33             |
| 2           | Shawn      | M.        | 2018-01-11       | 2018-01-11             | 1                | 23             |
| 3           | Kathleen   | P.        | 2018-01-02       | 2018-03-11             | 3                | 65             |
| 4           | Jimmy      | C.        |                  |                        | 0                | 0              |
| 5           | Katherine  | R.        |                  |                        | 0                | 0              |
