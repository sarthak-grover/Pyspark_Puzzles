%python
from pyspark.sql.functions import *

customers_data = [
    (1, "Joe"),
    (2, "Henry"),
    (3, "Sam"),
    (4, "Max")
]

orders_data = [
    (1, 3),
    (2, 1)
]

customers_columns = ["id", "name"]
orders_columns = ["id", "customerId"]

customers_df = spark.createDataFrame(customers_data, customers_columns)
orders_df = spark.createDataFrame(orders_data, orders_columns)



customers_df.join( orders_df, (customers_df.id == orders_df.customerId), "left").filter(col('customerId').isNull()).select('name').show()
