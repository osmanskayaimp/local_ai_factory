# agents/test_agent.py

class TestAgent:
    def __init__(self, name: str = "Agent_Alpha"):
        self.name = name

    def execute(self, task_description: str) -> str:
        """Логика работы агента-заглушки"""
        # Имитируем «размышления» агента
        print(f"[{self.name}] В процессе обработки задачи...")
        
        # Возвращаем форматированный ответ
        return f"Результат от {self.name}: Успешно обработан запрос '{task_description}'"
