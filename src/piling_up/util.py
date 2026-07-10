from collections import deque


def can_stack(cubes):
    cubes = deque(cubes)
    top = float("inf")

    while cubes:
        if cubes[0] >= cubes[-1]:
            current = cubes.popleft()
        else:
            current = cubes.pop()

        if current > top:
            return "No"

        top = current

    return "Yes"