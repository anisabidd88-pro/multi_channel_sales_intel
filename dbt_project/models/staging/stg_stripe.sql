-- models/staging/stg_stripe.sql
select
  charge_id,
  order_id,
  cast(amount as float) as amount,
  currency,
  paid_at,
  customer_email
from {{ ref('raw_stripe') }}
