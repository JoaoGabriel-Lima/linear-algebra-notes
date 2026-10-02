import numpy as np


def coordinates_in_basis(x, basis):
    x = np.asarray(x, dtype=float)
    A = np.asarray(basis, dtype=float).T
    return np.linalg.solve(A.T @ A, A.T @ x)


if __name__ == "__main__":
    x = [2, 3, 8]
    basis = [[1, 0, 1], [0, 1, 1]]
    c = coordinates_in_basis(x, basis)
    print("Coordinates in B:", c)
    print("Approximation:", np.asarray(basis).T @ c)
