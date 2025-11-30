from src.api import HeadHunterAPI
from src.file_manager import JSONSaver
from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
from src.vacancy import Vacancy


def user_interaction():
    """Функция для взаимодействия с пользователем"""
    print("🚀 СИСТЕМА ПОИСКА ВАКАНСИЙ")
    print("=" * 50)

    # Инициализация компонентов
    hh_api = HeadHunterAPI()
    json_saver = JSONSaver()

    # Ввод данных от пользователя
    search_query = input("Введите поисковый запрос (например: Python разработчик): ").strip()

    try:
        top_n = int(input("Введите количество вакансий для вывода в топ N: "))
    except ValueError:
        print("Неверный формат числа. Будет использовано значение по умолчанию: 10")
        top_n = 10

    filter_words = input("Введите ключевые слова для фильтрации вакансий (через пробел): ").split()
    salary_range = input("Введите диапазон зарплат (например: 100000-150000 или 100000): ").strip()

    print("\n⏳ Получаем вакансии с HH.ru...")

    # Получение вакансий с API
    hh_vacancies_data = hh_api.get_vacancies(search_query)

    if not hh_vacancies_data:
        print("Не удалось получить вакансии. Попробуйте другой запрос.")
        return

    # Преобразование в объекты
    vacancies_list = Vacancy.cast_to_object_list(hh_vacancies_data)

    if not vacancies_list:
        print("Нет подходящих вакансий для отображения.")
        return

    print(f"✅ Получено {len(vacancies_list)} вакансий")

    # Сохранение в файл
    print("\n💾 Сохраняем вакансии в файл...")
    for vacancy in vacancies_list:
        json_saver.add_vacancy(vacancy)

    # Фильтрация и сортировка
    print("\n🔍 Фильтруем и сортируем вакансии...")

    filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
    print(f"После фильтрации по ключевым словам: {len(filtered_vacancies)} вакансий")

    ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)
    print(f"После фильтрации по зарплате: {len(ranged_vacancies)} вакансий")

    sorted_vacancies = sort_vacancies(ranged_vacancies)
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

    # Вывод результатов
    print(f"\n🎯 ТОП-{len(top_vacancies)} ВАКАНСИЙ:")
    print_vacancies(top_vacancies)

    # Дополнительные опции
    while True:
        print("\n📋 ДОПОЛНИТЕЛЬНЫЕ ОПЦИИ:")
        print("1. Показать все вакансии")
        print("2. Поиск по сохраненным вакансиям")
        print("3. Выход")

        choice = input("Выберите опцию (1-3): ").strip()

        if choice == "1":
            print_vacancies(vacancies_list)
        elif choice == "2":
            search_keywords = input("Введите ключевые слова для поиска в сохраненных вакансиях: ").split()
            saved_vacancies_data = json_saver.get_vacancies({"keywords": search_keywords})
            saved_vacancies = Vacancy.cast_to_object_list(saved_vacancies_data)
            print_vacancies(saved_vacancies)
        elif choice == "3":
            print("До свидания! 👋")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    user_interaction()
