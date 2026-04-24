
import psycopg2
def connection():
    conn = psycopg2.connect(
        host='localhost',
        database='students',
        user='postgres',
        password='salimboy'
    )
    return conn
