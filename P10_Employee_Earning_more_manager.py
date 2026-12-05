%python

data = [
    (1, "Joe", 70000, 3),
    (2, "Henry", 80000, 4),
    (3, "Sam", 60000, None),
    (4, "Max", 90000, None)
]

columns = ["id", "name", "salary", "managerId"]

employee_df = spark.createDataFrame(data, columns)

employee_df.show()

employee_df.join( employee_df, (df1.column1 == df2.column1), "inner" )

employee_df.join(
    department_df,
    (employee_df.dept_id == department_df.dept_id) |
    (employee_df.location == department_df.location),
    "inner"
).show()

