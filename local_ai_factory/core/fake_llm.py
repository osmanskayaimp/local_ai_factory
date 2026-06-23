# core/fake_llm.py
import json

class FakeLLM:
    """Имитация Ollama API для тестирования"""
    def generate(self, prompt: str) -> dict:
        print(f"[FakeLLM] Получен промпт: {prompt[:50]}...")
        return {
            "response": f"Имитация ответа ИИ на запрос: '{prompt}'",
            "status": "success"
        }
