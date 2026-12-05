"""
Number guessing game

You have 3 tries to guess a number between 1 and 20.
"""
import random

def get_guess(answer):
    guess = int(input("Make a guess: "))
    if answer == guess:
        print('Got it!')
        return True
    elif answer > guess:
        print('Higher')
        return False
    elif answer < guess:
        print('Lower')
    return False

def play_game():
    answer = random.randint(1, 20)
    print("I'm thinking of a number between 1 and 20")
    win = False
    for _ in range(3):
        win = get_guess(answer)
        if win:
            break

    if win:
        print('You win!')
    else:
        print('You lose!')


play_game()

