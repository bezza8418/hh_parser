# Парсер вакансий hh.ru

## 📋 Описание

Проект для получения, хранения и анализа данных о вакансиях с сайта hh.ru.  
Данные загружаются в PostgreSQL, после чего доступны для аналитики через консольный интерфейс.

---

## 🚀 Функциональность

- Загрузка данных о компаниях и их вакансиях
- Сохранение информации в базе данных PostgreSQL
- Консольный интерфейс для просмотра:
  - Компании и количество вакансий
  - Все вакансии с зарплатами и ссылками
  - Средняя зарплата
  - Вакансии с зарплатой выше средней
  - Поиск вакансий по ключевому слову

---

## 🛠️ Технологии

- Python 3.10+
- PostgreSQL
- psycopg2-binary
- requests
- python-dotenv

---

## 📦 Установка и запуск

1. **Клонировать репозиторий**
```bash
git clone https://github.com/ваш-аккаунт/hh_parser.git
cd hh_parser
```

2. **Создать виртуальное окружение**
```bash
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate          # Windows
```

3. **Установить зависимости**
```bash
pip install -r requirements.txt
```

4. **Настроить .env**
```
Скопировать .env.template в .env и указать свои данные для подключения к PostgreSQL.
```

5. **Заполнить базу данных (один раз)**
```bash
python fill_from_json.py
```

6. **Запустить приложение (для просмотра аналитики)**
```bash
python main.py
```

📁 Структура проекта
```text
hh_parser/
├── src/
│   ├── api_client.py      # Работа с API hh.ru
│   ├── db_manager.py      # Класс для аналитики
│   ├── db_creator.py      # Создание таблиц и заполнение
│   ├── mock_data.py       # Загрузка тестовых данных из JSON
│   └── config.py          # Чтение переменных окружения
├── fill_from_json.py      # Скрипт для заполнения БД
├── main.py                # Точка входа (консольный интерфейс)
├── hh_vacancies_sample.json  # Тестовые данные
├── requirements.txt       # Зависимости
├── .env.template          # Шаблон .env
└── README.md
```

## 🧪 Проверка кода
Проект проверен линтерами и форматтерами:

```bash
black src/ --line-length 100
isort src/ --profile black
flake8 src/ --max-line-length 100
mypy src/ --ignore-missing-imports
```

## 📄 Лицензия
Проект разработан в учебных целях.

## 📞 Контакты
Автор: bezza8418