# main.py
import os
from core.orchestrator import Orchestrator
from agents.test_agent import TestAgent

def main():
    print("=== Запуск Локальной ИИ-Фабрики ===")
    
    # 1. Инициализируем оркестратор. 
    # Включаем use_fake=True, чтобы использовать FakeLLM (Задание 2) без реального Ollama
    orchestrator = Orchestrator(use_fake=True)
    
    # 2. Принимаем ввод от пользователя (Задание 3)
    user_input = input("Введите запрос для ИИ-агентов: ")
    
    # Сохраняем стартовый ввод в общую память оркестратора
    orchestrator.handle_user_input(user_input)
    
    # 3. Демонстрация работы с отдельным агентом (Задание 4)
    # Извлекаем данные, которые оркестратор сохранил в память
    saved_task = orchestrator.get_from_memory("user_initial_input")
    
    if saved_task:
        # Создаем и запускаем нашего тестового агента
        test_agent = TestAgent(name="Agent_Beta")
        agent_result = test_agent.execute(saved_task)
        
        # Оркестратор сохраняет результат работы агента в общую память
        orchestrator.save_to_memory("agent_beta_result", agent_result)
        
        print(f"\n[Оркестратор] Получен и сохранен ответ от Agent_Beta:")
        print(f"-> {agent_result}")
    
    # 4. Проверяем финальное состояние памяти оркестратора
    print("\n=== Итоговое состояние общей памяти ===")
    print(orchestrator.shared_memory)

if __name__ == "__main__":
    main()