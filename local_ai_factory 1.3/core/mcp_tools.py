# core/mcp_tools.py
import subprocess
import re
import os
from datetime import datetime

class FileSystemTools:
    BASE_WORKSPACE = os.path.abspath("workspace")
    LOG_FILE = "logs/server.log"

    @classmethod
    def _is_safe_path(cls, path: str) -> bool:
        """Защита от выхода за пределы папки workspace"""
        target_abs = os.path.abspath(path)
        return target_abs.startswith(cls.BASE_WORKSPACE)

    @classmethod
    def _log_action(cls, action: str, details: str):
        """Логирование файловых операций"""
        os.makedirs(os.path.dirname(cls.LOG_FILE), exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(cls.LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] [FS_TOOL] {action.upper()}: {details}\n")

    @classmethod
    def create_directory(cls, dir_path: str) -> bool:
        """Создание директории с валидацией пути"""
        if not cls._is_safe_path(dir_path):
            cls._log_action("error", f"Попытка создания папки вне workspace: {dir_path}")
            return False
        
        os.makedirs(dir_path, exist_ok=True)
        cls._log_action("create_dir", f"Создана папка {dir_path}")
        return True

    @classmethod
    def write_file(cls, file_path: str, content: str) -> bool:
        """Запись файла с защитой от Path Traversal"""
        if not cls._is_safe_path(file_path):
            cls._log_action("error", f"Попытка записи файла вне workspace: {file_path}")
            return False

        # Автоматически создаем родительские папки, если их нет
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        cls._log_action("write_file", f"Записан файл {file_path} ({len(content)} символов)")
        return True
    
    @classmethod
    def run_tests(cls, project_dir: str) -> dict:
        """Поиск и запуск pytest, парсинг вывода (Задание 3)"""
        abs_project_dir = os.path.abspath(project_dir)
        cls._log_action("test_run", f"Запуск pytest в папочке {abs_project_dir}")
        
        try:
            # Запускаем pytest как подпроцесс внутри директории проекта
            result = subprocess.run(
                ["python3", "-m", "pytest"],
                cwd=abs_project_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=15
            )
            output = result.stdout + "\n" + result.stderr
            
            # Парсинг вывода pytest с помощью регулярных выражений
            passed_match = re.search(r"(\d+)\s+passed", output)
            failed_match = re.search(r"(\d+)\s+failed", output)
            
            passed = int(passed_match.group(1)) if passed_match else 0
            failed = int(failed_match.group(1)) if failed_match else 0
            
            # Если pytest упал из-за синтаксической ошибки или отсутствия тестов
            if result.returncode != 0 and failed == 0 and passed == 0:
                failed = 1 # Считаем за критическую ошибку структуры/сборки
                
            status = "success" if failed == 0 and passed > 0 else "failed"
            
            cls._log_action("test_result", f"Статус: {status}. Пройдено: {passed}, Упало: {failed}")
            
            return {
                "status": status,
                "passed": passed,
                "failed": failed,
                "output": output
            }
        except Exception as e:
            cls._log_action("error", f"Ошибка при выполнении pytest: {str(e)}")
            return {"status": "failed", "passed": 0, "failed": 1, "output": str(e)}