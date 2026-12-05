https://leetcode.com/problems/combine-two-tables/description/

%python

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| personId    | int     |
| lastName    | varchar |
| firstName   | varchar |
+-------------+---------+
personId is the primary key (column with unique values) for this table.
This table contains information about the ID of some persons and their first and last names.
 
Table: Address
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| addressId   | int     |
| personId    | int     |
| city        | varchar |
| state       | varchar |
+-------------+---------+
addressId is the primary key (column with unique values) for this table.
Each row of this table contains information about the city and state of one person with ID = PersonId.
 
Write a solution to report the first name, last name, city, and state of each person in the Person table. If the address of a personId is not present in the Address table, report null instead.
Return the result table in any order.
The result format is in the following example.




from pyspark.sql.functions import col

# Person DataFrame
person_data = [
    (1, "Wang", "Allen"),
    (2, "Alice", "Bob")
]

person_columns = ["personId", "lastName", "firstName"]

person_df = spark.createDataFrame(person_data, person_columns)

# Address DataFrame
address_data = [
    (1, 2, "New York City", "New York"),
    (2, 3, "Leetcode", "California")
]

address_columns = ["addressId", "personId", "city", "state"]

address_df = spark.createDataFrame(address_data, address_columns)


from pyspark.sql.functions import col

df_left = person_df.join(
    address_df,
    person_df.personId == address_df.personId,
    "left"
).select(
    person_df.firstName,
    person_df.lastName,
    address_df.city,
    address_df.state,
    person_df.personId
)

df_left.show()
