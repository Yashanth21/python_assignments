import numpy as np


def find_determinant(matrix):
    array = np.array(matrix, dtype=float)

    determinant = np.linalg.det(array)

    return round(float(determinant), 2)