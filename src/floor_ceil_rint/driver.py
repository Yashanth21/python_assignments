from util import perform_operations

values = list(map(float, input("Enter the array elements: ").split()))

floor_result, ceil_result, rint_result = perform_operations(values)

print(floor_result)
print(ceil_result)
print(rint_result)