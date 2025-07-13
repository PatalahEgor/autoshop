# Автозапчасти - Django проект

Веб-приложение для интернет-магазина автозапчастей, разработанное на Django.

## Функциональность

- Просмотр каталога автозапчастей
- Корзина покупок
- Оформление заказов
- Система купонов и скидок
- Административная панель

## Установка и запуск

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Yegorr444/autoshop.git
cd autoshop
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # для Linux/Mac
# или
venv\Scripts\activate  # для Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Выполните миграции:
```bash
python manage.py migrate
```

5. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

6. Запустите сервер разработки:
```bash
python manage.py runserver
```

Приложение будет доступно по адресу: http://127.0.0.1:8000/

## Структура проекта

- `autoparts_project/` - основные настройки Django проекта
- `shop/` - основное приложение магазина
- `templates/` - HTML шаблоны
- `static/` - статические файлы (CSS, JS, изображения)
- `media/` - загружаемые файлы (изображения товаров)

## Технологии

- Django 4.2+
- Python 3.8+
- SQLite (для разработки)
- Pillow (для работы с изображениями) 