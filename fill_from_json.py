"""
Скрипт для заполнения базы данных тестовыми данными из JSON-файла.
Запускается один раз для первичного наполнения БД.
"""

from src.db_creator import create_tables
from src.mock_data import get_mock_employers, load_vacancies_from_json
import psycopg2
from src.config import Config


def fill_employers_from_mock():
    """Заполняет таблицу employers данными из JSON-файла."""
    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT
    )
    cur = conn.cursor()
    employers = get_mock_employers()
    for emp in employers:
        cur.execute("""
            INSERT INTO employers (employer_id, name, url, open_vacancies)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (employer_id) DO NOTHING
        """, (emp['employer_id'], emp['name'], emp['url'], emp['open_vacancies']))
    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ Добавлено {len(employers)} работодателей")


def fill_vacancies_from_mock():
    """Заполняет таблицу vacancies данными из JSON-файла."""
    conn = psycopg2.connect(
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT
    )
    cur = conn.cursor()
    vacancies = load_vacancies_from_json()
    count = 0
    for v in vacancies:
        salary = v.get('salary')
        salary_from = salary.get('from') if salary else None
        salary_to = salary.get('to') if salary else None
        currency = salary.get('currency') if salary else None
        employer_id = int(v.get('employer', {}).get('id', 0))
        if employer_id == 0:
            continue
        cur.execute("""
            INSERT INTO vacancies (vacancy_id, employer_id, name, salary_from, salary_to, currency, url)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (vacancy_id) DO NOTHING
        """, (int(v['id']), employer_id, v['name'], salary_from, salary_to, currency, v.get('alternate_url')))
        count += 1
    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ Добавлено {count} вакансий")


if __name__ == "__main__":
    create_tables()
    fill_employers_from_mock()
    fill_vacancies_from_mock()
