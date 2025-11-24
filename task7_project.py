
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to SQLite DB
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS sales")

cursor.execute("""
CREATE TABLE sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")
data = [
    ("Laptop", 5, 50000),
    ("Laptop", 3, 52000),
    ("Mobile", 10, 15000),
    ("Mobile", 7, 16000),
    ("Tablet", 4, 25000),
    ("Tablet", 6, 24000)
]
cursor.executemany("INSERT INTO sales VALUES (?, ?, ?)", data)
conn.commit()

query = """
SELECT product,
       SUM(quantity) AS total_qty,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""

df = pd.read_sql_query(query, conn)
print(df)

plt.figure(figsize=(6,4))
plt.bar(df['product'], df['revenue'])
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Revenue by Product")
plt.tight_layout()
plt.savefig("sales_chart.png")
