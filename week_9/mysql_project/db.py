import mysql.connector


def get_connection() -> mysql.connector:
    return mysql.connector.connect(
        host="localhost",
        port='3306',
        user="root",
        password="secret",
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


def add_solder (name, rank, unit) -> int:
    connection = get_connection()
    cursor = connection.cursor()

    sql = "INSERT INTO soldiers (name, soldier_rank, unit) VALUES (%s, %s, %s)"
    values = (name, rank, unit)
    cursor.execute(sql, values)

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return new_id


def get_all_soldier(order: str = 'asc') -> list:
    if order.lower() not in {'asc', 'desc'}:
        order = 'asc'
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(f"SELECT * FROM soldiers ORDER BY name {order.upper()}")
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def delete(s_id) -> None:
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM soldiers WHERE id = %s", (s_id,))
        connection.commit()
    finally:
        cursor.close()
        connection.close()

def get_soldier_by_id(s_id) -> dict:
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT FROM soldiers WHERE id = %s", (s_id,))
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def get_message_by_id(message_id: int) -> dict | None:
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM intel_messages WHERE id = %s", (message_id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()
    

def update_message(message_id: int, data: dict) -> bool:
    ALLOWED_COL = {
        'unit', 'classification','content',
        'source', 'created_at'
    }
    
    safe_data = {k: v for k, v in data.items() if k in ALLOWED_COL}

    if not safe_data:
        return False
    
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        set_keys = ", ".join([f"{k} = %s" for k in safe_data.keys()])
        values = list(safe_data.values())
        values.append(message_id)
        query = f"UPDATE intel_messages SET {set_keys} WHERE id = %s"

        cursor.execute(query, tuple(values)) 
        connection.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        connection.close()


def get_messages() -> list | None:
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM intel_messages")
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def delete_message_by_id(message_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("DELETE FROM intel_messages WHERE id = %s", (message_id,))
        connection.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        connection.close()


def add_message(data: dict):
    ALLOWED_COL = {
        'unit', 'classification','content',
        'source', 'created_at'
    }
    
    safe_data = {k: v for k, v in data.items() if k in ALLOWED_COL}
    
    if not safe_data:
        return None

    connection = get_connection()
    cursor = connection.cursor()

    try:
        columns = ", ".join(safe_data.keys())
        placeholders = ", ".join(["%s"] * len(safe_data))
        values = tuple(safe_data.values())
        query = f"INSERT INTO intel_messages ({columns}) VALUES ({placeholders})"

        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid
    except mysql.connector.errors.DatabaseError:
        raise TypeError("not a supported type of classification")
    finally:
        cursor.close()
        connection.close()
    

def get_messages_by_unit(unit: str) -> list:
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM intel_messages WHERE unit = %s", (unit,))
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def sort_by_classification(level):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM intel_messages WHERE classification = %s", (level, ))
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def get_soldiers_by_rank (rank: str) -> list:
    with get_connection() as connection:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM soldiers WHERE soldier_rank = %s", (rank, ))
            return cursor.fetchall()
