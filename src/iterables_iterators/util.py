from itertools import combinations


def calculate_probability(letters, k):
    combinations_list = list(combinations(letters, k))

    total_combinations = len(combinations_list)

    favorable = 0

    for combination in combinations_list:
        if "a" in combination:
            favorable += 1

    probability = favorable / total_combinations

    return probability