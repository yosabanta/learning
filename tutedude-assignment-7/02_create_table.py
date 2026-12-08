
import psycopg2

# Connect to database
conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password= "2006",
    port="5432"
)

cur = conn.cursor()

# Create students table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    department VARCHAR(100)
)
""")

conn.commit()

print("Students table created successfully!")

# Close cursor and connection
cur.close()
conn.close()

print("Database connection closed!")
