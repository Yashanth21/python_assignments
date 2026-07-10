import numpy as np


def calculate_statistics(matrix):
    array = np.array(matrix, dtype=int)

    mean_result = np.mean(array, axis=1)
    var_result = np.var(array, axis=0)
    std_result = np.std(array)

    return mean_result, var_result, std_result