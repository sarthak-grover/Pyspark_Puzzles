%python

https://leetcode.com/problems/consecutive-numbers/


from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.window import Window

data = [
    (1, "1"),
    (2, "1"),
    (3, "1"),
    (4, "2"),
    (5, "1"),
    (6, "2"),
    (7, "2")
]

columns = ["id", "num"]


win_lag = Window.orderBy("id")

logs_df = spark.createDataFrame(data, columns)
logs_df.display()

result = (
    logs_df
    .withColumn("next_num", lag("num", 1).over(win_lag))
    .withColumn("next_next_num", lag("num", 2).over(win_lag))
    .filter(
        (col("num") == col("next_num")) &
        (col("num") == col("next_next_num"))
    )
    .select(col("num").alias("ConsecutiveNums"))
    .distinct()
)

result.show()
