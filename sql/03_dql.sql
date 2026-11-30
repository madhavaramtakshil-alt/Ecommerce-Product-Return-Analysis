-- 03_dql.sql : DQL (Data Query Language)
-- SELECT with WHERE, ORDER BY, GROUP BY, HAVING, joins and subqueries.

-- WHERE
SELECT order_id, cust_id, order_date, payment_method FROM orders
WHERE payment_method = 'COD' AND order_date > '2025-10-05';

SELECT cust_name, city FROM customers WHERE age_group = '18-24';

-- ORDER BY and LIMIT
SELECT prod_name, category, price FROM products
ORDER BY price DESC
LIMIT 5;

-- GROUP BY
SELECT reason, COUNT(*) AS total_returns, SUM(refund_amount) AS refunded
FROM returns
GROUP BY reason;

-- HAVING
SELECT reason, COUNT(*) AS total_returns
FROM returns
GROUP BY reason
HAVING COUNT(*) > 1;

-- INNER JOIN (four tables)
SELECT r.return_id, p.prod_name, c.cust_name, r.reason, r.refund_amount
FROM returns r
INNER JOIN orders o ON r.order_id = o.order_id
INNER JOIN products p ON o.prod_id = p.prod_id
INNER JOIN customers c ON o.cust_id = c.cust_id;

-- LEFT JOIN
SELECT c.cust_name, COUNT(o.order_id) AS orders_placed
FROM customers c
LEFT JOIN orders o ON c.cust_id = o.cust_id
GROUP BY c.cust_name;

-- Subqueries
SELECT prod_name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);

SELECT order_id, payment_method FROM orders
WHERE order_id IN (SELECT order_id FROM returns);
