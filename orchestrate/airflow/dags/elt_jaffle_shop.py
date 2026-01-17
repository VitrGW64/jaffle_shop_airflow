import os
from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator
from datetime import datetime

DB_HOST = "warehouse-postgres"
DB_USER = os.getenv("POSTGRES_USER", "warehouse")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "warehouse")
DB_NAME = os.getenv("POSTGRES_DB", "warehouse")

dbt_env = {
    "DBT_HOST": DB_HOST,
    "DBT_USER": DB_USER,
    "DBT_PASSWORD": DB_PASS,
    "DBT_PORT": "5432",
    "DBT_DBNAME": DB_NAME,
    "PGHOST": DB_HOST,
    "PGUSER": DB_USER,
    "PGPASSWORD": DB_PASS,
    "PGDATABASE": DB_NAME
}

default_args = {
    "owner": "airflow",
    "retries": 1,
    "auto_remove": "success",
    "docker_url": "unix://var/run/docker.sock",
    "network_mode": "airflow_network_shared",
    "environment": dbt_env,  
}

with DAG(
    dag_id="elt_jaffle_shop",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    default_args=default_args, 
) as dag:
    dlt_load = DockerOperator(
        task_id="dlt_load",
        image="local/dlt:dev",
        command="python jaffle_shop_pipeline.py",
        environment={
            "DESTINATION__POSTGRES__CREDENTIALS__HOST": DB_HOST,
            "DESTINATION__POSTGRES__CREDENTIALS__PORT": "5432",
            "DESTINATION__POSTGRES__CREDENTIALS__DATABASE": DB_NAME,
            "DESTINATION__POSTGRES__CREDENTIALS__USERNAME": DB_USER,
            "DESTINATION__POSTGRES__CREDENTIALS__PASSWORD": DB_PASS,
        },
    )

    dbt_staging = DockerOperator(
        task_id="dbt_run_staging",
        image="local/dbt:dev",
        command="run --select staging",
    )

    dbt_marts = DockerOperator(
        task_id="dbt_run_marts",
        image="local/dbt:dev",
        command="run --select marts",
    )

    dbt_test = DockerOperator(
        task_id="dbt_test",
        image="local/dbt:dev",
        command="test",
    )

    dlt_load >> dbt_staging >> dbt_marts >> dbt_test