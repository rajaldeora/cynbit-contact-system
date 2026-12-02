import os
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=4000,
        ssl_disabled=False
    )

def save_inquiry(name, email, phone, description):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO inquiries
    (name, email, phone, project_description)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, email, phone, description)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()
def delete_inquiry(inquiry_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM inquiries WHERE id = %s"
    cursor.execute(query, (inquiry_id,))

    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted

def get_all_inquiries():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM inquiries ORDER BY id DESC")
    inquiries = cursor.fetchall()

    cursor.close()
    connection.close()

    return inquiries
