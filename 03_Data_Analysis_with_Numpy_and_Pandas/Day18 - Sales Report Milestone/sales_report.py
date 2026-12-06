"""Day 18: VinaShop sales report in pandas (Phase 2 milestone).

Definitions: a "valid order" has status != 'cancelled'; "revenue" = payments.amount;
"item revenue" = quantity * unit_price * (1 - discount). Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd


def kpis(orders, payments):
    """{'orders': all orders, 'customers': distinct customers who ordered, 'revenue': total payments (int),
    'avg_payment': mean payment rounded to 0, 'cancel_rate_pct': % of orders cancelled rounded to 1}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def monthly_revenue(payments):
    """Revenue and number of payments per month of paid_at: DataFrame indexed by 'YYYY-MM' (index name 'month')
    with columns revenue and payments, sorted by month."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_products(order_items, orders, products, n=5):
    """Top n products by item revenue from valid orders: columns product, units, revenue (rounded to 0),
    sorted by revenue descending, with a fresh 0..n-1 index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def customer_360(customers, orders, payments, reviews):
    """One row per customer (all 60, sorted by customer_id, fresh index) with columns:
    customer_id, valid_orders (0 if none), total_spent (0 if none, int), avg_rating (2 decimals, NaN if none),
    last_order (latest valid order_date, NaT if none)."""
    # TODO: aggregate each table separately, then left-merge onto customers
    raise NotImplementedError("TODO: implement this")


def city_leaderboard(c360, customers, cities):
    """From customer_360: per city name, customers (count), buyers (total_spent > 0), revenue (sum) and
    revenue_per_customer (rounded to 0). Indexed by city (index name 'city'), sorted by revenue descending."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(kpi, monthly, top, path):
    """Write a small Markdown report: a '# VinaShop sales report' title, a '## KPIs' section with one
    '- name: value' line per KPI, then '## Monthly revenue' and '## Top products' sections with tables from
    DataFrame.to_markdown() if available, otherwise to_string()."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from pathlib import Path

    from vinashop import load
    o, p = load("orders"), load("payments")
    write_report(kpis(o, p), monthly_revenue(p), top_products(load("order_items"), o, load("products")),
                 Path(__file__).parent / "sales_report.md")
    print(Path(__file__).parent / "sales_report.md")
