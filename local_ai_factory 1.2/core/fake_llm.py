# core/fake_llm.py
import json

class FakeLLM:
    def generate(self, prompt: str) -> dict:
        # Если промпт относится к аналитику
        if "ИТ-аналитик" in prompt:
            mock_json = {
                "project_name": "Smart Todo",
                "description": "Менеджер задач с ИИ автоматизацией",
                "features": ["Auth Service", "Task Controller"],
                "stack": ["Python", "FastAPI"]
            }
            return {"response": json.dumps(mock_json)}
        
        # Если промпт относится к разработчику
        return {"response": "```python\n# Автоматически сгенерированный компонент\ndef init():\n    print('Компонент успешно запущен')\n```"}
