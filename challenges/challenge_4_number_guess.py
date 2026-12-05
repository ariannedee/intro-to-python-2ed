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

def play_game(num_guesses ):
    answer = random.randint(1, 20)
    print("I'm thinking of a number between 1 and 20")
    win = False
    for _ in range(num_guesses):
        win = get_guess(answer)
        if win:
            break

    if win:
        print('You win!')
    else:
        print(f'You lose! The number was  {answer}' )



def play_game_while_loop (num_guesses ):
    answer = random.randint(1, 20)
    print("I'm thinking of a number between 1 and 20")
    win = False
    num_guesses_left = num_guesses
    while num_guesses_left > 0:
        suffix = '' if num_guesses_left == 1 else 'es'
        print(f"You have {num_guesses_left} guess{suffix} left")

        guess = get_guess(answer)
        num_guesses_left -= 1

        if guess == True:
            win = True
            break

    if win:
        print('You win!')
    else:
        print(f'You lose! The number was  {answer}' )


num_guesses = 4
# play_game(num_guesses)
play_game_while_loop(num_guesses)

