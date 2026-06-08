import mysql.connector
import os


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "0"),
        port=int(os.getenv("DB_PORT", 13779)),
        user=os.getenv("DB_USER", "0"),
        password=os.getenv("DB_PASSWORD", "0"),
        database=os.getenv("DB_NAME", ""),
    )
