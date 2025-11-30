from typing import Any, Dict, List

import requests

from .abc_classes import APIWorker


class HeadHunterAPI(APIWorker):
    """Класс для работы с API HeadHunter"""

    def __init__(self):
        self._base_url = "https://api.hh.ru/vacancies"
        self._headers = {"User-Agent": "JobSearchApp/1.0"}
        self._connect_to_api()

    def _connect_to_api(self) -> None:
        """Подключение к API HH.ru"""
        try:
            response = requests.get(self._base_url, headers=self._headers, timeout=10)
            response.raise_for_status()
            print("Успешное подключение к API HH.ru")
        except requests.exceptions.RequestException as e:
            print(f"Ошибка подключения к API: {e}")

    def get_vacancies(self, search_query: str, area: int = 113) -> List[Dict[str, Any]]:
        """
        Получение вакансий по поисковому запросу

        Args:
            search_query: Поисковый запрос
            area: Регион (113 - Россия)

        Returns:
            Список вакансий в формате словарей
        """
        params = {
            "text": search_query,
            "area": area,
            "per_page": 100,  # Количество вакансий на странице
            "page": 0,
        }

        try:
            response = requests.get(self._base_url, params=params, headers=self._headers)
            response.raise_for_status()
            data = response.json()

            vacancies = data.get("items", [])
            print(f"Получено {len(vacancies)} вакансий по запросу '{search_query}'")
            return vacancies

        except requests.exceptions.RequestException as e:
            print(f"Ошибка при получении вакансий: {e}")
            return []
