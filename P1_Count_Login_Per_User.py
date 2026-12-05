#Your Goal: Write the PySpark code that counts the logins per user and filters for those with a count strictly greater than 2.

data1 = [
    ("User_A", "2026-03-01"),
    ("User_B", "2026-03-01"),
    ("User_A", "2026-03-02"),
    ("User_C", "2026-03-02"),
    ("User_A", "2026-03-03"),
    ("User_B", "2026-03-03"),
    ("User_A", "2026-03-04")
]
df1 = spark.createDataFrame(data1, ["Username", "Login_Date"])


from pyspark.sql import functions as F
data1 = [
    ("User_A", "2026-03-01"),
    ("User_B", "2026-03-01"),
    ("User_A", "2026-03-02"),
    ("User_C", "2026-03-02"),
    ("User_A", "2026-03-03"),
    ("User_B", "2026-03-03"),
    ("User_A", "2026-03-04")
]
df1 = spark.createDataFrame(data1, ["Username", "Login_Date"])

Username	Login_Date
User_A	2026-03-01
User_B	2026-03-01
User_A	2026-03-02
User_C	2026-03-02
User_A	2026-03-03
User_B	2026-03-03
User_A	2026-03-04


--Method 1 
df2 = df1.groupBy("Username").count()
df2.filter(F.col("count") > 2).show()


--Method 2
df1.groupBy("Username") \
   .agg(F.count("*").alias("Login_Count")) \
   .filter(F.col("Login_Count") > 2) \
   .show()
