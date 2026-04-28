"""
Тесты для модуля api_client.
"""

from unittest.mock import MagicMock, patch

from src.api_client import HHAPIClient


def test_api_client_init():
    client = HHAPIClient(["123", "456"])
    assert client.employer_ids == ["123", "456"]


@patch("requests.get")
def test_get_employers(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"id": "123", "name": "TestCompany"}
    mock_get.return_value = mock_response

    client = HHAPIClient(["123"])
    employers = client.get_employers()
    assert len(employers) == 1
    assert employers[0]["name"] == "TestCompany"


@patch("requests.get")
def test_get_employers_fails(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_get.return_value = mock_response

    client = HHAPIClient(["123"])
    employers = client.get_employers()
    assert employers == []


@patch("requests.get")
def test_get_vacancies(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"items": [{"id": "1", "name": "Vacancy"}]}
    mock_get.return_value = mock_response

    client = HHAPIClient([])
    vacancies = client.get_vacancies("123")
    assert len(vacancies) == 1
    assert vacancies[0]["name"] == "Vacancy"
