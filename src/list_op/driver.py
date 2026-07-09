import util

lst = []

n = int(input())

for _ in range(n):
    command = input().split()

    if command[0] == "insert":
        util.insert_element(lst, int(command[1]), int(command[2]))

    elif command[0] == "append":
        util.append_element(lst, int(command[1]))

    elif command[0] == "remove":
        util.remove_element(lst, int(command[1]))

    elif command[0] == "sort":
        util.sort_list(lst)

    elif command[0] == "pop":
        util.pop_element(lst)

    elif command[0] == "reverse":
        util.reverse_list(lst)

    elif command[0] == "print":
        util.print_list(lst)