"""
Точка входа для приложения.
Запускает анализ данных из базы PostgreSQL.
"""

from src.db_manager import DBManager


def main():
    """Основная функция: выводит аналитику по вакансиям."""
    db = DBManager()

    print("1️⃣  Компании и количество вакансий:")
    for company, count in db.get_companies_and_vacancies_count():
        print(f"   - {company}: {count} вакансий")

    print("\n2️⃣  Все вакансии:")
    for vac in db.get_all_vacancies():
        print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")

    print(f"\n3️⃣  Средняя зарплата: {db.get_avg_salary():.2f} RUB")

    print("\n4️⃣  Вакансии с зарплатой выше средней:")
    for vac in db.get_vacancies_with_higher_salary():
        print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")

    keyword = "Python"
    print(f"\n5️⃣  Вакансии, содержащие '{keyword}':")
    for vac in db.get_vacancies_with_keyword(keyword):
        print(f"   - {vac[0]}: {vac[1]} — {vac[2]} - {vac[3]} {vac[4]}")

    db.close()
    print("\n✅ Готово!")


if __name__ == "__main__":
    main()
