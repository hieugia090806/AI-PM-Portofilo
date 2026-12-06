# Datasets

| File | Rows | Description |
|------|------|-------------|
| `cities.csv`, `customers.csv`, `categories.csv`, `products.csv`, `employees.csv`, `orders.csv`, `order_items.csv`, `payments.csv`, `reviews.csv`, `events.csv`, `churn_predictions.csv` | 7 to 766 | **VinaShop**, the fictional Vietnamese online store from the SQL course (`02_SQL_Query_Language/data/SCHEMA.md` describes every column). Money in VND, dataset "today" = 2026-06-30. |
| `customers_raw.csv` | 64 | A messy export of the 60 customers (spaces, capitals, `N/A`, mixed phone and date formats, duplicates) for Day 12. |
| `air_quality_hcm.csv` | 2,100 | Hourly PM2.5 (µg/m³) and temperature in Ho Chi Minh City, Q1 2026, with missing hours, missing readings and sensor glitches, for Day 19. |

All data is generated for learning. Load the VinaShop tables with:

```python
from vinashop import load
orders = load("orders")          # date columns already parsed, phone numbers kept as text
```
