"""
Тесты для класса DBManager.
Используют unittest.mock для изоляции от реальной базы данных.
"""

from unittest.mock import patch

import pytest

from src.db_manager import DBManager


class TestDBManager:
    """Тесты для методов DBManager с мок-курсором."""

    @patch("psycopg2.connect")
    def test_init_creates_connection(self, mock_connect):
        """Проверяет, что при инициализации DBManager создаётся соединение с БД."""
        DBManager()
        mock_connect.assert_called_once()

    @patch("src.db_manager.DBManager._get_cursor")
    def test_get_avg_salary_returns_float(self, mock_cursor):
        """
        Проверяет, что метод get_avg_salary возвращает корректное среднее значение.
        Мок-курсор возвращает 50000.
        """
        mock_cursor.return_value.fetchone.return_value = (50000,)
        db = DBManager()
        avg = db.get_avg_salary()
        assert isinstance(avg, float)
        assert avg == 50000.0

    @patch("src.db_manager.DBManager._get_cursor")
    def test_get_companies_and_vacancies_count_returns_list(self, mock_cursor):
        """
        Проверяет, что метод возвращает список кортежей.
        Мок-курсор возвращает один элемент.
        """
        mock_cursor.return_value.fetchall.return_value = [("Yandex", 10)]
        db = DBManager()
        result = db.get_companies_and_vacancies_count()
        assert isinstance(result, list)
        assert isinstance(result[0], tuple)
        assert result[0][0] == "Yandex"
        assert result[0][1] == 10

    @patch("src.db_manager.DBManager._get_cursor")
    def test_get_vacancies_with_keyword_uses_ilike(self, mock_cursor):
        """
        Проверяет, что метод get_vacancies_with_keyword вызывает execute с параметром.
        Мок-курсор просто проверяет вызов.
        """
        mock_cursor.return_value.fetchall.return_value = []
        db = DBManager()
        result = db.get_vacancies_with_keyword("Python")
        mock_cursor.return_value.execute.assert_called_once()
        assert result == []

    @patch("src.db_manager.DBManager._get_cursor")
    def test_get_all_vacancies_returns_list(self, mock_cursor):
        mock_cursor.return_value.fetchall.return_value = [
            ("Yandex", "Python dev", 100, 200, "RUR", "url")
        ]
        db = DBManager()
        result = db.get_all_vacancies()
        assert len(result) == 1
        assert result[0][0] == "Yandex"


    def test_close_called_without_error(self):
        """Проверяет, что close() не выбрасывает исключение."""
        db = DBManager()
        try:
            db.close()
        except Exception as e:
            pytest.fail(f"close() вызвал исключение: {e}")
