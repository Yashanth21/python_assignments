def calculate_happiness(arr, set_a, set_b):
    happiness = 0

    for value in arr:
        if value in set_a:
            happiness += 1
        elif value in set_b:
            happiness -= 1

    return happiness