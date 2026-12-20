import os
import mysql.connector as mysql

def connection_db():
    return mysql.connect(
        user=os.environ.get('DB_USER', 'root'),
        host=os.environ.get('DB_HOST', 'localhost'),
        password=os.environ['DB_PASSWORD'],
        database='agence'
    )