from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from models import Numbers, User, UserResponse, Feedback

app = FastAPI(title="Контрольная работа №1", description="API для всех заданий")

# Хранилище для отзывов
feedbacks = []

# ========== Задание 1.1 ==========
# (реализовано через корневой маршрут, но для 1.2 он заменен на HTML)

# ========== Задание 1.2 ==========
@app.get("/", response_class=FileResponse)
async def get_html():
    """Возвращает HTML страницу"""
    return FileResponse("index.html")

# ========== Задание 1.3 ==========
@app.post("/calculate")
async def calculate(nums: Numbers):
    """Принимает два числа и возвращает их сумму"""
    result = nums.num1 + nums.num2
    return {"result": result}

# ========== Задание 1.4 ==========
# Создаем пользователя (замени имя на своё!)
user_data = User(name="Иван Иванов", age=25, id=1)

@app.get("/users")
async def get_user():
    """Возвращает данные пользователя"""
    return user_data

# ========== Задание 1.5 ==========
@app.post("/user", response_model=UserResponse)
async def check_user(user: User):
    """Проверяет, является ли пользователь взрослым"""
    is_adult = user.age >= 18
    return UserResponse(**user.model_dump(), is_adult=is_adult)

# ========== Задание 2.1 и 2.2 ==========
@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    """Принимает отзыв с валидацией и сохраняет его"""
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

@app.get("/feedbacks")
async def get_feedbacks():
    """Возвращает все сохраненные отзывы"""
    return feedbacks

# ========== Дополнительно: информация об API ==========
@app.get("/info")
async def info():
    """Информация о доступных эндпоинтах"""
    return {
        "endpoints": {
            "GET /": "HTML страница",
            "POST /calculate": "Сложение двух чисел",
            "GET /users": "Данные пользователя",
            "POST /user": "Проверка возраста",
            "POST /feedback": "Отправка отзыва (с валидацией)",
            "GET /feedbacks": "Все отзывы",
            "GET /info": "Информация об API",
            "GET /docs": "Swagger документация"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)