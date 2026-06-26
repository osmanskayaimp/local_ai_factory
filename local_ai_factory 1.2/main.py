# main.py
import json
from core.orchestrator import Orchestrator
from agents.analyst import AnalystAgent
from agents.developer import DeveloperAgent

def main():
    print("=== Запуск Локальной ИИ-Фабрики: День 22 ===")
    
    # Инициализируем оркестратор
    orchestrator = Orchestrator(use_fake=True)
    
    # Шаг 1: Прием ввода от пользователя
    user_input = input("Какое приложение вы хотите создать? ")
    orchestrator.save_to_memory("user_request", user_input)
    
    # Шаг 2: Работа Аналитика
    orchestrator.log_status("Анализ задачи", "Запуск Аналитика...")
    analyst = AnalystAgent(orchestrator=orchestrator)
    structured_tz = analyst.create_spec(user_input)
    
    if "error" in structured_tz:
        orchestrator.log_status("Валидация ТЗ", "Ошибка! Проверьте логи.")
        return
        
    orchestrator.log_status("Валидация ТЗ", "Успешно. ТЗ сохранено в память.")
    # Передача контекста через общую память
    orchestrator.save_to_memory("project_specification", structured_tz)

    # Шаг 3: Автоматический запуск Разработчика на основе данных из памяти
    project_tz = orchestrator.get_from_memory("project_specification")
    if project_tz:
        orchestrator.log_status("Цепочка оркестратора", "Автоматический вызов DeveloperAgent...")
        developer = DeveloperAgent(orchestrator=orchestrator)
        developer.build_project(project_tz)
    
    print("\n=== Итоговое состояние общей памяти ===")
    print(json.dumps(orchestrator.shared_memory, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
