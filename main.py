from src.db_manager import DBManager
from src.db_creator import create_tables, fill_employers, fill_vacancies

def main():
    employer_ids = ["1740", "3529", "2180", "39305", "1455",
                    "80", "78638", "3029", "87021", "32476"]

    print("🔧 Загрузка данных...")
    create_tables()
    fill_employers(employer_ids)
    fill_vacancies(employer_ids)
    print("✅ Данные загружены\n")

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
