"""
Time target game
"""
import time

def time_game(target_seconds):
    # Todo: Create a function that runs a time target game
    # Example output:

    input(f"{target_seconds}s  test. Hit ENTER to start")
    start = time.time()

    input("Hit ENTER to stop")
    end = time.time()
    duration = end- start
    difference = target_seconds - duration
    print(f"{round(duration, 3)}s")
    print (f"You were {difference:.3}s off")
    # You were 0.211s off

# Todo: get random number of seconds

# Todo: run game 3 times
time_game(4)
time_game(3)
time_game(2)
