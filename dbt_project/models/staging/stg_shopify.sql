-- models/staging/stg_shopify.sql
select
  order_id,
  product_id,
  product_name,
  cast(quantity as integer) as quantity,
  cast(price as float) as price,
  order_date
from {{ ref('raw_shopify') }}
