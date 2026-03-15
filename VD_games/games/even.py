import random

DESCRIPTION = 'Answer "yes" if the number is even, otherwise answer "no".'

def generate_round():
    """Генерирует вопрос и правильный ответ для игры 'Чётное число'"""
    number = random.randint(1, 100)
    question = str(number)
    correct_answer = "yes" if number % 2 == 0 else "no"
    return question, correct_answer
