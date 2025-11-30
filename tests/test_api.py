from unittest.mock import Mock, patch

import pytest
import requests

from src.api import HeadHunterAPI


class TestHeadHunterAPI:
    def test_api_initialization(self):
        api = HeadHunterAPI()
        assert api._base_url == "https://api.hh.ru/vacancies"
        assert "User-Agent" in api._headers

    @patch("src.api.requests.get")
    def test_successful_connection(self, mock_get):
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        HeadHunterAPI()
        mock_get.assert_called_once()

    @patch("src.api.requests.get")
    def test_get_vacancies_success(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "items": [
                {
                    "name": "Python Developer",
                    "alternate_url": "https://hh.ru/vacancy/123",
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"responsibility": "Разработка приложений", "requirement": "Опыт работы с Python"},
                    "employer": {"name": "Tech Company"},
                }
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Python Developer"

    @patch("src.api.requests.get")
    def test_get_vacancies_empty_response(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {"items": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("NonexistentQuery")

        assert len(vacancies) == 0

    @patch("src.api.requests.get")
    def test_get_vacancies_request_exception(self, mock_get):
        mock_get.side_effect = requests.exceptions.RequestException("Connection error")

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert len(vacancies) == 0
