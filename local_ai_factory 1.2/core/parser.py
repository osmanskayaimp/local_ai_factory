# core/parser.py
import json
import os
from datetime import datetime

class ResponseParser:
    REQUIRED_FIELDS = {"project_name", "description", "features", "stack"}
    LOG_FILE = "logs/server.log"

    @classmethod
    def validate_and_parse(cls, raw_text: str) -> dict:
        """Парсит строку в JSON и проверяет обязательные поля."""
        # Очищаем возможную markdown-разметку, если модель её добавила
        clean_text = raw_text.strip().replace("```json", "").replace("```", "").strip()
        
        try:
            data = json.loads(clean_text)
            
            # Проверка наличия всех обязательных полей
            missing_fields = cls.REQUIRED_FIELDS - set(data.keys())
            if missing_fields:
                raise ValueError(f"Отсутствуют обязательные поля: {missing_fields}")
                
            return data
            
        except (json.JSONDecodeError, ValueError) as e:
            cls._log_error(raw_text, str(e))
            # Возвращаем дефолтную структуру в случае ошибки
            return {
                "error": True,
                "message": "Не удалось распарсить ответ модели",
                "raw_response": raw_text
            }

    @classmethod
    def _log_error(cls, raw_text: str, error_msg: str):
        """Логирование невалидных ответов в logs/server.log"""
        os.makedirs(os.path.dirname(cls.LOG_FILE), exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(cls.LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] [PARSER_ERROR] {error_msg}\n")
            f.write(f"Raw text: {raw_text}\n{'='*50}\n")
