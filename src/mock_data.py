import json
from pathlib import Path
from typing import Dict, List


def load_vacancies_from_json(file_path: str = "hh_vacancies_sample.json") -> List[Dict]:
    """
    Загружает тестовые вакансии из JSON-файла.

    Args:
        file_path (str): Путь к файлу с данными

    Returns:
        List[Dict]: Список словарей с данными о вакансиях
    """
    base_dir = Path(__file__).parent.parent
    json_path = base_dir / file_path
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("items", [])


def get_mock_employers() -> List[Dict]:
    """
    Извлекает уникальных работодателей из тестовых вакансий.

    Returns:
        List[Dict]: Список словарей с данными о работодателях
    """
    vacancies = load_vacancies_from_json()
    employers_dict = {}
    for vac in vacancies:
        emp = vac.get("employer", {})
        emp_id = emp.get("id")
        if emp_id and emp_id not in employers_dict:
            employers_dict[emp_id] = {
                "employer_id": int(emp_id),
                "name": emp.get("name", ""),
                "url": emp.get("alternate_url", ""),
                "open_vacancies": 0,
            }
    return list(employers_dict.values())
