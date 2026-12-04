import numpy as np


def spectral_solve(A, b, tol=1e-10):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    eigenvalues, V = np.linalg.eigh(A)
    c = V.T @ b
    y = np.zeros_like(c)
    nonzero = np.abs(eigenvalues) > tol * max(1.0, np.max(np.abs(eigenvalues)))
    y[nonzero] = c[nonzero] / eigenvalues[nonzero]
    return V @ y


if __name__ == "__main__":
    A = np.array([[2, 1, 1], [1, 2, -1], [1, -1, 2]])
    b = A @ np.array([1, 1, 1])
    x = spectral_solve(A, b)
    print("rank(A):", np.linalg.matrix_rank(A))
    print("x:", x.round(6))
    print("A @ x:", (A @ x).round(6))
    print("b:", b)
