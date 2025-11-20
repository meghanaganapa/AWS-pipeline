import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, to_date

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

RAW_DB = "qube_demo_raw_db"   # Change if needed
RAW_TABLE = "orders"          # Change if needed
PROCESSED_BUCKET = "qube-demo-processed-meghana"  # Change if needed

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args["JOB_NAME"], args)

orders_dyf = glueContext.create_dynamic_frame.from_catalog(
    database=RAW_DB,
    table_name=RAW_TABLE
)

orders_df = orders_dyf.toDF()

if "order_date" in orders_df.columns:
    orders_df = orders_df.withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd"))

if "amount" in orders_df.columns:
    orders_df = orders_df.withColumn("amount", col("amount").cast("double"))

output_path = f"s3://{PROCESSED_BUCKET}/processed/orders_enriched/"

(
    orders_df
    .repartition(1)
    .write
    .mode("overwrite")
    .parquet(output_path)
)

job.commit()
