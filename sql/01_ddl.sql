-- 01_ddl.sql : DDL (Data Definition Language)
-- Creates the four tables of the returns database.

CREATE TABLE customers (
  cust_id INTEGER PRIMARY KEY,
  cust_name TEXT NOT NULL,
  city TEXT,
  age_group TEXT
);

CREATE TABLE products (
  prod_id INTEGER PRIMARY KEY,
  prod_name TEXT NOT NULL,
  category TEXT,
  brand TEXT,
  price INTEGER
);

CREATE TABLE orders (
  order_id INTEGER PRIMARY KEY,
  cust_id INTEGER REFERENCES customers(cust_id),
  prod_id INTEGER REFERENCES products(prod_id),
  qty INTEGER,
  order_date TEXT,
  payment_method TEXT
);

CREATE TABLE returns (
  return_id INTEGER PRIMARY KEY,
  order_id INTEGER REFERENCES orders(order_id),
  return_date TEXT,
  reason TEXT,
  refund_amount INTEGER
);

SELECT name FROM sqlite_master WHERE type = 'table';

-- ALTER and DROP demo
ALTER TABLE customers ADD COLUMN email TEXT;
ALTER TABLE customers RENAME COLUMN age_group TO age_band;
CREATE TABLE temp_backup (id INTEGER);
DROP TABLE temp_backup;
SELECT name, type FROM pragma_table_info('customers');

-- put the table back to its original shape (DROP COLUMN needs SQLite 3.35+)
ALTER TABLE customers RENAME COLUMN age_band TO age_group;
ALTER TABLE customers DROP COLUMN email;
