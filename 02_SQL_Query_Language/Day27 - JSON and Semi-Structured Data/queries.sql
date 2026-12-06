-- Day 27: JSON and semi-structured data
-- events.properties holds JSON text like {"product_id": 3, "device": "mobile", "source": "google", "value": 4890000}
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_event_fields
-- Task: For events 1 to 8 show event_id, event_type, device and product_id extracted from properties.
--   Order by event_id.


-- name: q2_traffic_sources
-- Task: Per traffic source: source, events (count) and customers (distinct customers). Order by events descending.


-- name: q3_purchase_value_by_device
-- Task: For 'purchase' events: device, purchases (count) and revenue (sum of the JSON "value"). Order by revenue descending.


-- name: q4_most_viewed_products
-- Task: Join the JSON product_id to products: product (name) and views (number of 'view' events) for the top 5.
--   Ties: product A to Z.


-- name: q5_customer_profile_json
-- Task: For customers 1 to 5 build customer_id and profile, a JSON object with keys "name" (first + ' ' + last),
--   "city" (city name) and "birth_year" (NULL becomes JSON null). Use json_object. Order by customer_id.


-- name: q6_products_as_json_array
-- Task: For category 5 (Phones) and 6 (Laptops): category (name) and products, a JSON array of product names
--   sorted A to Z (sort in a subquery, then json_group_array). Order by category.


-- name: q7_invalid_json_check
-- Task: Data quality: one row with total_events, valid_json (rows where json_valid(properties) = 1) and
--   missing_source (rows where the JSON has no "source" key, i.e. json_extract(...) IS NULL).

