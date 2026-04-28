"""
Точка входа для приложения.
Запускает создание БД, загрузку данных и интерактивную аналитику.
"""

from src.db_creator import create_database, create_tables
from src.db_manager import DBManager


def print_menu():
    """Выводит меню с доступными действиями."""
    print("\n" + "=" * 50)
    print("ВЫБЕРИТЕ ДЕЙСТВИЕ:")
    print("1. Компании и количество вакансий")
    print("2. Все вакансии")
    print("3. Средняя зарплата")
    print("4. Вакансии с зарплатой выше средней")
    print("5. Поиск вакансий по ключевому слову")
    print("0. Выход")
    print("=" * 50)


def main():
    """Основная функция: создаёт БД, загружает данные и запускает меню."""
    create_database()
    create_tables()

    # Если база пустая — можно загрузить данные (раскомментируй при необходимости)
    # from src.db_creator import fill_employers, fill_vacancies
    # employer_ids = ["1740", "3529", "2180", "39305", "1455",
    #                 "80", "78638", "3029", "87021", "32476"]
    # fill_employers(employer_ids)
    # fill_vacancies(employer_ids)

    db = DBManager()

    while True:
        print_menu()
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            print("\n1️⃣  Компании и количество вакансий:")
            for company, count in db.get_companies_and_vacancies_count():
                print(f"   - {company}: {count} вакансий")

        elif choice == "2":
            print("\n2️⃣  Все вакансии:")
            for vac in db.get_all_vacancies():
                print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")

        elif choice == "3":
            print(f"\n3️⃣  Средняя зарплата: {db.get_avg_salary():.2f} RUB")

        elif choice == "4":
            print("\n4️⃣  Вакансии с зарплатой выше средней:")
            for vac in db.get_vacancies_with_higher_salary():
                print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")

        elif choice == "5":
            keyword = input("\nВведите ключевое слово для поиска: ").strip()
            if not keyword:
                print("⚠️ Ключевое слово не может быть пустым.")
                continue
            print(f"\n5️⃣  Вакансии, содержащие '{keyword}':")
            results = db.get_vacancies_with_keyword(keyword)
            if results:
                for vac in results:
                    print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")
            else:
                print("   Ничего не найдено.")

        elif choice == "0":
            print("\n👋 До свидания!")
            break

        else:
            print("\n⚠️ Неверный выбор. Попробуйте снова.")

    db.close()
    print("\n✅ Готово!")


if __name__ == "__main__":
    main()
