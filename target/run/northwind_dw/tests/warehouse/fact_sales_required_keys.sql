
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  select *
from "northwind_dw"."main_warehouse"."fact_sales"
where order_date_key is null
   or customer_key is null
   or employee_key is null
   or product_key is null
   or shipper_key is null
  
  
      
    ) dbt_internal_test