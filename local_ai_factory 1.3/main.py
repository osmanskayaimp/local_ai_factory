# main.py
import os
import json
from core.orchestrator import Orchestrator
from agents.analyst import AnalystAgent
from agents.developer import DeveloperAgent
from agents.tester import TesterAgent
from core.mcp_tools import FileSystemTools

def main():
    print("=== Запуск Локальной ИИ-Фабрики: День 23 ===")
    orchestrator = Orchestrator(use_fake=True)
    
    # 1. Аналитика и проектирование
    user_input = "Создать калькулятор"
    analyst = AnalystAgent(orchestrator=orchestrator)
    project_tz = analyst.create_spec(user_input)
    orchestrator.save_to_memory("project_specification", project_tz)
    
    # 2. Первичная разработка кода
    project_name = project_tz.get("project_name", "calc_app").lower().replace(" ", "_")
    project_dir = os.path.join("workspace", "projects", project_name)
    
    developer = DeveloperAgent(orchestrator=orchestrator)
    developer.build_project(project_tz)
    
    # 3. Написание тестов тестировщиком
    tester = TesterAgent(orchestrator=orchestrator)
    tester.generate_tests(project_dir)
    
    # 4. Цикл обратной связи (Задание 4)
    MAX_RETRIES = 3
    for attempt in range(1, MAX_RETRIES + 1):
        orchestrator.log_status("Запуск тестов", f"Попытка #{attempt}...")
        test_result = FileSystemTools.run_tests(project_dir)
        
        if test_result["status"] == "success":
            orchestrator.log_status("Результат", "Все тесты успешно пройдены! Задание завершено.")
            break
        else:
            orchestrator.log_status("Результат", f"Тесты упали! Найдено ошибок: {test_result['failed']}")
            if attempt == MAX_RETRIES:
                orchestrator.log_status("Цикл", "Превышено максимальное количество попыток исправления.")
                break
                
            orchestrator.log_status("Обратная связь", "Передача ошибок разработчику на исправление...")
            # Для демонстрации отправляем на исправление первый исходный файл фичи
            target_feature = os.path.join(project_dir, "feature_1_math_core.py")
            developer.fix_code(target_feature, test_result["output"])
            
    print("\n=== Итоговое состояние общей памяти ===")
    print(json.dumps(orchestrator.shared_memory, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
