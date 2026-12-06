#103 and 104 will be skipped. Else use Explode_Outer
from pyspark.sql import functions as F

orders_df = spark.createDataFrame([
    (101, ["laptop", "mouse"]),
    (102, ["keyboard"]),
    (103, []),
    (104, None),
], ["order_id", "items"])

orders_df.select(
    "order_id",
    F.explode("items").alias("item")
).show()

