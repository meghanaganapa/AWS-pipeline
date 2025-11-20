-- Revenue by month
SELECT
    d.year,
    d.month,
    SUM(f.amount) AS revenue
FROM fact_orders f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

-- Revenue by country
SELECT
    c.country,
    SUM(f.amount) AS revenue
FROM fact_orders f
JOIN dim_customer c ON f.customer_id = c.customer_id
GROUP BY c.country
ORDER BY revenue DESC;

-- Total orders
SELECT COUNT(*) FROM fact_orders;
