import random
import math

DESCRIPTION = "Find the greatest common divisor of given numbers."

def generate_round():
    """Генерирует вопрос и правильный ответ для игры 'НОД'"""
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    
    question = f"{a} {b}"
    correct_answer = str(math.gcd(a, b))
    
    return question, correct_answer
