
import psycopg2

# Take user input
name = input("Enter student name: ")
age = int(input("Enter student age: "))
department = input("Enter department: ")

# Connect to database
conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="2006",
    port="5432"
)

cur = conn.cursor()

# Insert data using parameterized query
cur.execute(
    "INSERT INTO students (name, age, department) VALUES (%s, %s, %s)",
    (name, age, department)
)

conn.commit()

print("Student record inserted successfully!")

cur.close()
conn.close()

print("Database connection closed!")
