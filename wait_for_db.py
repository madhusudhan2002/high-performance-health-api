import time
import psycopg2

def wait_for_db():
    while True:
        try:
            conn = psycopg2.connect(
                host="db",
                database="health_db",
                user="user",
                password="password"
            )
            conn.close()
            print("✅ Database is ready!")
            break
        except psycopg2.OperationalError:
            print("⏳ Waiting for database...")
            time.sleep(2)