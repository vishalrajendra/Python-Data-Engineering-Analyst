import numpy as np
float_array = np.array([[1.7, 2.9, 3.5],
                        [4.8, 5.2, 6.9]], dtype=float)

print("Original Float Array:")
print(float_array)

int_array = float_array.astype(np.int64)

print("\nArray (truncated):")
print(int_array)
