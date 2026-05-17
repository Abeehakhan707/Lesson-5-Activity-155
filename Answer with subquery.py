import pandas as pd
import sqlite3

database = "database.sqlite"
conn = sqlite3.connect(database)

print("Connected to database successfully\n")

team = pd.read_sql("SELECT * FROM Team;", conn)

print("Team Table:\n")
print(team)
print("\n")

query1 = """
SELECT *
FROM Team;
"""

result1 = pd.read_sql(query1, conn)
print("1. All Teams")
print(result1)
print("\n")

query2 = """
SELECT Team_Name
FROM Team;
"""

result2 = pd.read_sql(query2, conn)
print("2. Team Names")
print(result2)
print("\n")

query3 = """
SELECT COUNT(*) AS Total_Teams
FROM Team;
"""

result3 = pd.read_sql(query3, conn)
print("3. Total Teams")
print(result3)
print("\n")

query4 = """
SELECT Team_Name, Team_Id
FROM Team
WHERE Team_Id > (
    SELECT AVG(Team_Id)
    FROM Team
);
"""

result4 = pd.read_sql(query4, conn)
print("4. Teams with Team_Id greater than average")
print(result4)
print("\n")

query5 = """
SELECT MAX(Team_Id) AS Maximum_Team_Id
FROM Team;
"""

result5 = pd.read_sql(query5, conn)
print("5. Maximum Team_Id")
print(result5)
print("\n")

query6 = """
SELECT MIN(Team_Id) AS Minimum_Team_Id
FROM Team;
"""

result6 = pd.read_sql(query6, conn)
print("6. Minimum Team_Id")
print(result6)
print("\n")

query7 = """
SELECT *
FROM Team
ORDER BY Team_Name;
"""

result7 = pd.read_sql(query7, conn)
print("7. Teams Ordered Alphabetically")
print(result7)
print("\n")

query8 = """
SELECT *
FROM Team
WHERE Team_Id = (
    SELECT MAX(Team_Id)
    FROM Team
);
"""

result8 = pd.read_sql(query8, conn)
print("8. Team with Highest Team_Id")
print(result8)
print("\n")

query9 = """
SELECT *
FROM Team
WHERE Team_Id = (
    SELECT MIN(Team_Id)
    FROM Team
);
"""

result9 = pd.read_sql(query9, conn)
print("9. Team with Lowest Team_Id")
print(result9)
print("\n")

query10 = """
SELECT *
FROM Team
WHERE Team_Id > 5;
"""

result10 = pd.read_sql(query10, conn)
print("10. Teams with Team_Id greater than 5")
print(result10)
print("\n")

conn.close()

print("Database connection closed.")