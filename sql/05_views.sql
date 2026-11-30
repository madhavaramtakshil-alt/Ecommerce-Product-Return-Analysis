-- 05_views.sql : database views
-- A view stores a SELECT query, not the data.

CREATE VIEW v_returned_orders AS
SELECT r.return_id, p.prod_name, c.cust_name, r.reason
FROM returns r
JOIN orders o ON r.order_id = o.order_id
JOIN products p ON o.prod_id = p.prod_id
JOIN customers c ON o.cust_id = c.cust_id;

SELECT * FROM v_returned_orders;

CREATE VIEW v_category_returns AS
SELECT p.category, COUNT(r.return_id) AS returns_count,
       SUM(r.refund_amount) AS refunded
FROM products p
LEFT JOIN orders o ON p.prod_id = o.prod_id
LEFT JOIN returns r ON o.order_id = r.order_id
GROUP BY p.category;

SELECT * FROM v_category_returns ORDER BY returns_count DESC;

CREATE VIEW v_cod_returns AS
SELECT r.return_id, o.order_id, p.prod_name, r.refund_amount
FROM returns r
JOIN orders o ON r.order_id = o.order_id
JOIN products p ON o.prod_id = p.prod_id
WHERE o.payment_method = 'COD';

SELECT * FROM v_cod_returns;

-- DROP VIEW removes only the saved query, the tables stay
DROP VIEW v_returned_orders;
SELECT name FROM sqlite_master WHERE type = 'view';
