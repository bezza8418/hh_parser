import psycopg2

from src.api_client import HHAPIClient
from src.config import Config


def create_database():
    """
    Создаёт базу данных hh_parser, если она не существует.
    Подключается к стандартной базе postgres.
    """
    # Подключаемся к служебной базе postgres
    conn = psycopg2.connect(
        dbname="postgres",
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
    )
    conn.autocommit = True  # нужно для создания БД
    cur = conn.cursor()

    # Проверяем, существует ли база
    cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (Config.DB_NAME,))
    exists = cur.fetchone()

    if not exists:
        cur.execute(f"CREATE DATABASE {Config.DB_NAME}")
        print(f"✅ База данных '{Config.DB_NAME}' создана")
    else:
        print(f"ℹ️ База данных '{Config.DB_NAME}' уже существует")

    cur.close()
    conn.close()


def create_tables():
    """Создаёт таблицы employers и vacancies, если они не существуют."""
    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS employers (
            employer_id INTEGER PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            url TEXT,
            open_vacancies INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            vacancy_id INTEGER PRIMARY KEY,
            employer_id INTEGER REFERENCES employers(employer_id),
            name VARCHAR(255) NOT NULL,
            salary_from INTEGER,
            salary_to INTEGER,
            currency VARCHAR(10),
            url TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


def fill_employers(employer_ids):
    """
    Заполняет таблицу employers данными из API.

    Args:
        employer_ids (List[str]): Список ID работодателей
    """
    client = HHAPIClient(employer_ids)
    employers_data = client.get_employers()

    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
    )
    cur = conn.cursor()

    for emp in employers_data:
        cur.execute(
            """
            INSERT INTO employers (employer_id, name, url, open_vacancies)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (employer_id) DO NOTHING
        """,
            (
                emp["id"],
                emp["name"],
                emp.get("alternate_url"),
                emp.get("open_vacancies"),
            ),
        )

    conn.commit()
    cur.close()
    conn.close()


def fill_vacancies(employer_ids):
    """
    Заполняет таблицу vacancies данными из API.

    Args:
        employer_ids (List[str]): Список ID работодателей
    """
    client = HHAPIClient(employer_ids)
    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
    )
    cur = conn.cursor()

    for eid in employer_ids:
        vacancies = client.get_vacancies(eid)
        for v in vacancies:
            salary = v.get("salary")
            salary_from = salary.get("from") if salary else None
            salary_to = salary.get("to") if salary else None
            currency = salary.get("currency") if salary else None

            cur.execute(
                """
                INSERT INTO vacancies (vacancy_id, employer_id, name, salary_from, salary_to, currency, url)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (vacancy_id) DO NOTHING
            """,
                (
                    v["id"],
                    eid,
                    v["name"],
                    salary_from,
                    salary_to,
                    currency,
                    v.get("alternate_url"),
                ),
            )

    conn.commit()
    cur.close()
    conn.close()
