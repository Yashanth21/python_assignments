from util import merge_the_tools

string = input("Enter the string: ")

k = int(input("Enter the value of k: "))

result = merge_the_tools(string, k)

for item in result:
    print(item)