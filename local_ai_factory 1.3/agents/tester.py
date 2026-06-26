# agents/tester.py
import os
import re
from core.mcp_tools import FileSystemTools

class TesterAgent:
    def __init__(self, orchestrator, prompt_path: str = "workspace/prompts/tester.md"):
        self.orchestrator = orchestrator
        self.prompt_path = prompt_path

    def _read_prompt(self) -> str:
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def _clean_code(self, raw_code: str) -> str:
        clean = re.sub(r"```[a-zA-Z]*\n", "", raw_code)
        return clean.replace("```", "").strip()

    def generate_tests(self, project_dir: str):
        """Чтение кода проекта и генерация файлов тестов (Задание 2)"""
        system_prompt = self._read_prompt()
        
        # Перебираем сгенерированные файлы фич разработчика
        for file_name in os.listdir(project_dir):
            if file_name.startswith("feature_") and file_name.endswith(".py"):
                file_path = os.path.join(project_dir, file_name)
                
                with open(file_path, "r", encoding="utf-8") as f:
                    source_code = f.read()
                
                self.orchestrator.log_status("Тестирование", f"Создание тестов для {file_name}")
                
                prompt = f"{system_prompt}\n\nНапиши pytest тесты для этого кода:\n\n{source_code}"
                raw_response = self.orchestrator.query_llm(prompt)
                clean_test_code = self._clean_code(raw_response)
                
                # Имя тестового файла по стандартам pytest (test_*.py)
                test_file_name = f"test_{file_name}"
                test_file_path = os.path.join(project_dir, test_file_name)
                
                FileSystemTools.write_file(test_file_path, clean_test_code)
