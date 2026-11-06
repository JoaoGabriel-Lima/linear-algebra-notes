import numpy as np


def qr(A, tol=1e-12):
    V = np.array(A, dtype=float)
    m, n = V.shape
    Q = np.zeros((m, min(m, n)))
    R = np.zeros((min(m, n), n))
    r = 0

    for k in range(n):
        if r == min(m, n):
            break
        norm = np.linalg.norm(V[:, k])
        if norm <= tol:
            continue

        Q[:, r] = V[:, k] / norm
        R[r, k] = norm
        for j in range(k + 1, n):
            R[r, j] = Q[:, r] @ V[:, j]
            V[:, j] -= R[r, j] * Q[:, r]
        r += 1

    return Q[:, :r], R[:r, :]


if __name__ == "__main__":
    A = np.array([[1, 1, 2], [0, 1, 1], [0, 0, 0]])
    Q, R = qr(A)
    print("Q:\n", Q)
    print("R:\n", R)
    print("Q @ R:\n", Q @ R)
