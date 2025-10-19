-- models/marts/dim_products.sql
select
  product_id,
  product_name,
  price
from {{ ref('stg_shopify') }}
group by product_id, product_name, price
