import numpy as np
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

print("Array A:\n", A)
print("Array B:\n", B)

elementwise = A * B
print("\nElement-wise Product:\n", elementwise)
matrix_product = np.dot(A, B)   
print("\nMatrix Product:\n", matrix_product)
