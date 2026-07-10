import numpy as np


def find_max_of_min(matrix):
    array = np.array(matrix, dtype=int)

    minimum = np.min(array, axis=1)

    maximum = np.max(minimum)

    return int(maximum)