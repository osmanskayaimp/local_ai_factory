import json

class FakeLLM:
    def generate(self, prompt: str) -> dict:
        mock_json = {
            "project_name": "Тестовый Авто-Проект",
            "description": "Сгенерировано автоматически через FakeLLM",
            "features": ["Авторизация", "Панель администратора", "Уведомления"],
            "stack": ["Python", "FastAPI", "PostgreSQL"]
        }
        return {"response": json.dumps(mock_json)}
