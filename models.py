from pydantic import BaseModel, field_validator
from typing import Optional, List

# Задание 1.3 - модель для чисел
class Numbers(BaseModel):
    num1: float
    num2: float

# Задание 1.4 - базовая модель пользователя
class User(BaseModel):
    name: str
    age: int
    id: Optional[int] = None

# Задание 1.5 - модель с ответом (добавляем is_adult)
class UserResponse(User):
    is_adult: bool

# Задание 2.2 - модель Feedback с валидацией
class Feedback(BaseModel):
    name: str
    message: str
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if len(v) < 2 or len(v) > 50:
            raise ValueError('Имя должно быть от 2 до 50 символов')
        return v
    
    @field_validator('message')
    @classmethod
    def validate_message(cls, v):
        if len(v) < 10 or len(v) > 500:
            raise ValueError('Сообщение должно быть от 10 до 500 символов')
        
        forbidden_words = ['крингк', 'рофл', 'вайб']
        v_lower = v.lower()
        for word in forbidden_words:
            if word in v_lower:
                raise ValueError('Использование недопустимых слов')
        return v