# agents/developer.py
import os
import re
from core.mcp_tools import FileSystemTools

class DeveloperAgent:
    def __init__(self, orchestrator, prompt_path: str = "workspace/prompts/developer.md"):
        self.orchestrator = orchestrator
        self.prompt_path = prompt_path

    def _read_prompt(self) -> str:
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def _clean_code(self, raw_code: str) -> str:
        """Очистка ответа от markdown и случайного мусора"""
        # Удаляем блоки кода ```python ... ``` или ``` ... ```
        clean = re.sub(r"```[a-zA-Z]*\n", "", raw_code)
        clean = clean.replace("```", "")
        return clean.strip()

    def build_project(self, project_tz: dict):
        """Итерация по фичам из ТЗ и генерация кода"""
        system_prompt = self._read_prompt()
        project_name = project_tz.get("project_name", "unnamed_project").lower().replace(" ", "_")
        features = project_tz.get("features", [])

        project_dir = os.path.join("workspace", "projects", project_name)
        FileSystemTools.create_directory(project_dir)

        self.orchestrator.log_status("Разработка", f"Начата генерация файлов в {project_dir}")

        for i, feature in enumerate(features, 1):
            file_name = f"feature_{i}_{feature.lower().replace(' ', '_')}.py"
            file_path = os.path.join(project_dir, file_name)

            self.orchestrator.log_status("Генерация", f"Создание кода для компонента: {feature}")

            # Формируем запрос для LLM
            prompt = (
                f"{system_prompt}\n\n"
                f"Контекст проекта: {project_tz.get('description')}\n"
                f"Технологический стек: {', '.join(project_tz.get('stack', []))}\n"
                f"Напиши рабочий Python код для следующего компонента: {feature}"
            )

            raw_response = self.orchestrator.query_llm(prompt)
            clean_code = self._clean_code(raw_response)

            # Запись через наш безопасный MCP инструмент
            FileSystemTools.write_file(file_path, clean_code)
        
        self.orchestrator.log_status("Разработка", f"Проект {project_name} успешно сгенерирован.")

    def fix_code(self, file_path: str, error_log: str):
        """Метод исправления кода по логу ошибок (Задание 4)"""
        system_prompt = self._read_prompt()
        with open(file_path, "r", encoding="utf-8") as f:
            current_code = f.read()
            
        prompt = (
            f"{system_prompt}\n\nВ твоем коде обнаружена ошибка при тестировании.\n"
            f"Текущий код:\n{current_code}\n\nЛог ошибки pytest:\n{error_log}\n\n"
            f"Пожалуйста, исправь ошибку и верни только чистый исправленный код."
        )
        raw_response = self.orchestrator.query_llm(prompt)
        fixed_code = self._clean_code(raw_response)
        FileSystemTools.write_file(file_path, fixed_code)

