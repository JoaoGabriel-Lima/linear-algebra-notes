import numpy as np


def tridiagonalize(A):
    T = np.array(A, dtype=float)
    n = T.shape[0]

    for k in range(n - 2):
        x = T[k + 1:, k].copy()
        norm = np.linalg.norm(x)
        if norm == 0:
            continue

        if x[0] >= 0:
            x[0] += norm
        else:
            x[0] -= norm
        v = x / np.linalg.norm(x)

        T[k + 1:, :] -= 2 * np.outer(v, v @ T[k + 1:, :])
        T[:, k + 1:] -= 2 * np.outer(T[:, k + 1:] @ v, v)

        T[k + 2:, k] = 0
        T[k, k + 2:] = 0

    return T


if __name__ == "__main__":
    A = np.array([[6, 3, 4], [3, 7, 0], [4, 0, 2]])
    T = tridiagonalize(A)
    print("T:\n", T.round(6))
    print("Eigenvalues of A:", np.linalg.eigvalsh(A).round(6))
    print("Eigenvalues of T:", np.linalg.eigvalsh(T).round(6))
