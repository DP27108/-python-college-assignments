# Assignment 04: Matrix addition using NumPy

import numpy as np

try:
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    if rows <= 0 or cols <= 0:
        raise ValueError("Dimensions must be positive.")

    print("Enter elements of Matrix A row-wise:")
    A = np.array([[int(input(f"A[{i + 1}][{j + 1}]: "))
                   for j in range(cols)] for i in range(rows)])

    print("Enter elements of Matrix B row-wise:")
    B = np.array([[int(input(f"B[{i + 1}][{j + 1}]: "))
                   for j in range(cols)] for i in range(rows)])

    print("\nMatrix A:")
    print(A)
    print("\nMatrix B:")
    print(B)
    print("\nA + B:")
    print(A + B)
except ValueError as error:
    print("Invalid input:", error)
