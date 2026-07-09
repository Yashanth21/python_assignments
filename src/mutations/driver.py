from util import mutate_string

string = input("Enter the string: ")

position, character = input("Enter position and character: ").split()

position = int(position)

result = mutate_string(string, position, character)

print("Modified string:", result)