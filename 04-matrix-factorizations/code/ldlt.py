import numpy as np


def ldlt(A):
    V = np.array(A, dtype=float)
    n = V.shape[0]
    L = np.eye(n)
    D = np.zeros(n)

    for k in range(n):
        D[k] = V[k, k]
        for i in range(k + 1, n):
            L[i, k] = V[i, k] / D[k]
        for i in range(k + 1, n):
            for j in range(k + 1, i + 1):
                V[i, j] -= L[i, k] * L[j, k] * D[k]

    return L, D


if __name__ == "__main__":
    A = np.array([[4, 2, 2], [2, 3, 1], [2, 1, 2]])
    L, D = ldlt(A)
    print("L:\n", L)
    print("Diagonal of D:", D)
    print("L @ diag(D) @ L.T:\n", L @ np.diag(D) @ L.T)
