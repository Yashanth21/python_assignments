def seclargest(lst):
    unique = list(sorted(set(lst)))
    return unique[-2]