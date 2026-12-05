--The Scenario: Your e-commerce store is adjusting for inflation. You need to create a brand new column called New_Price where every item's price is increased by 10%.


%python
data2 = [
    ("Coffee", 5.0),
    ("Sandwich", 8.5),
    ("Pastry", 4.0)
]
df2 = spark.createDataFrame(data2, ["Item", "Current_Price"])


from pyspark.sql import functions as F
data2 = [
    ("Coffee", 5.0),
    ("Sandwich", 8.5),
    ("Pastry", 4.0)
]
df2 = spark.createDataFrame(data2, ["Item", "Current_Price"])


df2.selectExpr("Item" , "Current_Price", "round(Current_Price * 1.1,2) as double_salary").show()
#However, floating-point numbers use binary representation (IEEE 754). Some decimal values, including 1.1 and 9.35, cannot be represented exactly in binary.




