
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  select round(sum(net_amount), 2) as actual_total
from "northwind_dw"."main_warehouse"."fact_sales"
having round(sum(net_amount), 2) <> 942697.65
  
  
      
    ) dbt_internal_test