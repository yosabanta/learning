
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

# Insert student records
cur.execute("""
INSERT INTO students (name, age, department)
VALUES
('Rahul', 20, 'Computer Science'),
('Amit', 21, 'Mechanical'),
('Priya', 19, 'Electronics')
""")

conn.commit()

print("Student records inserted successfully!")

cur.close()
conn.close()

print("Database connection closed!")
