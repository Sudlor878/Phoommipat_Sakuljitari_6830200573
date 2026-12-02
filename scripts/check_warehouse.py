"""ตรวจจำนวนแถวและยอดขายใน warehouse เทียบกับข้อมูล raw"""
from pathlib import Path
from decimal import Decimal

import duckdb


ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "northwind_dw.duckdb"


def check_equal(label: str, actual: object, expected: object) -> None:
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected}, got {actual}")
    print(f"PASS {label}: {actual}")


def check_money(label: str, actual: object, expected: object) -> None:
    actual_value = Decimal(str(actual)).quantize(Decimal("0.01"))
    expected_value = Decimal(str(expected)).quantize(Decimal("0.01"))
    check_equal(label, actual_value, expected_value)


def main() -> None:
    with duckdb.connect(str(DB_PATH), read_only=True) as con:
        expected_counts = {
            "dim_customer": 29,
            "dim_employee": 9,
            "dim_product": 45,
            "dim_shipper": 4,
            "dim_date": 1461,
            "fact_sales": 2213,
        }
        for table, expected in expected_counts.items():
            actual = con.execute(
                f"SELECT count(*) FROM main_warehouse.{table}"
            ).fetchone()[0]
            check_equal(f"{table} row count", actual, expected)

        source_tables = {
            "current": ("raw.order_details", 58),
            "legacy": ("raw.legacy_order_details", 2155),
        }
        for source_system, (source_table, expected_count) in source_tables.items():
            source_count, source_total = con.execute(
                f"""
                SELECT count(*),
                       round(sum(quantity * unit_price * (1 - discount)), 2)
                FROM {source_table}
                """
            ).fetchone()
            check_equal(f"{source_system} raw row count", source_count, expected_count)

            fact_count, fact_total = con.execute(
                """
                SELECT count(*), round(sum(net_amount), 2)
                FROM main_warehouse.fact_sales
                WHERE source_system = ?
                """,
                [source_system],
            ).fetchone()
            check_equal(f"{source_system} fact row count", fact_count, source_count)
            check_money(f"{source_system} sales total", fact_total, source_total)

        warehouse_total = con.execute(
            "SELECT round(sum(net_amount), 2) FROM main_warehouse.fact_sales"
        ).fetchone()[0]
        raw_total = con.execute(
            """
            SELECT round(sum(quantity * unit_price * (1 - discount)), 2)
            FROM (
                SELECT quantity, unit_price, discount FROM raw.order_details
                UNION ALL
                SELECT quantity, unit_price, discount FROM raw.legacy_order_details
            )
            """
        ).fetchone()[0]
        check_money("combined sales total", warehouse_total, raw_total)


if __name__ == "__main__":
    main()
