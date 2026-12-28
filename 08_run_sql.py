
import sqlite3
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("orders_cleaned.csv")

# Create database connection
conn = sqlite3.connect("delivery_sla.db")

# Create SQL table
df.to_sql("orders", conn, if_exists="replace", index=False)

# Read SQL file
with open("08_sql_analysis.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Remove SQL comments
clean_lines = []

for line in sql_script.splitlines():
    if not line.strip().startswith("--"):
        clean_lines.append(line)

clean_sql = "\n".join(clean_lines)

# Split SQL queries
queries = [
    q.strip()
    for q in clean_sql.split(";")
    if q.strip()
]

print("Total SQL Queries:", len(queries))

# Execute queries
for i, query in enumerate(queries, start=1):

    print(f"\n===== SQL ANALYSIS {i} =====")

    result = pd.read_sql_query(query, conn)

    print(result.to_string(index=False))

conn.close()

print("\nSQL Analysis completed successfully!")