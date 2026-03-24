import numpy as np

print("=== MULTIPLICACIÓN DE MATRICES ===")

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print("1:", np.dot(A, B))

C = np.array([[0, 1], [2, 3]])
D = np.array([[1, 2], [3, 4]])
print("2:", np.dot(C, D))

E = np.array([[1, 0], [0, 1]])
F = np.array([[5, 6], [7, 8]])
print("3:", np.dot(E, F))
