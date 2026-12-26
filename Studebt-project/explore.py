import sqlite3
import pandas as pd

df = pd.read_csv("student-por.csv", sep=";")

conn = sqlite3.connect("students.db")
df.to_sql("students", conn, if_exists="replace", index=False)

queries = {
    "Overall average": """
        SELECT COUNT(*) AS students, ROUND(AVG(G3), 2) AS avg_marks
        FROM students
    """,
    "Study time vs marks": """
        SELECT studytime, COUNT(*) AS students, ROUND(AVG(G3), 2) AS avg_marks
        FROM students GROUP BY studytime ORDER BY studytime
    """,
    "Past failures vs marks": """
        SELECT failures, COUNT(*) AS students, ROUND(AVG(G3), 2) AS avg_marks
        FROM students GROUP BY failures ORDER BY failures
    """,
    "Internet access vs marks": """
        SELECT internet, COUNT(*) AS students, ROUND(AVG(G3), 2) AS avg_marks
        FROM students GROUP BY internet
    """
}

for title, query in queries.items():
    print("\n---", title, "---")
    print(pd.read_sql(query, conn))

conn.close()