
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

# Remove all records from students table
cur.execute("TRUNCATE TABLE students RESTART IDENTITY")

conn.commit()

print("All student records deleted successfully!")
print("Table structure remains unchanged.")

cur.close()
conn.close()

print("Database connection closed!")
