import sys
from pyspark.sql.types import TimestampType
import pandas as pd
from sqlalchemy import create_engine
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month,dayofmonth,split,trim
from pyspark.sql import SparkSession, functions as f


from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame
from awsglue.job import Job
from awsglue.transforms import ApplyMapping
from pyspark.sql.functions import split,trim

spark = SparkSession.builder.appName("glue-local-demo").getOrCreate()
glue_ctx = GlueContext(spark.sparkContext)
job = Job(glue_ctx)
job.init("glue-local-demo", {})



engine = create_engine('postgresql+psycopg2://myuser:mypassword@host.docker.internal:5432/mydatabase', echo=False)
query="select * from raw_data_earthquake_75"
df = pd.read_sql_query(query, con = engine)

print("Connected to dataframe....")
print("Connected to dataframe....")
df = spark.createDataFrame(df)
print('length of df .........',df.count())

glue_ctx = GlueContext(spark.sparkContext)
job = Job(glue_ctx)
job.init("glue-local-demo", {})

df = DynamicFrame.fromDF(df, glue_ctx, "source")


df = df.toDF()
df = df.withColumn("time",col('time').cast('timestamp'))
print("Time is converted")
print(type(df))
df.select("time").show()
df = df.withColumn("year", year("time"))
df = df.withColumn("month", month("time"))
df = df.withColumn("dayofmonth", dayofmonth("time"))
df = df.withColumn('Country', f.when(f.size(f.split('place', ',')) > 1, f.trim(f.split('place', ',')[1])) .otherwise('null'))
df = df.withColumn('Country', f.trim('Country'))
df = df.select('time','latitude', 'longitude', 'Country', 'depth', 'place', 'rms', 'gap', 'dmin', 'mag', 'depth')
df=df.toPandas()
print("DataFrame Converted to pandas")
df.isna().sum()
median_values = df[['rms', 'gap', 'dmin', 'depth']].median()

df[['rms', 'gap', 'dmin', 'depth']] = df[['rms', 'gap', 'dmin', 'depth']].fillna(median_values)

median_values = df[['rms', 'gap', 'dmin', 'depth']].median()
    
df[['rms', 'gap', 'dmin', 'depth']] = df[['rms', 'gap', 'dmin', 'depth']].fillna(median_values)
sorted_df = df.sort_values(by='mag', ascending=False)
print("Dataset Cleaned")
sorted_df = df.sort_values(by='mag', ascending=False)

print("All done :)")

job.commit()
 