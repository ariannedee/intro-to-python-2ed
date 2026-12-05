"""
Mad Libs
"""

# Todo: prompt the user to provide the missing words
colour = input("Colour: ")
adjective = input("Adjective: ")

## STYLE #1
text = """
Roses are {colour},
Violets are blue,
Sugar is {adjective},
And so are you!
"""
# Todo: print the final text
print("Original " + text.format(adjective=adjective, colour=colour))

## STYLE #2
text = """
Roses are {1},
Violets are blue,
Sugar is {0},
And so are you!
"""
# Todo: print the final text
print("Original " + text.format(adjective,colour))

## STYLE #3
print ("\nAI Copy and Paste text")
text = f"""
Roses are {colour},
Violets are blue,
Sugar is {adjective},
And so are you!
"""
print(text)
