PROMPT 1 — SQL Query Optimization

Context:
I am working with a large sales fact table containing more than 1 billion rows in a Snowflake data warehouse. The query execution time is very slow during dashboard refreshes.

Role:
Act as a senior Data Warehouse Performance Optimization Expert.

Task:
Optimize the following SQL query for better performance.

Query:
SELECT customer_id, SUM(amount) AS total_sales
FROM sales
WHERE sale_date >= '2025-01-01'
GROUP BY customer_id
ORDER BY total_sales DESC;

Constraints:
- Focus only on performance optimization
- Assume distributed compute environment
- Minimize full table scans
- Suggest partitioning or indexing strategies if required

Format:
1. Optimized SQL Query
2. Explanation of optimizations
3. Performance improvement suggestions

Example:
Use techniques like predicate pushdown, clustering, partition pruning, and efficient aggregations.







PROMPT 2 — Data Quality Validation

Context:
I have received transactional sales data from multiple external vendors. The dataset may contain missing values, duplicate records, negative sales amounts, and inconsistent date formats.

Role:
Act as a senior Data Quality Analyst.

Task:
Analyze the dataset and identify possible data quality issues. Suggest validation checks and cleaning strategies.

Constraints:
- Focus only on data quality
- Do not modify the original schema
- Consider scalability for large datasets

Format:
1. Identified Issues
2. Recommended Validation Rules
3. Suggested Cleaning Strategies
4. Risk Level for Each Issue

Example:
Detect duplicate transaction IDs, null customer IDs, invalid timestamps, and negative revenue values.




PROMPT 3 — ETL Pipeline Design

Context:
An e-commerce company generates customer activity logs, order data, and payment transactions every minute. The business requires a near real-time analytics dashboard.

Role:
Act as a senior Data Engineering Architect.

Task:
Design a scalable ETL pipeline architecture for processing and analyzing the streaming data.

Constraints:
- Support near real-time processing
- Ensure fault tolerance
- Handle high-volume data ingestion
- Use cloud-native technologies

Format:
1. Architecture Overview
2. Recommended Technologies
3. Data Flow Explanation
4. Scalability Considerations
5. Monitoring and Logging Strategy

Example:
Include technologies such as Kafka, Spark Streaming, Airflow, Data Lake, and Data Warehouse.