import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))
    print(f"Enter elements for Matrix {name} row-wise:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)
    return np.array(matrix)

def matrix_addition(A, B):
    return A + B

def matrix_subtraction(A, B):
    return A - B

def matrix_multiplication(A, B):
    return np.dot(A, B)

def matrix_transpose(A):
    return A.T

def matrix_determinant(A):
    return np.linalg.det(A)

def main():
    print("=== Matrix Operations Tool ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        A = input_matrix("A")
        B = input_matrix("B")
        print("\nResult (A + B):\n", matrix_addition(A, B))

    elif choice == "2":
        A = input_matrix("A")
        B = input_matrix("B")
        print("\nResult (A - B):\n", matrix_subtraction(A, B))

    elif choice == "3":
        A = input_matrix("A")
        B = input_matrix("B")
        print("\nResult (A × B):\n", matrix_multiplication(A, B))

    elif choice == "4":
        A = input_matrix("A")
        print("\nTranspose of Matrix A:\n", matrix_transpose(A))

    elif choice == "5":
        A = input_matrix("A")
        if A.shape[0] != A.shape[1]:
            print("❌ Determinant can only be calculated for square matrices.")
        else:
            print("\nDeterminant of Matrix A:", matrix_determinant(A))

    elif choice == "0":
        print("Exiting program.")
    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
