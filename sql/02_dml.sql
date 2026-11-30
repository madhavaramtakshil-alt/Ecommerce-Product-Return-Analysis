-- 02_dml.sql : DML (Data Manipulation Language)
-- INSERT, UPDATE and DELETE.

INSERT INTO customers (cust_name, city, age_group) VALUES
 ('Ravi','Hyderabad','25-34'),('Sneha','Warangal','18-24'),
 ('Arjun','Karimnagar','35-44'),('Meena','Hyderabad','18-24'),
 ('Kiran','Nizamabad','45+'),('Divya','Khammam','25-34'),
 ('Sai','Hyderabad','18-24'),('Lakshmi','Nalgonda','35-44');

INSERT INTO products (prod_name, category, brand, price) VALUES
 ('Cotton Kurta','Fashion','Urbano',799),
 ('Running Shoes','Footwear','StrideX',2499),
 ('Bluetooth Earbuds','Electronics','Zenta',1999),
 ('Mixer Grinder','Home & Kitchen','Veda',3499),
 ('Face Serum','Beauty','Glowly',599),
 ('Denim Jacket','Fashion','Urbano',1999),
 ('Smartphone','Electronics','VoltEdge',18999),
 ('Novel Set','Books','PageTurn',450);

INSERT INTO orders (order_id, cust_id, prod_id, qty, order_date, payment_method) VALUES
 (1,1,1,1,'2025-10-02','UPI'),(2,2,2,1,'2025-10-03','COD'),
 (3,3,4,1,'2025-10-05','Credit Card'),(4,4,6,2,'2025-10-06','COD'),
 (5,1,3,1,'2025-10-08','UPI'),(6,5,7,1,'2025-10-09','Debit Card'),
 (7,6,5,3,'2025-10-10','UPI'),(8,2,1,2,'2025-10-12','COD'),
 (9,4,2,1,'2025-10-14','COD'),(10,3,8,2,'2025-10-15','UPI'),
 (11,6,3,1,'2025-10-17','Wallet'),(12,1,6,1,'2025-10-18','UPI'),
 (13,5,4,1,'2025-10-19','COD'),(14,2,5,1,'2025-10-20','UPI');

INSERT INTO returns (return_id, order_id, return_date, reason, refund_amount) VALUES
 (1,2,'2025-10-08','Size / fit issue',2499),
 (2,4,'2025-10-11','Size / fit issue',3998),
 (3,8,'2025-10-17','Not as described',1598),
 (4,5,'2025-10-14','Defective item',1999),
 (5,9,'2025-10-20','Size / fit issue',2499),
 (6,13,'2025-10-25','Damaged product',3499);

SELECT * FROM customers;
SELECT * FROM orders;

-- UPDATE
SELECT prod_id, prod_name, price FROM products WHERE prod_id = 2;
UPDATE products SET price = 2299 WHERE prod_id = 2;
SELECT prod_id, prod_name, price FROM products WHERE prod_id = 2;

-- DELETE
SELECT COUNT(*) AS total_returns FROM returns;
DELETE FROM returns WHERE return_id = 6;
SELECT COUNT(*) AS total_returns FROM returns;
