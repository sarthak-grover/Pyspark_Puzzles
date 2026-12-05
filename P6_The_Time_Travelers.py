from datetime import date

data6 = [
    ("User_1", date(2026, 6, 1)),
    ("User_2", date(2026, 6, 5)),
    ("User_3", date(2026, 6, 12))
]
df6 = spark.createDataFrame(data6, ["User_ID", "Trial_Start"])

df6.withColumn("Email_Date" , F.date_add(F.col("Trial_Start"),7)).show()
