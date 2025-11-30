import pytest

from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
from src.vacancy import Vacancy


class TestUtils:
    def setup_method(self):
        self.vacancies = [
            Vacancy(
                name="Python Developer",
                url="https://hh.ru/vacancy/1",
                salary={"from": 100000, "to": 150000},
                description="Разработка на Python и Django",
                requirements="Опыт работы с Python 3+ года",
                company="Tech Company",
            ),
            Vacancy(
                name="Java Developer",
                url="https://hh.ru/vacancy/2",
                salary={"from": 90000, "to": 120000},
                description="Разработка на Java и Spring Boot",
                requirements="Знание Java, Spring Framework",
                company="Another Company",
            ),
            Vacancy(
                name="Frontend Developer",
                url="https://hh.ru/vacancy/3",
                salary={"from": 80000, "to": 110000},
                description="Разработка на React и TypeScript",
                requirements="Опыт с React, JavaScript",
                company="Web Company",
            ),
        ]

    def test_filter_vacancies_with_keywords(self):
        filtered = filter_vacancies(self.vacancies, ["Python"])
        assert len(filtered) == 1
        assert filtered[0].name == "Python Developer"

        filtered = filter_vacancies(self.vacancies, ["Developer"])
        assert len(filtered) == 3

        filtered = filter_vacancies(self.vacancies, [])
        assert len(filtered) == 3

    def test_filter_vacancies_case_insensitive(self):
        filtered = filter_vacancies(self.vacancies, ["python"])
        assert len(filtered) == 1
        assert filtered[0].name == "Python Developer"

    def test_get_vacancies_by_salary_range(self):
        filtered = get_vacancies_by_salary(self.vacancies, "100000-200000")
        assert len(filtered) == 2

        names = [v.name for v in filtered]
        assert "Python Developer" in names
        assert "Java Developer" in names
        assert "Frontend Developer" not in names

    def test_get_vacancies_by_salary_invalid_format(self):
        filtered = get_vacancies_by_salary(self.vacancies, "invalid")
        assert len(filtered) == 3

        filtered = get_vacancies_by_salary(self.vacancies, "")
        assert len(filtered) == 3

    def test_sort_vacancies(self):
        sorted_vacancies = sort_vacancies(self.vacancies)

        assert sorted_vacancies[0].name == "Python Developer"
        assert sorted_vacancies[1].name == "Java Developer"
        assert sorted_vacancies[2].name == "Frontend Developer"

    def test_get_top_vacancies(self):
        top_2 = get_top_vacancies(self.vacancies, 2)
        assert len(top_2) == 2
        assert top_2[0].name == "Python Developer"
        assert top_2[1].name == "Java Developer"

        top_5 = get_top_vacancies(self.vacancies, 5)
        assert len(top_5) == 3

        top_0 = get_top_vacancies(self.vacancies, 0)
        assert len(top_0) == 0

    def test_print_vacancies_empty_list(self, capsys):
        print_vacancies([])
        captured = capsys.readouterr()
        assert "Вакансии не найдены" in captured.out

    def test_print_vacancies_with_data(self, capsys):
        print_vacancies(self.vacancies[:1])
        captured = capsys.readouterr()

        assert "Python Developer" in captured.out
        assert "Tech Company" in captured.out
        assert "100000 - 150000" in captured.out
