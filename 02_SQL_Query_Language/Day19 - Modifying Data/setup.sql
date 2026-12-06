-- Loyalty tables from Day 18 (given), created before your scripts run.
CREATE TABLE loyalty_tiers (
    tier_id       INTEGER PRIMARY KEY,
    name          TEXT NOT NULL UNIQUE,
    min_points    INTEGER NOT NULL CHECK (min_points >= 0),
    discount_pct  REAL NOT NULL DEFAULT 0 CHECK (discount_pct BETWEEN 0 AND 30)
);
CREATE TABLE loyalty_members (
    member_id    INTEGER PRIMARY KEY,
    customer_id  INTEGER NOT NULL UNIQUE REFERENCES customers(customer_id),
    tier_id      INTEGER NOT NULL REFERENCES loyalty_tiers(tier_id),
    points       INTEGER NOT NULL DEFAULT 0 CHECK (points >= 0),
    joined_on    TEXT NOT NULL DEFAULT '2026-06-30'
);
