"""
Job Search System - система для поиска и управления вакансиями
"""

__version__ = "1.0.0"
__author__ = "Student"

from .abc_classes import APIWorker, FileWorker
from .api import HeadHunterAPI
from .file_manager import JSONSaver
from .utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
from .vacancy import Vacancy

__all__ = [
    "APIWorker",
    "FileWorker",
    "HeadHunterAPI",
    "Vacancy",
    "JSONSaver",
    "filter_vacancies",
    "get_vacancies_by_salary",
    "sort_vacancies",
    "get_top_vacancies",
    "print_vacancies",
]
