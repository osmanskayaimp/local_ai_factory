# main.py
import json
from core.orchestrator import Orchestrator
from agents.analyst import AnalystAgent

def main():
    print("=== Запуск Локальной ИИ-Фабрики: День 21 ===")
    
    # Инициализация ядра
    orchestrator = Orchestrator(use_fake=True) # Поставьте False, если используете локальную Ollama
    
    # 1. Прием ввода от пользователя
    user_input = input("Какое приложение вы хотите создать? Введите запрос: ")
    orchestrator.save_to_memory("user_request", user_input)
    orchestrator.log_status("Прием ввода", "Запрос пользователя успешно сохранен в память.")

    # 2. Инициализация и запуск Агента-аналитика
    orchestrator.log_status("Анализ задачи", "Запуск AnalystAgent, отправка промпта в LLM...")
    analyst = AnalystAgent(orchestrator=orchestrator)
    
    # Агент выполняет запрос, считывая системный промпт и прогоняя через валидатор JSON
    structured_tz = analyst.create_spec(user_input)
    
    # 3. Сохранение результата валидации в память и вывод статуса
    if "error" in structured_tz:
        orchestrator.log_status("Валидация ТЗ", "ОШИБКА! Ответ модели не прошел валидацию. Проверьте logs/server.log")
        orchestrator.save_to_memory("analyst_error", structured_tz)
    else:
        orchestrator.log_status("Валидация ТЗ", "УСПЕШНО! Ответ от модели валиден и соответствует JSON-схеме.")
        # Сохраняем структурированное ТЗ в общую память
        orchestrator.save_to_memory("project_specification", structured_tz)
    
    # 4. Демонстрация итоговой памяти оркестратора
    print("\n=== Итоговое состояние общей памяти оркестратора ===")
    print(json.dumps(orchestrator.shared_memory, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
