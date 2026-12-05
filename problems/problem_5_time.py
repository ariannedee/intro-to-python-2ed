"""
Print the elapsed time
"""
import time

start_time = time.time()

input("Press enter to START the timer: ")
input("Press enter to STOP the timer: ")

end_time = time.time()
elapsed_time = end_time - start_time

print(f"{elapsed_time:.2f}s elapsed")
