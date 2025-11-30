import pytest

from src.vacancy import Vacancy


class TestVacancy:
    def test_vacancy_creation(self):
        vacancy = Vacancy(
            name="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "to": 150000, "currency": "RUR"},
            description="Разработка на Python",
            requirements="Опыт работы от 3 лет",
            company="Tech Company",
        )

        assert vacancy.name == "Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/123"
        assert vacancy.salary == {"from": 100000, "to": 150000, "currency": "RUR"}
        assert vacancy.company == "Tech Company"

    def test_vacancy_creation_with_invalid_data(self):
        vacancy = Vacancy(name="", url="", salary={}, description="", requirements="", company="")

        assert vacancy.name == "Название не указано"
        assert vacancy.url == "URL не указан"
        assert vacancy.salary == {"from": 0, "to": 0, "currency": "RUR"}
        assert vacancy.description == "Не указано"

    def test_salary_comparison(self):
        vacancy1 = Vacancy("Job1", "url1", {"from": 100000, "to": 150000}, "desc1", "req1", "comp1")
        vacancy2 = Vacancy("Job2", "url2", {"from": 80000, "to": 120000}, "desc2", "req2", "comp2")
        vacancy3 = Vacancy("Job3", "url3", {"from": 100000, "to": 150000}, "desc3", "req3", "comp3")

        assert vacancy1 > vacancy2
        assert vacancy2 < vacancy1
        assert vacancy1 >= vacancy3
        assert vacancy3 <= vacancy1
        assert vacancy1 == vacancy3

    def test_salary_display(self):
        vacancy1 = Vacancy("Job1", "url1", {"from": 100000, "to": 150000}, "desc1", "req1", "comp1")
        vacancy2 = Vacancy("Job2", "url2", {"from": 100000, "to": 0}, "desc2", "req2", "comp2")
        vacancy3 = Vacancy("Job3", "url3", {"from": 0, "to": 150000}, "desc3", "req3", "comp3")
        vacancy4 = Vacancy("Job4", "url4", {"from": 0, "to": 0}, "desc4", "req4", "comp4")

        assert "100000 - 150000" in vacancy1.get_salary_display()
        assert "от 100000" in vacancy2.get_salary_display()
        assert "до 150000" in vacancy3.get_salary_display()
        assert "не указана" in vacancy4.get_salary_display()

    def test_average_salary_calculation(self):
        vacancy1 = Vacancy("Job1", "url1", {"from": 100000, "to": 150000}, "desc1", "req1", "comp1")
        vacancy2 = Vacancy("Job2", "url2", {"from": 100000, "to": 0}, "desc2", "req2", "comp2")
        vacancy3 = Vacancy("Job3", "url3", {"from": 0, "to": 150000}, "desc3", "req3", "comp3")
        vacancy4 = Vacancy("Job4", "url4", {"from": 0, "to": 0}, "desc4", "req4", "comp4")

        assert vacancy1.get_average_salary() == 125000
        assert vacancy2.get_average_salary() == 100000
        assert vacancy3.get_average_salary() == 150000
        assert vacancy4.get_average_salary() == 0

    def test_to_dict_method(self):
        vacancy = Vacancy(
            name="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "to": 150000},
            description="Test description",
            requirements="Test requirements",
            company="Test Company",
        )

        vacancy_dict = vacancy.to_dict()

        assert vacancy_dict["name"] == "Python Developer"
        assert vacancy_dict["url"] == "https://hh.ru/vacancy/123"
        assert vacancy_dict["salary"]["from"] == 100000
        assert vacancy_dict["company"] == "Test Company"

    def test_cast_to_object_list(self):
        vacancies_data = [
            {
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/123",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"responsibility": "Разработка приложений", "requirement": "Опыт работы 3+ года"},
                "employer": {"name": "Tech Company"},
            },
            {
                "name": "Java Developer",
                "alternate_url": "https://hh.ru/vacancy/124",
                "salary": None,
                "snippet": {"responsibility": "Разработка backend", "requirement": "Знание Spring Framework"},
                "employer": {"name": "Another Company"},
            },
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        assert len(vacancies) == 2
        assert isinstance(vacancies[0], Vacancy)
        assert isinstance(vacancies[1], Vacancy)
        assert vacancies[0].name == "Python Developer"
        assert vacancies[1].name == "Java Developer"

    def test_text_validation_with_html(self):
        html_text = "<p>This is <b>bold</b> text</p>"
        vacancy = Vacancy("Test", "url", {}, html_text, html_text, "Company")

        assert "<" not in vacancy.description
        assert "<" not in vacancy.requirements
