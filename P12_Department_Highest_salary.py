%python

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
