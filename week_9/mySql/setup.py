import mysql.connector
from mysql.connector import Error
import time

time.sleep(2)

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3307,
        user='root',
        password='root',
        charset='utf8mb4'
    )

    if connection.is_connected():
        cursor = connection.cursor()

        cursor.execute("CREATE DATABASE IF NOT EXISTS soldiers_db")
        
        cursor.execute("USE soldiers_db")

        create_table_sql = """
        CREATE TABLE IF NOT EXISTS soldiers (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(100) NOT NULL,
            soldiers_rank VARCHAR(50),
            unit VARCHAR(100),
            active BOOLEAN DEFAULT TRUE
        )
        """

        cursor.execute(create_table_sql)
        connection.commit()
        print("Database 'soldiers_db' and Table 'soldiers' created successfully.")

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print("MySQL connection is closed.")