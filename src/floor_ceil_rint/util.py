import numpy as np

np.set_printoptions(legacy="1.13")


def perform_operations(values):
    array = np.array(values, float)

    floor_result = np.floor(array)
    ceil_result = np.ceil(array)
    rint_result = np.rint(array)

    return floor_result, ceil_result, rint_result