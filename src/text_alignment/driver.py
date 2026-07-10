from util import generate_logo

thickness = int(input("Enter thickness: "))

logo = generate_logo(thickness)

for line in logo:
    print(line)