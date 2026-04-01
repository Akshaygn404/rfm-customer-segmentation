SELECT 
    customer_unique_id,
    SUM(monetary) AS total_spent
FROM rfm_table
GROUP BY customer_unique_id
ORDER BY total_spent DESC
LIMIT 10;


SELECT *,
    CASE 
        WHEN recency <= 30 AND frequency >= 5 THEN 'Champions'
        WHEN recency <= 60 AND frequency >= 3 THEN 'Loyal Customers'
        WHEN recency <= 90 THEN 'Potential Loyalists'
        WHEN recency > 120 THEN 'Lost'
        ELSE 'At Risk'
    END AS segment
FROM rfm_table;

SELECT *,
    CASE 
        WHEN recency <= 30 AND frequency >= 5 THEN 'Champions'
        WHEN recency <= 60 AND frequency >= 3 THEN 'Loyal Customers'
        WHEN recency <= 90 THEN 'Potential Loyalists'
        WHEN recency > 120 THEN 'Lost'
        ELSE 'At Risk'
    END AS segment
FROM rfm_table;

SELECT 
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m') AS month,
    COUNT(*) AS total_orders
FROM orders
WHERE order_status = 'delivered'
GROUP BY month
ORDER BY month;

SELECT 
    c.customer_city,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_city
ORDER BY total_orders DESC
LIMIT 10;

SELECT 
    AVG(payment_value) AS avg_order_value
FROM payments;