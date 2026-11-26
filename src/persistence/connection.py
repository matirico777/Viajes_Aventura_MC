import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

def connect():
    engine = os.getenv("DB_ENGINE", "sqlite")
    if engine == "mysql":
        import mysql.connector
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )
    elif engine == "sqlite":
        connection = sqlite3.connect(os.getenv("SQLITE_PATH", "travel.db"))
    else:
        raise ValueError("Motor de base de datos inválido")
    return connection, engine

def initialize(connection, engine):
    path = Path(__file__).resolve().parents[2] / "sql" / f"{engine}.sql"
    cursor = connection.cursor()
    try:
        cursor.execute(path.read_text(encoding="utf-8"))
        connection.commit()
    finally:
        cursor.close()
