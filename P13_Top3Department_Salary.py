%python

from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.window import *


employee_data = [
    (1, "Joe", 70000, 1),
    (2, "Jim", 90000, 1),
    (3, "Henry", 80000, 2),
    (4, "Sam", 60000, 2),
    (5, "Max", 90000, 1)
]

department_data = [
    (1, "IT"),
    (2, "Sales")
]

employee_columns = ["id", "name", "salary", "departmentId"]
department_columns = ["id", "name"]

employee_df = spark.createDataFrame(employee_data, employee_columns)
department_df = spark.createDataFrame(department_data, department_columns)

employee_df.show()
department_df.show()

emp = employee_df.alias("emp")
mgr = employee_df.alias("mgr")




win_ordered = Window.partitionBy('departmentId').orderBy(desc("salary"))


d = employee_df.join( department_df, (employee_df.departmentId == department_df.id), "inner" ).withColumn("rnk", row_number().over(win_ordered)).filter(col('rnk').isin(1,2,3))

d.show()


