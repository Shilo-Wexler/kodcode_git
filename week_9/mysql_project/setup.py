import mysql.connector
from mysql.connector import Error
import time


time.sleep(2)

def create_db () -> None:
    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(
            host="localhost",
            port="3306",
            user="root",
            password="secret",
            charset="utf8mb4"
        )

        if not connection.is_connected():
            print ("somthing went wrong")
            return
        
        cursor = connection.cursor()

        cursor.execute("CREATE DATABASE IF NOT EXISTS soldiers_db")
        cursor.execute("USE soldiers_db")

        soldier_table_sql = """
        CREATE TABLE IF NOT EXISTS soldiers (
            id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(100)   NOT NULL,
            soldier_rank VARCHAR(50),
            unit VARCHAR(100),
            active BOOLEAN DEFAULT TRUE
        ) 
        """

        intel_table_sql = """
            CREATE TABLE IF NOT EXISTS intel_messages (
            id INT PRIMARY KEY AUTO_INCREMENT,
            unit VARCHAR(100) NOT NULL,
            classification ENUM ('unclassified', 'confidential', 'secret', 'top_secret'), 
            content TEXT NOT NULL,
            source VARCHAR(100),
            created_at DATETIME DEFAULT NOW()
            )
        """

        cursor.execute(soldier_table_sql)
        cursor.execute(intel_table_sql)
        connection.commit()

    except Error as e:
        print (e)

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
