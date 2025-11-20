CREATE TABLE fact_orders (
    order_id INT,
    customer_id INT,
    date_key DATE,
    status VARCHAR(50),
    amount DOUBLE PRECISION
);

INSERT INTO fact_orders
SELECT
    order_id,
    customer_id,
    TO_DATE(order_date, 'YYYY-MM-DD'),
    status,
    amount
FROM qube_processed_ext.orders_enriched;
