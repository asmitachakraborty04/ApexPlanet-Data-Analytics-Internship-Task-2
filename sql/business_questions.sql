-- question_id: q01_sales_overview
-- question: What are the overall sales-record, customer, quantity, and revenue totals?
-- Note: Average sales is per worksheet row, not per order; Order_ID is not a reliable unique order key.
SELECT
    COUNT(*) AS sales_record_count,
    COUNT(DISTINCT Customer_ID) AS distinct_customer_count,
    COUNT(DISTINCT Order_ID) AS distinct_order_id_values,
    COUNT(DISTINCT Product) AS product_count,
    COUNT(DISTINCT Category) AS category_count,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    ROUND(AVG(Total_Sales), 2) AS average_sales_per_record
FROM sales_records;

-- question_id: q02_category_performance
-- question: Which categories contribute the most sales revenue and quantity?
SELECT
    Category,
    COUNT(*) AS sales_record_count,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    ROUND(AVG(Total_Sales), 2) AS average_sales_per_record
FROM sales_records
GROUP BY Category
ORDER BY total_revenue DESC;

-- question_id: q03_product_performance
-- question: Which products generate the most revenue and units sold?
SELECT
    Product,
    Category,
    COUNT(*) AS sales_record_count,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Total_Sales), 2) AS total_revenue
FROM sales_records
GROUP BY Product, Category
ORDER BY total_revenue DESC;

-- question_id: q04_city_performance
-- question: How do recorded sales vary by city, with missing city values shown explicitly?
SELECT
    COALESCE(City, '(Missing)') AS city,
    COUNT(*) AS sales_record_count,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    SUM(Quantity) AS total_quantity
FROM sales_records
GROUP BY City
ORDER BY total_revenue DESC;

-- question_id: q05_monthly_trend
-- question: What is the monthly sales revenue trend?
SELECT
    strftime('%Y-%m', Order_Date) AS sales_month,
    COUNT(*) AS sales_record_count,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    SUM(Quantity) AS total_quantity
FROM sales_records
GROUP BY strftime('%Y-%m', Order_Date)
ORDER BY sales_month;

-- question_id: q06_gender_comparison
-- question: How do recorded sales and revenue compare by gender?
SELECT
    Gender,
    COUNT(*) AS sales_record_count,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    ROUND(AVG(Total_Sales), 2) AS average_sales_per_record,
    SUM(Quantity) AS total_quantity
FROM sales_records
GROUP BY Gender
ORDER BY total_revenue DESC;

-- question_id: q07_above_average_category
-- question: Which categories have total revenue above the average category revenue?
SELECT
    Category,
    COUNT(*) AS sales_record_count,
    ROUND(SUM(Total_Sales), 2) AS total_revenue
FROM sales_records
GROUP BY Category
HAVING SUM(Total_Sales) > (
    SELECT AVG(category_revenue)
    FROM (
        SELECT SUM(Total_Sales) AS category_revenue
        FROM sales_records
        GROUP BY Category
    )
)
ORDER BY total_revenue DESC;
