# untuk connect ke database 
import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="db_day26",
        user="postgres",
        password=""
    )
    
    return conn