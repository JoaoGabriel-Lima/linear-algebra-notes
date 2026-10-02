import numpy as np


def haar_basis(n):
    H = np.zeros((n, n))
    H[:, 0] = 1
    column = 1
    size = n

    while size > 1:
        half = size // 2
        for start in range(0, n, size):
            H[start:start + half, column] = 1
            H[start + half:start + size, column] = -1
            column += 1
        size = half

    return H


def haar_approximation(x, k):
    x = np.asarray(x, dtype=float)
    H = haar_basis(len(x))
    c = (H.T @ x) / np.sum(H * H, axis=0)
    largest = np.argsort(np.abs(c))[-k:]
    c_kept = np.zeros(len(x))
    c_kept[largest] = c[largest]
    return H @ c_kept


if __name__ == "__main__":
    x = [9, 7, 5, 3]
    k = 2
    print("Original:", x)
    print("Approximation:", haar_approximation(x, k))
