import sys

import numpy as np
from PIL import Image


def svd_approximation(A, eps=0.01):
    if not 0 <= eps <= 1:
        raise ValueError("eps must be between 0 and 1")

    A = np.asarray(A, dtype=float)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    target = (1 - eps) * np.sum(s)
    A_k = np.zeros_like(A)
    total = 0.0
    k = 0

    for i in range(len(s)):
        if total >= target:
            break
        A_k += s[i] * np.outer(U[:, i], Vt[i, :])
        total += s[i]
        k += 1

    return A_k, k


if __name__ == "__main__":
    if len(sys.argv) < 2:
        A = np.array([[100, 100, 0], [100, 100, 0], [0, 0, 2]])
        A_k, k = svd_approximation(A, 0.01)
        print("Components used:", k)
        print("Approximation:\n", A_k.round(6))
    else:
        eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
        image = Image.open(sys.argv[1]).convert("L")
        A_k, k = svd_approximation(image, eps)
        pixels = np.clip(A_k, 0, 255).round().astype("uint8")
        Image.fromarray(pixels).save("approximation.png")
        print("Components used:", k)
        print("Saved approximation.png")
