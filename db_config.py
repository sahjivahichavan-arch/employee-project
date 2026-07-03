import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='2512',
        database='employee_management'
    )
    return connection