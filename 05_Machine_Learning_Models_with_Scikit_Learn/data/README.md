# Datasets

All five datasets are synthetic (generated for learning) but built to behave like real Vietnamese business data: realistic ranges, categorical columns, missing values, outliers, class imbalance and one deliberate leakage trap. Load any of them with:

```python
from mldata import load
df = load("houses_hcm")
```

| File | Rows | Target | Used on |
|------|------|--------|---------|
| `houses_hcm.csv` | 2,000 | `price_billion` (regression) | Days 02 to 10, 24 to 29 |
| `customers_churn.csv` | 3,000 | `churned` (binary, about 31% positive) | Days 15 to 20, 25 to 27 |
| `reviews_text.csv` | 1,500 | `sentiment` / `rating` (text classification) | Day 13 |
| `transactions.csv` | 6,000 | `is_fraud` (binary, about 1.3% positive) | Days 18 and 23 |
| `deliveries.csv` | 5,000 | `late` (binary, about 41% positive) | Day 30 capstone |

## Columns

**houses_hcm**: `listing_id`, `district`, `area_m2`, `bedrooms`, `bathrooms`, `floor` (some missing), `building_age` (years, some missing), `distance_center_km`, `has_balcony`, `furnished` (none, basic, full), `legal_status` (pink_book, pending), `listed_date`, `price_billion` (VND; a few listings have a data entry error, 10 times too high).

**customers_churn**: `customer_id`, `tenure_months`, `age`, `city`, `plan` (basic, plus, premium), `monthly_spend_k` (thousand VND), `orders_last_90d`, `days_since_last_order`, `support_tickets`, `avg_rating_given` (some missing), `app_sessions_30d`, `uses_voucher`, `payment_method`, `churned`.

**reviews_text**: `review_id`, `category`, `text`, `rating` (1 to 5), `sentiment` (positive for 4 to 5, negative for 1 to 2, neutral for 3).

**transactions**: `transaction_id`, `amount_vnd`, `hour`, `merchant_category`, `distance_from_home_km`, `tx_last_24h`, `new_device`, `foreign_ip`, `is_fraud`.

**deliveries**: `order_id`, `order_time` (July 2025 to June 2026, sorted), `district`, `distance_km`, `items`, `weight_kg`, `weather` (sunny, rain, storm), `shipper_experience_months`, `prep_time_min`, `promised_min`, `actual_delivery_min`, `late`. ⚠️ One of these columns is only known **after** the delivery. Using it as a feature is leakage (Day 30).

Built-in scikit-learn datasets (iris, wine, breast cancer, digits, diabetes) ship with the library and are also used; they need no download.
