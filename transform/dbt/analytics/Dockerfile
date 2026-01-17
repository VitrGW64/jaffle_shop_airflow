FROM ghcr.io/dbt-labs/dbt-postgres:latest

WORKDIR /app
COPY . .

ENV DBT_PROFILES_DIR=/app

ENTRYPOINT ["dbt"]
