from VD_games.cli import welcome_user

ROUNDS_TO_WIN = 3

def play_game(game_module):
    """
    Универсальный движок для запуска игр
    game_module должен содержать:
    - DESCRIPTION: описание игры
    - generate_round(): функция, возвращающая вопрос и правильный ответ
    """
    name = welcome_user()
    print(game_module.DESCRIPTION)
    
    for _ in range(ROUNDS_TO_WIN):
        question, correct_answer = game_module.generate_round()
        print(f"Question: {question}")
        user_answer = input("Your answer: ").strip()
        
        if user_answer == correct_answer:
            print("Correct!")
        else:
            print(f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'.")
            print(f"Let's try again, {name}!")
            return
    
    print(f"Congratulations, {name}!")
