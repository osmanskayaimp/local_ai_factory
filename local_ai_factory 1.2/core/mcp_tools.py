# core/mcp_tools.py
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
