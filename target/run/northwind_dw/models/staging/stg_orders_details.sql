
  
  create view "northwind_dw"."main_staging"."stg_orders_details__dbt_tmp" as (
    select
    id as order_detail_id,
    order_id,
    product_id,
    quantity,
    unit_price,
    discount,
    status_id,
    date_allocated,
    purchase_order_id,
    inventory_id,
    'current' as source_system
from "northwind_dw"."raw"."order_details"
  );
