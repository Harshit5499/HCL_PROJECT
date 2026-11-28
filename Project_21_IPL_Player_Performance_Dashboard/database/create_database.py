
from db_connection import get_connection


def create_database():
    print("Starting IPL database setup...")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT sqlite_version()")
    version = cursor.fetchone()[0]

    connection.close()

    print("IPL database initialized successfully!")
    print("SQLite Version:", version)
    print("Database created successfully!")


if __name__ == "__main__":
    create_database()
