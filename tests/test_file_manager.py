import json
import os

import pytest

from src.file_manager import JSONSaver
from src.vacancy import Vacancy


class TestJSONSaver:
    def setup_method(self):
        self.test_filename = "data/test_vacancies.json"
        self.saver = JSONSaver(self.test_filename)

    def teardown_method(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
        if os.path.exists("data") and not os.listdir("data"):
            os.rmdir("data")

    def test_add_vacancy(self):
        vacancy = Vacancy(
            name="Test Job",
            url="https://test.com",
            salary={"from": 50000, "to": 70000},
            description="Test description",
            requirements="Test requirements",
            company="Test Company",
        )

        self.saver.add_vacancy(vacancy)
        vacancies = self.saver.get_vacancies()

        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Test Job"
        assert vacancies[0]["company"] == "Test Company"

    def test_prevent_duplicate_vacancies(self):
        vacancy = Vacancy(
            name="Test Job",
            url="https://test.com",
            salary={"from": 50000, "to": 70000},
            description="Test description",
            requirements="Test requirements",
            company="Test Company",
        )

        self.saver.add_vacancy(vacancy)
        self.saver.add_vacancy(vacancy)

        vacancies = self.saver.get_vacancies()
        assert len(vacancies) == 1

    def test_delete_vacancy(self):
        vacancy = Vacancy(
            name="Test Job",
            url="https://test.com",
            salary={"from": 50000, "to": 70000},
            description="Test description",
            requirements="Test requirements",
            company="Test Company",
        )

        self.saver.add_vacancy(vacancy)
        assert len(self.saver.get_vacancies()) == 1

        self.saver.delete_vacancy(vacancy)
        assert len(self.saver.get_vacancies()) == 0

    def test_get_vacancies_with_keywords_filter(self):
        vacancy1 = Vacancy(
            name="Python Developer",
            url="https://test.com/1",
            salary={"from": 100000, "to": 150000},
            description="Разработка на Python и Django",
            requirements="Опыт работы с Python",
            company="Tech Company",
        )

        vacancy2 = Vacancy(
            name="Java Developer",
            url="https://test.com/2",
            salary={"from": 90000, "to": 130000},
            description="Разработка на Java и Spring",
            requirements="Опыт работы с Java",
            company="Another Company",
        )

        self.saver.add_vacancy(vacancy1)
        self.saver.add_vacancy(vacancy2)

        python_vacancies = self.saver.get_vacancies({"keywords": ["Python"]})
        assert len(python_vacancies) == 1
        assert python_vacancies[0]["name"] == "Python Developer"

        java_vacancies = self.saver.get_vacancies({"keywords": ["Java"]})
        assert len(java_vacancies) == 1
        assert java_vacancies[0]["name"] == "Java Developer"

    def test_get_vacancies_with_salary_filter(self):
        vacancy1 = Vacancy(
            name="Senior Developer",
            url="https://test.com/1",
            salary={"from": 150000, "to": 200000},
            description="Senior position",
            requirements="5+ years experience",
            company="Tech Company",
        )

        vacancy2 = Vacancy(
            name="Junior Developer",
            url="https://test.com/2",
            salary={"from": 50000, "to": 80000},
            description="Junior position",
            requirements="1+ years experience",
            company="Another Company",
        )

        self.saver.add_vacancy(vacancy1)
        self.saver.add_vacancy(vacancy2)

        high_salary_vacancies = self.saver.get_vacancies({"salary_range": (100000, 0)})
        assert len(high_salary_vacancies) == 1
        assert high_salary_vacancies[0]["name"] == "Senior Developer"

        mid_salary_vacancies = self.saver.get_vacancies({"salary_range": (40000, 90000)})
        assert len(mid_salary_vacancies) == 1
        assert mid_salary_vacancies[0]["name"] == "Junior Developer"

    def test_get_all_vacancies_without_filters(self):
        vacancy1 = Vacancy("Job1", "url1", {"from": 50000}, "desc1", "req1", "comp1")
        vacancy2 = Vacancy("Job2", "url2", {"from": 60000}, "desc2", "req2", "comp2")

        self.saver.add_vacancy(vacancy1)
        self.saver.add_vacancy(vacancy2)

        all_vacancies = self.saver.get_vacancies()
        assert len(all_vacancies) == 2

    def test_file_creation_and_directory(self):
        vacancy = Vacancy("Test Job", "url", {"from": 50000}, "desc", "req", "comp")

        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

        self.saver.add_vacancy(vacancy)

        assert os.path.exists(self.test_filename)

        with open(self.test_filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            assert len(data) == 1
            assert data[0]["name"] == "Test Job"
