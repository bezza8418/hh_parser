import requests
from typing import List, Dict


class HHAPIClient:
    BASE_URL = "https://api.hh.ru"

    USER_AGENT = "MyApp/1.0 (bezza8418@gmail.com)"  # Укажи свою почту

    def __init__(self, employer_ids: List[str]):
        self.employer_ids = employer_ids

    def _get(self, url: str, params: dict = None) -> Dict:
        headers = {'User-Agent': self.USER_AGENT}
        response = requests.get(url, headers=headers, params=params)

        # Логируем любые ошибки, которые не равны 200
        if response.status_code != 200:
            print(f"⚠️ API вернул код {response.status_code} для URL: {response.url}")
            return {}

        return response.json()

    def get_employers(self) -> List[Dict]:
        employers = []
        for eid in self.employer_ids:
            url = f"{self.BASE_URL}/employers/{eid}"
            data = self._get(url)
            if data:
                employers.append(data)
        return employers

    def get_vacancies(self, employer_id: str) -> List[Dict]:
        url = f"{self.BASE_URL}/vacancies"
        params = {"employer_id": employer_id, "per_page": 100}
        data = self._get(url, params)
        return data.get('items', [])