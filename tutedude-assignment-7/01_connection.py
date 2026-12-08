
import psycopg2

# Connect to PostgreSQL database
conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="2006",
    port="5432"
)

print("Connected to PostgreSQL successfully!")

# Close the connection
conn.close()

print("Connection closed successfully!")
