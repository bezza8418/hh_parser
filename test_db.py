import psycopg2
from src.config import Config

try:
    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT
    )
    print("✅ Подключение к БД успешно!")
    conn.close()
except Exception as e:
    print(f"❌ Ошибка: {e}")
