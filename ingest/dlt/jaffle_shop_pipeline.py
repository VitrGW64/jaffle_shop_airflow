import dlt
import pandas as pd

@dlt.source
def jaffle_shop():
    
    BASE_URL = "https://raw.githubusercontent.com/dbt-labs/jaffle_shop/main/seeds/"

    @dlt.resource(write_disposition="replace")
    def customers():
        yield pd.read_csv(f"{BASE_URL}raw_customers.csv")

    @dlt.resource(write_disposition="replace")
    def orders():
        df = pd.read_csv(f"{BASE_URL}raw_orders.csv")
        df["_dlt_extracted_at"] = pd.Timestamp.utcnow()
        yield df

    @dlt.resource(write_disposition="replace")
    def payments():
        df = pd.read_csv(f"{BASE_URL}raw_payments.csv")
        df["_dlt_extracted_at"] = pd.Timestamp.utcnow()
        yield df


    return customers(), orders(), payments()

if __name__ == "__main__":
    pipeline = dlt.pipeline(
        pipeline_name="jaffle_shop_pipeline",
        destination='postgres',
        dataset_name="raw_jaffle_shop",
        restore_from_destination=False 
    )
    load_info = pipeline.run(jaffle_shop())
    
    print(load_info)