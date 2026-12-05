"""
Quiz game

User will try to get all the answers (e.g. countries that start with V)
If they give up and quit, print the ones that were missed
"""

answers = [
    'Vanuatu',
    'Vatican City',
    'Venezuela',
    'Vietnam',
]

category = 'Country that starts with V'

guessed = []

while True:
    num_left = len(answers) - len(guessed)
    if num_left == 0:
        print('Great job!')
        break

    guess = input(f"Enter a {category.lower()} (q to quit): ")
    if guess.lower() == 'q':
        missed = ', '.join(answers)
        print ('You Missed: ', missed)
        break

    if guess in guessed:
        print('Already guessed')
    elif guess in answers:
        print('Correct!')
        guessed.append(guess)
        answers.remove(guess)
    else:
        print('Try again')