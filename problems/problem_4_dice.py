"""
Simulate rolling 2 dice
"""
import random

# Todo: Get two random integers between 1 and 6 (inclusive)
dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

print("You rolled a {} and {} (total: {})".format(dice1, dice2, dice1 + dice2))