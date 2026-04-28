"""
Тесты для модуля mock_data.
Проверяют загрузку данных из JSON-файла и извлечение работодателей.
"""


from src.mock_data import get_mock_employers, load_vacancies_from_json


class TestMockData:
    """Тесты для работы с тестовыми данными."""

    def test_load_vacancies_from_json(self):
        """
        Проверяет, что функция load_vacancies_from_json загружает список вакансий.
        Ожидается: непустой список, первая вакансия содержит поле 'id'.
        """
        vacancies = load_vacancies_from_json()
        assert isinstance(vacancies, list)
        assert len(vacancies) > 0
        assert "id" in vacancies[0]

    def test_get_mock_employers(self):
        """
        Проверяет, что функция get_mock_employers возвращает список уникальных работодателей.
        Ожидается: непустой список, каждый элемент содержит employer_id и name.
        """
        employers = get_mock_employers()
        assert isinstance(employers, list)
        assert len(employers) > 0
        assert "employer_id" in employers[0]
        assert "name" in employers[0]
