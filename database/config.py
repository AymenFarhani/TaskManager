from os import getenv

DB_CONFIG = {
    "user": getenv("DB_USER", "postgres"),
    "password": getenv("DB_PASS", "12345"),
    "database": getenv("DB_NAME", "task_management"),
    "host": getenv("DB_HOST", "localhost"),
    "port": int(getenv("DB_PORT", "5432")),
}

SERVER_HOST = getenv("SERVER_HOST", "localhost")
SERVER_PORT = int(getenv("SERVER_PORT", "8080"))
