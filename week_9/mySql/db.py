import mysql.connector


def get_connection() -> mysql.connector:
    return mysql.connector.connect(
        host="localhost",
        port='3306',
        user="root",
        password="root",
        database="soldiers_db"
    )


def get_schema() -> list:
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("DESCRIBE soldiers")
    rows = cursor.fetchall()
    cursor.close()
    connection.close()

    return rows
