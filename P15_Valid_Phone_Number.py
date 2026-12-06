%python

from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

data = [
    (1, "987-123-4567"),
    (2, "123 456 7890"),
    (3, "(123) 456-7890"),
    (4, "(123)456-7890"),
    (5, "123-456-78901"),
    (6, "123-45a-7890"),
    (7, "(555) 019-2834"),
]


# Read the file
#data = spark.read.text("file.txt")

# Regex to validate phone numbers
pattern = r"^(\([0-9]{3}\) [0-9]{3}-[0-9]{4}|[0-9]{3}-[0-9]{3}-[0-9]{4})$"

# Filter valid phone numbers
result = df.filter(col("value").rlike(pattern))

# Display output
result.show(truncate=False)



|---|---|
| ^ | Start of the line |
| \( | Opening parenthesis ( |
| [0-9]{3} | Exactly 3 digits |
| \) | Closing parenthesis ) |
|   | One space |
| [0-9]{3} | Exactly 3 digits |
| - | Hyphen |
| [0-9]{4} | Exactly 4 digits |
| | | OR condition |
| $ | End of the line |
