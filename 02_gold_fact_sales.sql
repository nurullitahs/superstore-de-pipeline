-- =========================================================================
-- Gold Layer Transformation: Fact Sales (Star Schema)
-- Project: superstore-analytics-prod
-- Description: Joins master_data, order_data, and customer_data
--              into an analytics-ready table with Partitioning & Clustering
-- =========================================================================

CREATE OR REPLACE TABLE `superstore-analytics-prod.gold.fact_sales`
PARTITION BY order_date
CLUSTER BY region, product_category AS
SELECT
  m.order_id,
  m.order_date,
  o.ship_date,
  o.aging AS shipping_duration_days,
  o.ship_mode,
  o.order_priority,
  m.customer_id,
  c.customer_name,
  c.segment,
  m.product_category,
  m.product_name,
  m.region,
  m.country,
  m.state,
  m.city,
  -- Clean currency symbols & safely cast to FLOAT64
  SAFE_CAST(TRIM(REPLACE(CAST(m.sales AS STRING), '$', '')) AS FLOAT64) AS sales,
  m.quantity,
  m.discount,
  SAFE_CAST(TRIM(REPLACE(CAST(m.profit AS STRING), '$', '')) AS FLOAT64) AS profit,
  SAFE_CAST(TRIM(REPLACE(CAST(m.shipping_cost AS STRING), '$', '')) AS FLOAT64) AS shipping_cost
FROM `superstore-analytics-prod.prod.master_data` m
LEFT JOIN `superstore-analytics-prod.prod.order_data` o
  ON m.order_id = o.order_id
LEFT JOIN `superstore-analytics-prod.prod.customer_data` c
  ON m.customer_id = c.customer_id;
