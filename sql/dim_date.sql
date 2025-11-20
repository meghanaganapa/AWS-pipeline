CREATE TABLE dim_date (
    date_key DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT
);

INSERT INTO dim_date
SELECT DISTINCT
    TO_DATE(order_date, 'YYYY-MM-DD') AS date_key,
    EXTRACT(year FROM TO_DATE(order_date, 'YYYY-MM-DD')),
    EXTRACT(month FROM TO_DATE(order_date, 'YYYY-MM-DD')),
    EXTRACT(day FROM TO_DATE(order_date, 'YYYY-MM-DD'))
FROM qube_processed_ext.orders_enriched
WHERE order_date IS NOT NULL;
