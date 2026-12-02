select *
from "northwind_dw"."main_warehouse"."fact_sales"
where order_date_key is null
   or customer_key is null
   or employee_key is null
   or product_key is null
   or shipper_key is null