-- models/marts/fct_sales.sql
select
  s.order_id,
  s.product_id,
  s.product_name,
  s.quantity,
  s.price,
  coalesce(r.amount, s.quantity * s.price) as total_amount,
  date(s.order_date) as sale_date
from {{ ref('stg_shopify') }} s
left join {{ ref('stg_stripe') }} r using (order_id)
