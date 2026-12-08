
import psycopg2

# Connect to database
conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="2006",
    port="5432"
)

cur = conn.cursor()

# Fetch one student record
cur.execute("SELECT * FROM students")

record = cur.fetchone()

print("Fetched student record:")
print(record)

cur.close()
conn.close()

print("Database connection closed!")
