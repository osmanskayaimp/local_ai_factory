# agents/analyst.py
import os
from core.parser import ResponseParser

class AnalystAgent:
    def __init__(self, orchestrator, prompt_path: str = "workspace/prompts/analyst.md"):
        self.orchestrator = orchestrator
        self.prompt_path = prompt_path

    def _read_prompt(self) -> str:
        """Чтение системного промпта из файла"""
        if not os.path.exists(self.prompt_path):
            raise FileNotFoundError(f"Промпт не найден по пути: {self.prompt_path}")
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def create_spec(self, user_request: str) -> dict:
        """Вызов LLM через оркестратор и возврат структурированного плана"""
        system_prompt = self._read_prompt()
        
        # Формируем полный запрос для модели
        full_prompt = f"{system_prompt}\n\nЗапрос пользователя: {user_request}"
        
        # Делаем вызов Ollama/FakeLLM через уже существующий метод оркестратора
        raw_response = self.orchestrator.query_llm(full_prompt)
        
        # Парсим и валидируем через ResponseParser
        structured_plan = ResponseParser.validate_and_parse(raw_response)
        return structured_plan
