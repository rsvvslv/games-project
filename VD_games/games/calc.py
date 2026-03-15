import random

DESCRIPTION = "What is the result of the expression?"

OPERATIONS = [
    ('+', lambda a, b: a + b),
    ('-', lambda a, b: a - b),
    ('*', lambda a, b: a * b),
]

def generate_round():
    """Генерирует вопрос и правильный ответ для игры 'Калькулятор'"""
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    op_symbol, op_func = random.choice(OPERATIONS)
    
    question = f"{a} {op_symbol} {b}"
    correct_answer = str(op_func(a, b))
    
    return question, correct_answer
