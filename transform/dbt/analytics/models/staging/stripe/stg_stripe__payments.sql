{{
    config(
        materialized='incremental',
        unique_key='payment_id',
        on_schema_change='fail'
    )
}}

select
    id as payment_id,
    order_id,
    payment_method,
    amount / 100 as amount,
    _dlt_extracted_at as _batched_at
    
from {{ source('stripe', 'payments') }}

{% if is_incremental() %}
where _batched_at > (select max(_batched_at) from {{ this }})
{% endif %}