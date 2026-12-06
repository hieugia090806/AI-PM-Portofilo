# Day 18: Creating Tables 🏗️

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

Until now you only **read** data. Today you design tables with the right types and **constraints**, so that bad data cannot get in. Good constraints are the cheapest data quality tool there is, and clean data is what AI models need most.

The scenario: VinaShop launches a loyalty programme with tiers (Bronze, Silver, Gold...), members and badges.

## Concepts

| Concept | Example |
|---------|---------|
| Create a table | `CREATE TABLE t (col TYPE constraints, ...);` |
| Types in SQLite | `INTEGER`, `REAL`, `TEXT`, `BLOB` (PostgreSQL has many more: `VARCHAR(n)`, `NUMERIC`, `DATE`, `BOOLEAN`, `TIMESTAMP`) |
| `PRIMARY KEY` | unique identifier of a row; `INTEGER PRIMARY KEY` auto-numbers in SQLite |
| `NOT NULL` | value required |
| `UNIQUE` | no duplicates in that column |
| `DEFAULT x` | used when an INSERT does not give a value |
| `CHECK (condition)` | custom rule, e.g. `CHECK (points >= 0)` |
| `REFERENCES other(col)` | foreign key: the value must exist in the other table |
| Composite primary key | `PRIMARY KEY (member_id, badge)` as a table level constraint |
| Change a table | `ALTER TABLE t ADD COLUMN c TEXT;` |
| Table from a query | `CREATE TABLE t AS SELECT ...;` |
| Remove a table | `DROP TABLE IF EXISTS t;` |

ℹ️ SQLite only enforces foreign keys after `PRAGMA foreign_keys = ON;`. The test helper turns it on for you; remember it in your own projects.

## Your tasks (in `queries.sql`)

1. **`create_loyalty_tiers`**: Create table loyalty_tiers with columns: tier_id INTEGER primary key; name TEXT required and unique; min_points INTEGER required, must be >= 0; discount_pct REAL required, default 0, must be between 0 and 30.
2. **`create_loyalty_members`**: Create table loyalty_members with columns: member_id INTEGER primary key; customer_id INTEGER required, unique, foreign key to customers; tier_id INTEGER required, foreign key to loyalty_tiers; points INTEGER required, default 0, must be >= 0; joined_on TEXT required, default '2026-06-30'.
3. **`create_member_badges`**: Create table member_badges with member_id (INTEGER, required, foreign key to loyalty_members), badge (TEXT, required) and earned_on (TEXT, optional). The primary key is the PAIR (member_id, badge).
4. **`add_referral_code`**: Add an optional TEXT column referral_code to loyalty_members (ALTER TABLE).
5. **`create_vip_snapshot`**: Create table vip_customers FROM A QUERY (CREATE TABLE ... AS SELECT) with columns customer_id and total_spent (sum of payments.amount), only for customers who spent at least 50,000,000 VND.
6. **`drop_badges_safely`**: Drop member_badges in a way that does NOT fail if the table is already gone (it must work twice in a row).

## How to check your work

```bash
cd "Day18 - Creating Tables"
python -m pytest -v
```

The tests create the tables from your scripts, then try to insert good **and bad** rows to make sure your constraints catch them.

<details>
<summary>💡 Hints</summary>

* Column order matters for the tests: follow the order given in each task.
* A column-level FK: `customer_id INTEGER NOT NULL UNIQUE REFERENCES customers(customer_id)`.
* A composite key must be written after the columns: `PRIMARY KEY (member_id, badge)`.

</details>

## Stretch goals ⭐

1. Add `ON DELETE CASCADE` to `member_badges.member_id` and check what happens when a member is deleted.
2. Draw the ER diagram of the loyalty tables in [dbdiagram.io](https://dbdiagram.io).

## Self-check questions

* What is the difference between `UNIQUE` and `PRIMARY KEY`?
* Why is `CREATE TABLE ... AS SELECT` handy, and what does it **not** copy from the original tables (hint: constraints)?
