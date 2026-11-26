-- MySQL 8: import output/clean_sales.csv using Workbench Table Data Import Wizard after creating table.
CREATE TABLE sales(sale_id VARCHAR(20) PRIMARY KEY,sale_date DATE,region VARCHAR(20),product_id VARCHAR(10),category VARCHAR(30),quantity INT,discount_pct INT,unit_price DECIMAL(12,2),net_sales DECIMAL(14,2));
-- Run below after import.
SELECT region, COUNT(*) AS orders, SUM(quantity) AS units, SUM(net_sales) AS revenue, AVG(net_sales) AS average_order_value FROM sales GROUP BY region ORDER BY revenue DESC;
SELECT DATE_FORMAT(sale_date,'%Y-%m') AS month, SUM(net_sales) AS revenue FROM sales GROUP BY month ORDER BY month;
SELECT category,SUM(net_sales) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;
WITH regional AS (SELECT region,SUM(net_sales) AS revenue FROM sales GROUP BY region) SELECT *, DENSE_RANK() OVER(ORDER BY revenue DESC) AS revenue_rank FROM regional;
SELECT COUNT(*) AS rows_loaded, COUNT(DISTINCT sale_id) AS unique_ids, SUM(net_sales <> quantity*unit_price*(1-discount_pct/100)) AS calculation_errors FROM sales;
