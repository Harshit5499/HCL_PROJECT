
from db_connection import get_connection


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Check SQLite version
    cursor.execute("SELECT sqlite_version()")
    version = cursor.fetchone()[0]

    connection.commit()
    connection.close()

    print("IPL database initialized successfully!")
    print("SQLite Version:", version)


if __name__ == "__main__":
    create_database()
