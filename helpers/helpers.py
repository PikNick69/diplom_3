import uuid


def generate_unique_user():
    """Генерирует уникальные данные для регистрации"""
    email = f"user_{uuid.uuid4()}@test.com"
    return {
        "email": email,
        "password": "password123",
        "name": "TestUser"
    }