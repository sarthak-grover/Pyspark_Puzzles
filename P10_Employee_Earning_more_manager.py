%python
data = [
    (1, "Joe", 70000, 3),
    (2, "Henry", 80000, 4),
    (3, "Sam", 60000, None),
    (4, "Max", 90000, None)
]

columns = ["id", "name", "salary", "managerId"]

employee_df = spark.createDataFrame(data, columns)

emp = employee_df.alias("emp")
mgr = employee_df.alias("mgr")

new = emp.join( mgr, (emp.managerid == mgr.id), "inner" ).filter(col("emp.salary") > col("mgr.salary")).select("emp.name")

new.show()
