import numpy as np
arr = np.random.randint(1, 101, size=(4, 4))

print("Array:\n", arr)

row_sums = arr.sum(axis=1)
print("\nRow sums:", row_sums)

max_row_index = np.argmax(row_sums)
print("Row with maximum sum (index):", max_row_index)

max_row = arr[max_row_index]
print("Row with maximum sum:", max_row)
