import pandas as pd
import mysql.connector

# 1. Read CSV
df = pd.read_csv("log.csv")

# 2. Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",         # replace with your MySQL username
    password="Santhoshkumar@2204",  # replace with your MySQL password
    database="log_analyzer"
)
cursor = conn.cursor()

# 3. Insert into MySQL
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO logs (timestamp, ip, service, status)
        VALUES (%s, %s, %s, %s)
    """, (row['timestamp'], row['ip'], row['service'], row['status']))

conn.commit()
cursor.close()
conn.close()

print("CSV data imported successfully into MySQL!")
