CREATE TABLE dim_customer (
    customer_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    signup_date DATE,
    country VARCHAR(10)
);

INSERT INTO dim_customer
SELECT DISTINCT
    customer_id,
    first_name,
    last_name,
    email,
    TO_DATE(signup_date, 'YYYY-MM-DD'),
    country
FROM qube_processed_ext.orders_enriched;
