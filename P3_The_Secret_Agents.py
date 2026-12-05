%python


data3 = [
    ("Alice", "Security"),
    ("Bob", "HR"),
    ("Alice", "Security"),  # Duplicate!
    ("Charlie", "Security"),
    ("Bob", "HR")           # Duplicate!
]
df3 = spark.createDataFrame(data3, ["Name", "Department"])

df3.show()
--Method 1
df3.filter(df3.Department == 'Security').select("Name").distinct().show()

#df.select("department").distinct().show()
--Method 2
df3.filter("Department = 'Security'").dropDuplicates(["Name"]).select("Name").show()

df3.filter("Department = 'Security'") \
   .dropDuplicates(["Name"]) \
   .select("Name") \
   .show()
