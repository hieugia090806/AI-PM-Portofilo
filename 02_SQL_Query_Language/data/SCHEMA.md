# VinaShop database schema

VinaShop is a fictional Vietnamese online store. All data is generated for learning. Money is in **VND** (integers), dates are ISO text (`'YYYY-MM-DD'`, payments and events also have a time), and the dataset's "today" is **2026-06-30**.

Rebuild or explore it any time:

```bash
python run.py tables                                  # tables, columns and row counts
python run.py sql "SELECT * FROM orders LIMIT 5"
```

## Diagram

```mermaid
erDiagram
    cities ||--o{ customers : "lives in"
    cities ||--o{ employees : "works in"
    customers ||--o{ orders : places
    employees |o--o{ orders : "handles (store orders)"
    employees |o--o{ employees : manages
    orders ||--|{ order_items : contains
    products ||--o{ order_items : "sold as"
    categories ||--o{ products : groups
    categories |o--o{ categories : "parent of"
    orders ||--o{ payments : "paid by"
    customers ||--o{ reviews : writes
    products ||--o{ reviews : receives
    customers ||--o{ events : generates
    customers ||--|| churn_predictions : "scored by"
```

## Tables

| Table | Rows | One row is... | Key columns |
|-------|------|---------------|-------------|
| `cities` | 7 | a city where customers live or staff work | `city_id`, `name`, `region` (North, Central, South) |
| `customers` | 60 | a registered customer | `customer_id`, names, `email` and `phone` (may be NULL), `city_id`, `signup_date`, `birth_year` (may be NULL) |
| `categories` | 14 | a product category; `parent_id` builds a tree (up to 3 levels) | `category_id`, `name`, `parent_id` |
| `products` | 36 | a product | `product_id`, `name`, `category_id`, `price`, `cost`, `stock`, `is_active`, `launched_date` |
| `employees` | 15 | a staff member; `manager_id` builds the org chart | `employee_id`, `full_name`, `title`, `manager_id`, `city_id`, `hire_date`, `salary` |
| `orders` | 300 | an order (2025-01 to 2026-06) | `order_id`, `customer_id`, `employee_id` (NULL for online), `order_date`, `status`, `channel`, `shipping_fee` |
| `order_items` | 623 | one product line of an order | (`order_id`, `product_id`), `quantity`, `unit_price`, `discount` (0 to 0.15) |
| `payments` | 271 | a payment for an order (cancelled orders and unpaid COD orders have none) | `payment_id`, `order_id`, `method`, `amount`, `paid_at` |
| `reviews` | 150 | a product review by a customer | `review_id`, `product_id`, `customer_id`, `rating` (1 to 5), `comment` (may be NULL), `created_at` |
| `events` | 766 | a website/app event in 2026 | `event_id`, `customer_id`, `event_time`, `event_type` (view, add_to_cart, checkout, purchase), `properties` (JSON) |
| `churn_predictions` | 60 | a churn model's output for a customer | `customer_id`, `churn_score`, `predicted_churn`, `actual_churn` |

## Useful facts

* `orders.status` is one of `pending`, `shipped`, `delivered`, `cancelled`, `returned`; `orders.channel` is `web`, `app` or `store`.
* Line revenue = `quantity * unit_price * (1 - discount)`; payment `amount` = sum of line revenue + `shipping_fee` (rounded).
* Some customers never ordered, some products were never sold or reviewed: perfect for practising LEFT JOINs.
