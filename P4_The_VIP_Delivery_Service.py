The Scenario: You run a delivery business. You need to create a new column called Shipping_Status. 
If a customer's Distance is greater than 50, their status is "Express". Otherwise, their status is "Standard".



data4 = [
    ("Package_A", 12),
    ("Package_B", 85),
    ("Package_C", 50),
    ("Package_D", 65)
]
df4 = spark.createDataFrame(data4, ["Package_ID", "Distance"])

df.select( "Package_ID", "Distance", when(col("Distance") > 50, "Express") 
          
          .otherwise("Standard") .alias("Shipping_Status") 
          ).show()
