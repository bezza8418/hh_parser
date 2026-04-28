from typing import List, Tuple

import psycopg2

from src.config import Config


class DBManager:
    """Класс для работы с базой данных и получения аналитики по вакансиям."""

    def __init__(self) -> None:
        """Инициализирует подключение к базе данных."""
        self.conn = psycopg2.connect(
            dbname=Config.DB_NAME,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            host=Config.DB_HOST,
            port=Config.DB_PORT,
        )
        self._cur = None

    def _get_cursor(self):
        """
        Возвращает новый курсор для выполнения запросов.
        При необходимости переподключается, если соединение было закрыто.
        """
        try:
            if hasattr(self, "_cur") and self._cur:
                self._cur.close()
            if self.conn.closed:
                self.conn = psycopg2.connect(
                    dbname=Config.DB_NAME,
                    user=Config.DB_USER,
                    password=Config.DB_PASSWORD,
                    host=Config.DB_HOST,
                    port=Config.DB_PORT,
                )
            self._cur = self.conn.cursor()
            return self._cur
        except Exception as e:
            print(f"Ошибка при создании курсора: {e}")
            raise

    def close(self) -> None:
        """Закрывает курсор и соединение с базой данных."""
        if hasattr(self, "_cur") and self._cur:
            self._cur.close()
        if not self.conn.closed:
            self.conn.close()

    def get_companies_and_vacancies_count(self) -> List[Tuple[str, int]]:
        """
        Получает список всех компаний и количество вакансий у каждой компании.

        Returns:
            List[Tuple[str, int]]: Список кортежей (название компании, количество вакансий)
        """
        cur = self._get_cursor()
        cur.execute("""
            SELECT e.name, COUNT(v.vacancy_id) as vacancy_count
            FROM employers e
            LEFT JOIN vacancies v ON e.employer_id = v.employer_id
            GROUP BY e.employer_id
            ORDER BY vacancy_count DESC
        """)
        result = [(str(row[0]), int(row[1])) for row in cur.fetchall()]
        return result

    def get_all_vacancies(self) -> List[Tuple]:
        """
        Получает список всех вакансий с указанием названия компании,
        названия вакансии, зарплаты и ссылки на вакансию.

        Returns:
            List[Tuple]: Список кортежей с данными о вакансиях
        """
        cur = self._get_cursor()
        cur.execute("""
            SELECT e.name AS company_name,
                   v.name AS vacancy_name,
                   v.salary_from,
                   v.salary_to,
                   v.currency,
                   v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id
            ORDER BY v.salary_from DESC NULLS LAST
        """)
        return cur.fetchall()

    def get_avg_salary(self) -> float:
        """
        Вычисляет среднюю зарплату по всем вакансиям (среднее между from и to).

        Returns:
            float: Средняя зарплата в рублях
        """
        cur = self._get_cursor()
        cur.execute("""
            SELECT AVG((salary_from + salary_to) / 2.0)
            FROM vacancies
            WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL
        """)
        result = cur.fetchone()[0]
        return float(result) if result else 0.0

    def get_vacancies_with_higher_salary(self) -> List[Tuple]:
        """
        Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям.

        Returns:
            List[Tuple]: Список вакансий с зарплатой выше средней
        """
        avg = self.get_avg_salary()
        cur = self._get_cursor()
        cur.execute(
            """
            SELECT e.name AS company_name,
                   v.name AS vacancy_name,
                   v.salary_from,
                   v.salary_to,
                   v.currency,
                   v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id
            WHERE (v.salary_from + v.salary_to) / 2.0 > %s
            ORDER BY (v.salary_from + v.salary_to) / 2.0 DESC
        """,
            (avg,),
        )
        return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword: str) -> List[Tuple]:
        """
        Получает список всех вакансий, в названии которых содержится переданное ключевое слово.

        Args:
            keyword (str): Ключевое слово для поиска

        Returns:
            List[Tuple]: Список вакансий, содержащих ключевое слово в названии
        """
        cur = self._get_cursor()
        cur.execute(
            """
            SELECT e.name AS company_name,
                   v.name AS vacancy_name,
                   v.salary_from,
                   v.salary_to,
                   v.currency,
                   v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id
            WHERE v.name ILIKE %s
            ORDER BY v.name
        """,
            (f"%{keyword}%",),
        )
        return cur.fetchall()
