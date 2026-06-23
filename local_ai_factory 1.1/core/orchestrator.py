# core/orchestrator.py
import requests
import json
from .fake_llm import FakeLLM

class Orchestrator:
    def __init__(self, use_fake: bool = True, ollama_url: str = "http://localhost:11434"):
        self.use_fake = use_fake
        self.ollama_url = ollama_url
        self.shared_memory = {}
        self.fake_llm = FakeLLM()

    def save_to_memory(self, key: str, value: any):
        """Сохранить данные в общую память"""
        self.shared_memory[key] = value

    def get_from_memory(self, key: str):
        """Получить данные из общей памяти"""
        return self.shared_memory.get(key, None)

    def log_status(self, step_name: str, status: str):
        """Вывод статуса работы в консоль (Задание 4)"""
        print(f"[СТАТУС] {step_name}: {status}")

    def query_llm(self, prompt: str, model: str = "llama3") -> str:
        """Работа с Ollama через REST API или FakeLLM"""
        if self.use_fake:
            result = self.fake_llm.generate(prompt)
            return result["response"]
        
        try:
            url = f"{self.ollama_url}/api/generate"
            payload = {"model": model, "prompt": prompt, "stream": False}
            response = requests.post(url, json=payload, timeout=15)
            response.raise_for_status()
            return response.json().get("response", "")
        except requests.exceptions.RequestException as e:
            return f"Ошибка подключения к Ollama: {e}"
