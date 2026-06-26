# core/fake_llm.py
import json

class FakeLLM:
    def __init__(self):
        self.fix_attempt = False

    def generate(self, prompt: str) -> dict:
        if "ИТ-аналитик" in prompt:
            return {"response": json.dumps({"project_name": "Calc App", "description": "Калькулятор", "features": ["Math Core"], "stack": ["Python"]})}
        
        if "инженер по автоматизации" in prompt:
            # Простой тест для проверки сложения
            test_code = "from feature_1_math_core import add\ndef test_add():\n    assert add(2, 2) == 4"
            return {"response": test_code}
            
        if "исправь ошибку" in prompt or self.fix_attempt:
            # Исправленный рабочий код разработчика
            return {"response": "def add(a, b):\n    return a + b"}
            
        # Сначала разработчик возвращает код с багом (return 5 вместо сложения)
        self.fix_attempt = True
        return {"response": "def add(a, b):\n    return 5"}
