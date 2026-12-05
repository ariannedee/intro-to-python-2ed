"""
Convert a temperature from Fahrenheit to Celsius
"""
temp_f = input("Temp in °F: ")
print ("Temp in °F: " + temp_f)

# Calculate it in Celsius
temp_c = float(temp_f) - 32 * (5 / 9)
print("Temp in °C: " + str(temp_c))
print("Temp in °C: {} Example")
print("Temp in °C: {}".format(str(round(temp_c, 2))))
print ("#\n#\n#\nPrint(f example:")
print(f"Temp in °C: {round(temp_c, 2)}")
#
#
# This example was me going off roading fron the actual course
shakespeare = "All the world\'s a stage\" — As You Like It ⁠".split()
names = ['Alice', 'Bob', 'Charlie']
for phrase in shakespeare:
    print(phrase)