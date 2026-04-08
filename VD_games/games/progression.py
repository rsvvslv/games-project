import random

DESCRIPTION = "What number is missing in the progression?"

def generate_round():
    """Генерирует вопрос и правильный ответ для игры 'Арифметическая прогрессия'"""
    # Генерируем параметры прогрессии
    length = random.randint(5, 10)  # длина от 5 до 10
    start = random.randint(1, 20)   # первый элемент
    step = random.randint(1, 10)    # шаг прогрессии
    
    # Создаем полную прогрессию
    progression = []
    for i in range(length):
        progression.append(start + i * step)
    
    # Выбираем случайную позицию для пропуска
    hidden_index = random.randint(0, length - 1)
    correct_answer = str(progression[hidden_index])
    
    # Создаем строку с пропуском (..)
    display_progression = []
    for i, num in enumerate(progression):
        if i == hidden_index:
            display_progression.append("..")
        else:
            display_progression.append(str(num))
    
    question = " ".join(display_progression)
    
    return question, correct_answer
