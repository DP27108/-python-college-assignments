# Assignment 04: Matrix addition using Python lists

def read_matrix(rows, cols, name):
    matrix = []
    print(f"Enter elements of {name}:")
    for i in range(rows):
        row = []
        for j in range(cols):
            value = int(input(f"{name}[{i + 1}][{j + 1}]: "))
            row.append(value)
        matrix.append(row)
    return matrix

def add_matrices(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]

try:
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    if rows <= 0 or cols <= 0:
        raise ValueError("Dimensions must be positive.")

    A = read_matrix(rows, cols, "A")
    B = read_matrix(rows, cols, "B")
    result = add_matrices(A, B)

    print("Matrix A:")
    for row in A:
        print(row)
    print("Matrix B:")
    for row in B:
        print(row)
    print("A + B:")
    for row in result:
        print(row)
except ValueError as error:
    print("Invalid input:", error)
