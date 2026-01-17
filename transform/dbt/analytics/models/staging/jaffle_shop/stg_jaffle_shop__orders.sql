{{
    config(
        materialized='incremental',
        unique_key='order_id',
        incremental_strategy='delete+insert',
        on_schema_change='fail'
    )
}}

select
    id as order_id,
    user_id as customer_id,
    order_date,
    status,
    _dlt_extracted_at as _etl_loaded_at

from {{ source('jaffle_shop', 'orders') }}

{% if is_incremental() %}
where _etl_loaded_at >
      (select max(_etl_loaded_at) from {{ this }})
{% endif %}
