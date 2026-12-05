%python

from pyspark.sql import *

#Write a solution to find the second highest distinct salary from the Employee table. If there is no second highest salary, return null (return None in Pandas).

#The result format is in the following example.

data = [
    (1, 100),
    (2, 200),
    (3, 300),
    (4, 200),
    (5, 100),
    (6,200)
]

columns = ["id", "salary"]

employee_df = spark.createDataFrame(data, columns)

employee_df.show()


win_ordered = Window.orderBy(desc("salary"))

df_ranked = employee_df.withColumn("dense_rank", dense_rank() .over(win_ordered)).filter(col("dense_rank") == 2).select("id", "salary")

row = df_ranked.first()
second_highest_salary = row["salary"] if row else None

print(second_highest_salary)
df_ranked.show()
