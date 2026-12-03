from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.table(
    name="default.gold_table"
)
def gold_layer():
    return (
        spark.read.table("default.silver_table").filter(F.col("franchiseID") == "3000047")
    )

