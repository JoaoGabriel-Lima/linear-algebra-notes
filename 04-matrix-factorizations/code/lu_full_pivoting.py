import numpy as np


def lu_full_pivoting(A, tol=1e-12):
    U = np.array(A, dtype=float)
    m, n = U.shape
    P = np.eye(m)
    Q = np.eye(n)
    L = np.eye(m)

    for k in range(min(m, n)):
        p, q = np.unravel_index(np.argmax(np.abs(U[k:, k:])), U[k:, k:].shape)
        p += k
        q += k
        if abs(U[p, q]) <= tol:
            break

        U[[k, p], :] = U[[p, k], :]
        P[[k, p], :] = P[[p, k], :]
        L[[k, p], :k] = L[[p, k], :k]
        U[:, [k, q]] = U[:, [q, k]]
        Q[:, [k, q]] = Q[:, [q, k]]

        for i in range(k + 1, m):
            L[i, k] = U[i, k] / U[k, k]
            U[i, k:] -= L[i, k] * U[k, k:]
            U[i, k] = 0

    return P, Q, L, U


if __name__ == "__main__":
    A = np.array([[0, 2], [1, 3], [2, 4]])
    P, Q, L, U = lu_full_pivoting(A)
    print("P:\n", P)
    print("Q:\n", Q)
    print("L:\n", L)
    print("U:\n", U)
    print("P @ A @ Q:\n", P @ A @ Q)
    print("L @ U:\n", L @ U)
