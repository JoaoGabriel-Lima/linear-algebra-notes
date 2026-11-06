import numpy as np


def lu_partial_pivoting(A, tol=1e-12):
    U = np.array(A, dtype=float)
    m, n = U.shape
    P = np.eye(m)
    L = np.eye(m)

    for k in range(min(m, n)):
        p = k + np.argmax(np.abs(U[k:, k]))
        if abs(U[p, k]) <= tol:
            continue

        U[[k, p], :] = U[[p, k], :]
        P[[k, p], :] = P[[p, k], :]
        L[[k, p], :k] = L[[p, k], :k]

        for i in range(k + 1, m):
            L[i, k] = U[i, k] / U[k, k]
            U[i, k:] -= L[i, k] * U[k, k:]
            U[i, k] = 0

    return P, L, U


if __name__ == "__main__":
    A = np.array([[0, 2], [1, 3], [2, 4]])
    P, L, U = lu_partial_pivoting(A)
    print("P:\n", P)
    print("L:\n", L)
    print("U:\n", U)
    print("P @ A:\n", P @ A)
    print("L @ U:\n", L @ U)
