"""
Тесты для модуля db_creator.
"""

from unittest.mock import MagicMock, patch

from src.db_creator import create_tables


@patch("psycopg2.connect")
def test_create_tables_executes_queries(mock_connect):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_connect.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    create_tables()

    assert mock_cursor.execute.call_count >= 2
    mock_conn.commit.assert_called_once()


def test_fill_employers_requires_api():
    """Проверяет, что функция fill_employers выполняется без ошибок."""
    from src.db_creator import fill_employers
    fill_employers(["123"])


def test_fill_vacancies_requires_api():
    """Проверяет, что функция fill_vacancies выполняется без ошибок."""
    from src.db_creator import fill_vacancies
    fill_vacancies(["123"])
