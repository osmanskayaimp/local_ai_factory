# core/orchestrator.py
import requests
import json
from .fake_llm import FakeLLM

class Orchestrator:
    def __init__(self, use_fake: bool = True, ollama_url: str = "http://localhost:11434"):
        self.use_fake = use_fake
        self.ollama_url = ollama_url
        # Общая память агентов (хранилище контекста)
        self.shared_memory = {}
        self.fake_llm = FakeLLM()

    def save_to_memory(self, key: str, value: any):
        """Сохранить данные в общую память"""
        self.shared_memory[key] = value

    def get_from_memory(self, key: str):
        """Получить данные из общей памяти"""
        return self.shared_memory.get(key, None)

    def query_llm(self, prompt: str, model: str = "llama3") -> str:
        """Работа с Ollama через REST API или FakeLLM"""
        if self.use_fake:
            result = self.fake_llm.generate(prompt)
            return result["response"]
        
        # Настоящий запрос к Ollama REST API
        try:
            url = f"{self.ollama_url}/api/generate"
            payload = {"model": model, "prompt": prompt, "stream": False}
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            return response.json().get("response", "")
        except requests.exceptions.RequestException as e:
            return f"Ошибка подключения к Ollama: {e}"

    def run_agent_process(self, agent_name: str, input_data: str) -> str:
        """Запуск логики агента как подпроцесса/шага"""
        print(f"\n[Оркестратор] Запуск агента: {agent_name}")
        
        # Формируем промпт с учетом общей памяти
        context = f"Контекст памяти: {json.dumps(self.shared_memory)}. " if self.shared_memory else ""
        full_prompt = f"{context}Задание для {agent_name}: {input_data}"
        
        # Получаем ответ от модели
        response = self.query_llm(full_prompt)
        
        # Обновляем память результатом работы агента
        self.save_to_memory(f"last_output_{agent_name}", response)
        return response

    def handle_user_input(self, user_text: str):
        """Принять ввод от пользователя и передать первому агенту"""
        print(f"\n[Пользователь]: {user_text}")
        self.save_to_memory("user_initial_input", user_text)
        
        # Передаем первому тестовому агенту
        agent_reply = self.run_agent_process(agent_name="Agent_Alpha", input_data=user_text)
        print(f"[Ответ от Agent_Alpha]: {agent_reply}")
