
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

# Fetch students from a specific department
cur.execute(
    "SELECT * FROM students WHERE department = %s",
    ("Computer Science",)
)

records = cur.fetchall()

print("Students from Computer Science department:")

for record in records:
    print(record)

cur.close()
conn.close()

print("Database connection closed!")
