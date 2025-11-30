from abc import ABC, abstractmethod
from typing import Any, Dict, List


class APIWorker(ABC):
    """Абстрактный класс для работы с API сервисов вакансий"""

    @abstractmethod
    def _connect_to_api(self) -> None:
        """Подключение к API"""
        pass

    @abstractmethod
    def get_vacancies(self, search_query: str) -> List[Dict[str, Any]]:
        """Получение вакансий по поисковому запросу"""
        pass


class FileWorker(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def add_vacancy(self, vacancy) -> None:  # Убрали аннотацию 'Vacancy'
        """Добавление вакансии в файл"""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Получение вакансий из файла по критериям"""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy) -> None:  # Убрали аннотацию 'Vacancy'
        """Удаление вакансии из файла"""
        pass
