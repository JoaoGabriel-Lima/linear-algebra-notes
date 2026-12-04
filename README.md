# Linear Algebra Notes

Personal notes from my study of computational linear algebra: worked exercises with proofs, plus Python implementations of the main numerical algorithms.

Each folder covers one topic. Exercises have a short problem statement followed by the solution, written in Markdown with LaTeX. Implementations live in each topic's `code/` folder and use NumPy (plus Pillow for images), and topics with code include a notebook that runs in Google Colab.

## Topics

| Topic | Exercises | Notebook |
| --- | --- | --- |
| [Vector Spaces and Linear Maps](01-vector-spaces-and-linear-maps) | Linearity of a smoothing operator, an affine cipher over F₂, minimal dependent subsets | — |
| [Orthogonality](02-orthogonality) | Orthogonal bases, C(A) ⟂ N(Aᵀ), length-preserving matrices | — |
| [Projections and Approximation](03-projections-and-approximation) | Least-squares projection onto a subspace, Haar wavelet compression | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/03-projections-and-approximation/projections_and_approximation.ipynb) |
| [Matrix Factorizations](04-matrix-factorizations) | QR (modified Gram–Schmidt), LU with partial and full pivoting, LDLᵀ | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/04-matrix-factorizations/matrix_factorizations.ipynb) |
| [Spectral Methods and the SVD](05-spectral-methods-and-svd) | SVD image compression, Householder tridiagonalization, spectral solution of singular systems | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/05-spectral-methods-and-svd/spectral_methods_and_svd.ipynb) |

## Running the code

```bash
pip install numpy pillow
python 03-projections-and-approximation/code/best_approximation.py
```
