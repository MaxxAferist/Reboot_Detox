import psycopg2
import config


connection = psycopg2.connect(
    host=config.DB_HOST,
    port=config.DB_PORT,
    database=config.DB_NAME,
    user=config.DB_USER,
    password=config.DB_PASSWORD
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM users")
print("users:")
for row in cursor.fetchall():
    print(row)
cursor.close()

connection.commit()
connection.close()