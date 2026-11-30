-- 04_tcl.sql : TCL (Transaction Control Language)
-- COMMIT keeps changes, ROLLBACK TO a savepoint undoes the later ones.

BEGIN TRANSACTION;
UPDATE returns SET refund_amount = 2299 WHERE return_id = 1;
SAVEPOINT sp1;
UPDATE returns SET refund_amount = 0 WHERE return_id = 2;
ROLLBACK TO sp1;
COMMIT;

SELECT return_id, refund_amount FROM returns WHERE return_id IN (1, 2);
