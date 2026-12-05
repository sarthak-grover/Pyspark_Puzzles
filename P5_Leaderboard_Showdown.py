#You are building the leaderboard for a gaming app. You have a list of players and their high scores. 
#You need to display the top 3 players with the highest scores at the very top of the DataFrame.


%python
from pyspark.sql.functions import col


data5 = [
    ("PixelKnight", 4500),
    ("ShadowNinja", 9100),
    ("SpeedRunner", 3200),
    ("DoomSlayer", 9800),
    ("StarLord", 6100)
]
df5 = spark.createDataFrame(data5, ["Player", "Score"])

data5 = [
    ("PixelKnight", 4500),
    ("ShadowNinja", 9100),
    ("SpeedRunner", 3200),
    ("DoomSlayer", 9800),
    ("StarLord", 6100)
]
df5 = spark.createDataFrame(data5, ["Player", "Score"])


df5.orderBy(col("Score").desc()).limit(3).show()



