from typing import Dict, List, Optional

import requests


class HHAPIClient:
    """Клиент для работы с API hh.ru."""

    BASE_URL = "https://api.hh.ru"
    USER_AGENT = "MyApp/1.0 (bezza8418@gmail.com)"

    def __init__(self, employer_ids: List[str]):
        """
        Инициализирует клиент с указанием ID работодателей.

        Args:
            employer_ids (List[str]): Список ID компаний для поиска вакансий
        """
        self.employer_ids = employer_ids

    def _get(self, url: str, params: Optional[Dict] = None) -> Dict:
        """
        Выполняет GET-запрос к API с правильными заголовками.

        Args:
            url (str): URL для запроса
            params (Optional[Dict]): Параметры запроса

        Returns:
            Dict: Ответ API в формате JSON или пустой словарь при ошибке
        """
        headers = {"User-Agent": self.USER_AGENT}
        response = requests.get(url, headers=headers, params=params)
        if response.status_code != 200:
            print(f"⚠️ API вернул код {response.status_code} для URL: {response.url}")
            return {}
        return response.json()

    def get_employers(self) -> List[Dict]:
        """
        Получает данные о работодателях по их ID.

        Returns:
            List[Dict]: Список словарей с данными о компаниях
        """
        employers = []
        for eid in self.employer_ids:
            url = f"{self.BASE_URL}/employers/{eid}"
            data = self._get(url)
            if data:
                employers.append(data)
        return employers

    def get_vacancies(self, employer_id: str) -> List[Dict]:
        """
        Получает список вакансий для указанного работодателя.

        Args:
            employer_id (str): ID работодателя

        Returns:
            List[Dict]: Список словарей с данными о вакансиях
        """
        url = f"{self.BASE_URL}/vacancies"
        params = {"employer_id": employer_id, "per_page": 100}
        data = self._get(url, params)
        return data.get("items", [])
