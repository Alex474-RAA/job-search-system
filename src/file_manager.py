import json
import os
from typing import Any, Dict, List

from .abc_classes import FileWorker
from .vacancy import Vacancy


class JSONSaver(FileWorker):
    """Класс для работы с JSON-файлами"""

    def __init__(self, filename: str = "data/vacancies.json"):
        self._filename = filename
        self._ensure_directory_exists()

    def _ensure_directory_exists(self) -> None:
        """Создание директории, если она не существует"""
        directory = os.path.dirname(self._filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def _read_vacancies(self) -> List[Dict[str, Any]]:
        """Чтение вакансий из файла"""
        try:
            if os.path.exists(self._filename):
                with open(self._filename, "r", encoding="utf-8") as file:
                    return json.load(file)
            return []
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """Запись вакансий в файл"""
        try:
            with open(self._filename, "w", encoding="utf-8") as file:
                json.dump(vacancies, file, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Ошибка при записи в файл: {e}")

    def _is_duplicate(self, new_vacancy: Vacancy, existing_vacancies: List[Dict[str, Any]]) -> bool:
        """Проверка на дубликат вакансии"""
        new_dict = new_vacancy.to_dict()
        for existing in existing_vacancies:
            if (
                existing["name"] == new_dict["name"]
                and existing["company"] == new_dict["company"]
                and existing["url"] == new_dict["url"]
            ):
                return True
        return False

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавление вакансии в файл"""
        vacancies = self._read_vacancies()

        if not self._is_duplicate(vacancy, vacancies):
            vacancies.append(vacancy.to_dict())
            self._write_vacancies(vacancies)
            print(f"Вакансия '{vacancy.name}' добавлена в файл")
        else:
            print(f"Вакансия '{vacancy.name}' уже существует в файле")

    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Получение вакансий из файла по критериям"""
        vacancies = self._read_vacancies()

        if not criteria:
            return vacancies

        filtered_vacancies = []
        for vacancy in vacancies:
            matches = True

            # Фильтрация по ключевым словам в описании
            if "keywords" in criteria:
                keywords = criteria["keywords"]
                text_to_search = (f"{vacancy['description']} {vacancy['requirements']} " f"{vacancy['name']}").lower()
                if not any(keyword.lower() in text_to_search for keyword in keywords):
                    matches = False

            # Фильтрация по зарплате
            if "salary_range" in criteria and matches:
                salary_from = vacancy["salary"].get("from", 0) or 0
                salary_to = vacancy["salary"].get("to", 0) or 0
                min_salary, max_salary = criteria["salary_range"]

                # Берем максимальную возможную зарплату из вакансии
                vacancy_max_salary = max(salary_from, salary_to)

                if max_salary == 0:  # Только минимальная граница
                    if vacancy_max_salary < min_salary:
                        matches = False
                else:  # Диапазон
                    if not (min_salary <= vacancy_max_salary <= max_salary):
                        matches = False

            if matches:
                filtered_vacancies.append(vacancy)

        return filtered_vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаление вакансии из файла"""
        vacancies = self._read_vacancies()

        vacancy_dict = vacancy.to_dict()
        initial_count = len(vacancies)

        vacancies = [
            v
            for v in vacancies
            if not (
                v["name"] == vacancy_dict["name"]
                and v["company"] == vacancy_dict["company"]
                and v["url"] == vacancy_dict["url"]
            )
        ]

        if len(vacancies) < initial_count:
            self._write_vacancies(vacancies)
            print(f"Вакансия '{vacancy.name}' удалена из файла")
        else:
            print(f"Вакансия '{vacancy.name}' не найдена в файле")
