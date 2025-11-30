import re
from typing import Any, Dict, List


class Vacancy:
    """Класс для представления вакансии"""

    __slots__ = [
        "_name",
        "_url",
        "_salary",
        "_description",
        "_requirements",
        "_company",
    ]

    def __init__(
        self,
        name: str,
        url: str,
        salary: Dict[str, Any],
        description: str,
        requirements: str,
        company: str,
    ):
        self._name = self._validate_name(name)
        self._url = self._validate_url(url)
        self._salary = self._validate_salary(salary)
        self._description = self._validate_text(description)
        self._requirements = self._validate_text(requirements)
        self._company = self._validate_text(company)

    def _validate_name(self, name: str) -> str:
        """Валидация названия вакансии"""
        if not name or not isinstance(name, str):
            return "Название не указано"
        return name.strip()

    def _validate_url(self, url: str) -> str:
        """Валидация URL вакансии"""
        if not url or not isinstance(url, str):
            return "URL не указан"
        return url.strip()

    def _validate_salary(self, salary: Dict[str, Any]) -> Dict[str, Any]:
        """Валидация зарплаты"""
        if not salary or not isinstance(salary, dict):
            return {"from": 0, "to": 0, "currency": "RUR"}

        salary_from = salary.get("from") or 0
        salary_to = salary.get("to") or 0
        currency = salary.get("currency", "RUR")

        return {
            "from": salary_from if salary_from else 0,
            "to": salary_to if salary_to else 0,
            "currency": currency,
        }

    def _validate_text(self, text: str) -> str:
        """Валидация текстовых полей"""
        if not text or not isinstance(text, str):
            return "Не указано"

        # Очистка HTML-тегов
        clean_text = re.sub("<[^<]+?>", "", text)
        return clean_text.strip()[:500]  # Ограничение длины

    @property
    def name(self) -> str:
        return self._name

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary(self) -> Dict[str, Any]:
        return self._salary

    @property
    def description(self) -> str:
        return self._description

    @property
    def requirements(self) -> str:
        return self._requirements

    @property
    def company(self) -> str:
        return self._company

    def get_salary_display(self) -> str:
        """Получение зарплаты в читаемом формате"""
        salary_from = self._salary.get("from", 0)
        salary_to = self._salary.get("to", 0)
        currency = self._salary.get("currency", "RUR")

        if salary_from == 0 and salary_to == 0:
            return "Зарплата не указана"
        elif salary_from == 0:
            return f"до {salary_to} {currency}"
        elif salary_to == 0:
            return f"от {salary_from} {currency}"
        else:
            return f"{salary_from} - {salary_to} {currency}"

    def get_average_salary(self) -> int:
        """Получение средней зарплаты"""
        salary_from = self._salary.get("from", 0)
        salary_to = self._salary.get("to", 0)

        if salary_from and salary_to:
            return (salary_from + salary_to) // 2
        elif salary_from:
            return salary_from
        elif salary_to:
            return salary_to
        else:
            return 0

    # Методы сравнения по зарплате
    def __lt__(self, other: "Vacancy") -> bool:
        return self.get_average_salary() < other.get_average_salary()

    def __le__(self, other: "Vacancy") -> bool:
        return self.get_average_salary() <= other.get_average_salary()

    def __gt__(self, other: "Vacancy") -> bool:
        return self.get_average_salary() > other.get_average_salary()

    def __ge__(self, other: "Vacancy") -> bool:
        return self.get_average_salary() >= other.get_average_salary()

    def __eq__(self, other: "Vacancy") -> bool:
        return self.get_average_salary() == other.get_average_salary()

    def __str__(self) -> str:
        return (
            f"Вакансия: {self._name}\n"
            f"Компания: {self._company}\n"
            f"Зарплата: {self.get_salary_display()}\n"
            f"Описание: {self._description[:100]}...\n"
            f"URL: {self._url}\n"
        )

    def to_dict(self) -> Dict[str, Any]:
        """Преобразование вакансии в словарь"""
        return {
            "name": self._name,
            "url": self._url,
            "salary": self._salary,
            "description": self._description,
            "requirements": self._requirements,
            "company": self._company,
        }

    @classmethod
    def cast_to_object_list(cls, vacancies_data: List[Dict[str, Any]]) -> List["Vacancy"]:
        """Преобразование данных API в список объектов Vacancy"""
        vacancies = []
        for vacancy_data in vacancies_data:
            try:
                vacancy = cls(
                    name=vacancy_data.get("name", ""),
                    url=vacancy_data.get("alternate_url", ""),
                    salary=vacancy_data.get("salary", {}),
                    description=vacancy_data.get("snippet", {}).get("responsibility", ""),
                    requirements=vacancy_data.get("snippet", {}).get("requirement", ""),
                    company=vacancy_data.get("employer", {}).get("name", ""),
                )
                vacancies.append(vacancy)
            except Exception as e:
                print(f"Ошибка при создании вакансии: {e}")
                continue

        return vacancies
