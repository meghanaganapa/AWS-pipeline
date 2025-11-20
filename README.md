# 🚀 AWS Redshift Serverless Data Engineering Pipeline  
### End-to-End ELT Project: S3 → Glue → Redshift Serverless (External Tables + Star Schema)

This project demonstrates a complete modern **data engineering pipeline** built using Amazon S3, AWS Glue, and Amazon Redshift Serverless.  
It follows a **Fivetran-style ELT workflow**, starting from raw files, transforming them with Glue (PySpark), and creating an analytics-ready **star schema** in Redshift.

This pipeline is designed as a portfolio project to demonstrate skills in:
- Cloud data engineering  
- ELT/ETL workflows  
- Data warehousing (dimensions + fact tables)  
- Redshift external schemas  
- Glue ETL (PySpark)  
- S3 lakehouse architecture  
- SQL analytics  

---

# 🏗️ **Architecture Overview**

```text
+-----------------------+
|  Sample Data (CSV)    |
+----------+------------+
           |
           v
+-------------------------------+
|        S3 Raw Bucket          |
+-------------------------------+
           |
           v
+-------------------------------+
|     Glue Crawler (Raw)        |
+-------------------------------+
           |
           v
+-------------------------------+
|       Glue ETL Job            |
|     (PySpark Transform)       |
+-------------------------------+
           |
           v
+-------------------------------+
|  S3 Processed Bucket (Parquet)|
+-------------------------------+
           |
           v
+-------------------------------+
|  Glue Crawler (Processed)     |
+-------------------------------+
           |
           v
+------------------------------+
| Redshift External Schema     |
| (Glue Data Catalog + S3)     |
+------------------------------+
           |
           v
+----------------------------------------------+
| Star Schema in Redshift                      |
| (dim_customer, dim_date, fact_orders)        |
+----------------------------------------------+
           |
           v
+-------------------------------+
|     Analytics SQL Queries     |
+-------------------------------+
