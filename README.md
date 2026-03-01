# Контрольная работа №1 по FastAPI

## 📋 Описание
Проект содержит REST API на FastAPI с выполнением всех заданий контрольной работы.

## 🚀 Быстрый старт

### 1. Клонировать репозиторий
git clone https://github.com/ZenonRa/TRCP-1st-examination
cd fastapi-kr1


### 2. Создать виртуальное окружение
python -m venv venv


Windows:
venv\Scripts\activate


Mac/Linux:
source venv/bin/activate


### 3. Установить зависимости
pip install -r requirements.txt


### 4. Запустить сервер
uvicorn app:app --reload


### 5. Открыть в браузере
- Главная страница: http://localhost:8000
- Swagger документация: http://localhost:8000/docs
- Информация об API: http://localhost:8000/info

---

## 📌 Выполненные задания

| Задание | Описание | Метод | Эндпоинт |
|---------|----------|-------|----------|
| 1.1 | Первое FastAPI приложение | - | - |
| 1.2 | HTML страница | GET | / |
| 1.3* | Сложение двух чисел | POST | /calculate |
| 1.4 | GET пользователя | GET | /users |
| 1.5* | Проверка возраста (is_adult) | POST | /user |
| 2.1 | Отправка отзыва | POST | /feedback |
| 2.2* | Отзыв с валидацией | POST | /feedback |

---

## 🔍 Примеры запросов

### POST /calculate
curl -X POST http://localhost:8000/calculate
-H "Content-Type: application/json"
-d '{"num1": 5, "num2": 10}'

**Ответ:** `{"result": 15}`

### POST /user
curl -X POST http://localhost:8000/user
-H "Content-Type: application/json"
-d '{"name": "Иван Иванов", "age": 25}'

**Ответ:** `{"name": "Иван Иванов", "age": 25, "is_adult": true}`

### POST /feedback (валидный)
curl -X POST http://localhost:8000/feedback
-H "Content-Type: application/json"
-d '{"name": "Артур", "message": "Это тяжело, но я справлюсь!"}'

**Ответ:** `{"message": "Спасибо, Артур! Ваш отзыв сохранён."}`

### POST /feedback (с запрещенным словом)
curl -X POST http://localhost:8000/feedback
-H "Content-Type: application/json"
-d '{"name": "А", "message": "Какой-то кринг у вас тут..."}'

**Ответ:** HTTP 422 с описанием ошибки

---

## 🛠 Используемые технологии
- FastAPI — фреймворк для API
- Pydantic — валидация данных
- Uvicorn — ASGI сервер

## 👨‍💻 Автор
Кудрявцев Андрей
