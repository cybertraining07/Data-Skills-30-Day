
-- DAY 27: ADVANCED SQL ANALYTICS
-- Retail Business Intelligence

-- 1. Overall business performance
SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price), 2) AS total_revenue,
    ROUND(SUM(quantity * (unit_price - cost_per_unit)), 2) AS total_profit,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit))
        * 100.0 / SUM(quantity * unit_price),
        2
    ) AS profit_margin_pct
FROM retail_transactions;


-- 2. Revenue and profit by region
SELECT
    region,
    COUNT(*) AS transactions,
    ROUND(SUM(quantity * unit_price), 2) AS revenue,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit)), 2
    ) AS profit
FROM retail_transactions
GROUP BY region
ORDER BY revenue DESC;


-- 3. Category performance
SELECT
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price), 2) AS revenue,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit)), 2
    ) AS profit
FROM retail_transactions
GROUP BY category
ORDER BY revenue DESC;


-- 4. Monthly business performance
SELECT
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS transactions,
    ROUND(SUM(quantity * unit_price), 2) AS revenue,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit)), 2
    ) AS profit
FROM retail_transactions
GROUP BY month
ORDER BY month;


-- 5. Top 5 customers using a CTE
WITH customer_summary AS (
    SELECT
        customer_id,
        COUNT(*) AS transactions,
        ROUND(SUM(quantity * unit_price), 2) AS total_spending
    FROM retail_transactions
    GROUP BY customer_id
)
SELECT
    customer_id,
    transactions,
    total_spending
FROM customer_summary
ORDER BY total_spending DESC
LIMIT 5;


-- 6. Product revenue ranking using a window function
WITH product_summary AS (
    SELECT
        product,
        category,
        ROUND(SUM(quantity * unit_price), 2) AS revenue
    FROM retail_transactions
    GROUP BY product, category
)
SELECT
    product,
    category,
    revenue,
    RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM product_summary
ORDER BY revenue_rank;


-- 7. Regional revenue ranking
WITH regional_summary AS (
    SELECT
        region,
        ROUND(SUM(quantity * unit_price), 2) AS revenue
    FROM retail_transactions
    GROUP BY region
)
SELECT
    region,
    revenue,
    DENSE_RANK() OVER (ORDER BY revenue DESC) AS regional_rank
FROM regional_summary
ORDER BY regional_rank;


-- 8. Average order value by customer
SELECT
    customer_id,
    COUNT(*) AS transactions,
    ROUND(AVG(quantity * unit_price), 2) AS average_transaction_value,
    ROUND(SUM(quantity * unit_price), 2) AS lifetime_value
FROM retail_transactions
GROUP BY customer_id
ORDER BY lifetime_value DESC;


-- 9. Profit margin by product
SELECT
    product,
    category,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit)), 2
    ) AS total_profit,
    ROUND(
        SUM(quantity * (unit_price - cost_per_unit))
        * 100.0 / SUM(quantity * unit_price),
        2
    ) AS profit_margin_pct
FROM retail_transactions
GROUP BY product, category
ORDER BY profit_margin_pct DESC;


-- 10. Running monthly revenue using a window function
WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', transaction_date) AS month,
        SUM(quantity * unit_price) AS revenue
    FROM retail_transactions
    GROUP BY month
)
SELECT
    month,
    ROUND(revenue, 2) AS monthly_revenue,
    ROUND(
        SUM(revenue) OVER (
            ORDER BY month
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ),
        2
    ) AS cumulative_revenue
FROM monthly_revenue
ORDER BY month;
