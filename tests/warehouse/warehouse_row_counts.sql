with actual as (
    select 'dim_customer' as model_name, count(*) as row_count from {{ ref('dim_customer') }}
    union all
    select 'dim_employee', count(*) from {{ ref('dim_employee') }}
    union all
    select 'dim_product', count(*) from {{ ref('dim_product') }}
    union all
    select 'dim_shipper', count(*) from {{ ref('dim_shipper') }}
    union all
    select 'dim_date', count(*) from {{ ref('dim_date') }}
    union all
    select 'fact_sales', count(*) from {{ ref('fact_sales') }}
),
expected as (
    select * from (values
        ('dim_customer', 29),
        ('dim_employee', 9),
        ('dim_product', 45),
        ('dim_shipper', 4),
        ('dim_date', 1461),
        ('fact_sales', 2213)
    ) as expected_counts(model_name, row_count)
)

select
    actual.model_name,
    actual.row_count as actual_row_count,
    expected.row_count as expected_row_count
from actual
join expected using (model_name)
where actual.row_count <> expected.row_count
