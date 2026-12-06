-- A messy, denormalised export from an old spreadsheet (given). Every row repeats customer and product data.
CREATE TABLE raw_sales (
    row_id          INTEGER PRIMARY KEY,
    order_ref       TEXT,
    order_date      TEXT,
    customer_email  TEXT,
    customer_name   TEXT,
    city            TEXT,
    product         TEXT,
    category        TEXT,
    unit_price      INTEGER,
    quantity        INTEGER
);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1001', '2026-05-22', 'hoa.pham@gmail.com', 'Pham Hoa', 'ho chi minh city ', 'Linen Shirt', 'Fashion', 450000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1001', '2026-05-22', 'HOA.PHAM@GMAIL.COM', 'Pham Hoa', 'ho chi minh city ', 'Power Bank ', 'Electronics', 690000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1002', '2026-05-23', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Coffee Phin Set', 'Home', 150000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1002', '2026-05-23', 'Khanh.bui@gmail.com ', 'Bui Khanh', 'Can Tho', 'Wireless Mouse', 'Electronics', 290000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1003', '2026-05-01', 'lan.nguyen@gmail.com', 'Nguyen Lan', 'Ho Chi Minh City', 'Power Bank ', 'Electronics', 690000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1003', '2026-05-01', 'lan.nguyen@gmail.com', 'Nguyen Lan', ' hcmc', 'Coffee Phin Set', 'Home', 150000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1004', '2026-05-14', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Wireless Mouse ', 'Electronics', 290000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1004', '2026-05-14', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Clean Code', 'Books', 380000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1004', '2026-05-14', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Wireless Mouse ', 'Electronics', 290000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1005', '2026-05-07', '  khanh.bui@gmail.com', 'Bui Khanh', 'Can Tho', 'Power Bank', 'Electronics', 690000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1005', '2026-05-07', 'Khanh.bui@gmail.com ', 'Bui Khanh', 'Can Tho', 'Wireless Mouse ', 'Electronics', 290000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1006', '2026-05-02', 'minh.tran@yahoo.com', 'Tran Minh', 'HN', 'Wireless Mouse', 'Electronics', 290000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1006', '2026-05-02', 'Minh.tran@yahoo.com ', 'Tran Minh', 'ha noi', 'Rice Cooker', 'Home', 1290000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1007', '2026-05-23', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Wireless Mouse ', 'Electronics', 290000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1008', '2026-05-31', 'minh.tran@yahoo.com', 'Tran Minh', 'Ha Noi', 'Wireless Mouse ', 'Electronics', 290000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1008', '2026-05-31', 'minh.tran@yahoo.com', 'Tran Minh', 'ha noi', 'Power Bank', 'Electronics', 690000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1008', '2026-05-31', 'minh.tran@yahoo.com', 'Tran Minh', 'Hanoi', 'Rice Cooker', 'Home', 1290000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1009', '2026-05-20', 'Minh.tran@yahoo.com ', 'Tran Minh', 'Ha Noi', 'Wireless Mouse ', 'Electronics', 290000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1010', '2026-05-27', 'Mai.ho@yahoo.com ', 'Ho Mai', 'Da Nang', 'Coffee Phin Set', 'Home', 150000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1010', '2026-05-27', 'MAI.HO@YAHOO.COM', 'Ho Mai', 'Da Nang', 'Power Bank', 'Electronics', 690000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1011', '2026-05-05', 'hoa.pham@gmail.com', 'Pham Hoa', 'Ho Chi Minh City', 'Linen Shirt ', 'Fashion', 450000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1011', '2026-05-05', 'HOA.PHAM@GMAIL.COM', 'Pham Hoa', 'Ho Chi Minh City', 'Power Bank ', 'Electronics', 690000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1011', '2026-05-05', 'HOA.PHAM@GMAIL.COM', 'Pham Hoa', 'HCM', 'Clean Code', 'Books', 380000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1011', '2026-05-05', 'hoa.pham@gmail.com', 'Pham Hoa', ' hcmc', 'Linen Shirt', 'Fashion', 450000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1012', '2026-05-16', 'KHANH.BUI@GMAIL.COM', 'Bui Khanh', 'Can Tho', 'Coffee Phin Set', 'Home', 150000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1012', '2026-05-16', 'khanh.bui@gmail.com', 'Bui Khanh', 'Can Tho', 'Linen Shirt', 'Fashion', 450000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1013', '2026-05-18', 'AN.LE@OUTLOOK.COM', 'Le An', 'Da Nang', 'Wireless Mouse', 'Electronics', 290000, 1);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1013', '2026-05-18', 'An.le@outlook.com ', 'Le An', 'Da Nang', 'Power Bank', 'Electronics', 690000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1014', '2026-05-11', 'hoa.pham@gmail.com', 'Pham Hoa', ' hcmc', 'Rice Cooker', 'Home', 1290000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1014', '2026-05-11', 'HOA.PHAM@GMAIL.COM', 'Pham Hoa', 'ho chi minh city ', 'Wireless Mouse ', 'Electronics', 290000, 3);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1015', '2026-05-11', 'Mai.ho@yahoo.com ', 'Ho Mai', ' Da Nang', 'Clean Code', 'Books', 380000, 2);
INSERT INTO raw_sales (order_ref, order_date, customer_email, customer_name, city, product, category, unit_price, quantity) VALUES ('SO-1015', '2026-05-11', 'mai.ho@yahoo.com', 'Ho Mai', ' Da Nang', 'Coffee Phin Set', 'Home', 150000, 1);
