# Projections and Approximation

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/03-projections-and-approximation/projections_and_approximation.ipynb)

## 1. Best approximation in a subspace

**Problem.** Write a program that maps a vector $x\in\mathbb{R}^n$ to its approximation $\tilde x$ in a subspace $\mathcal{U}\subset\mathbb{R}^n$. The program receives $x$ and a basis $B$ of $\mathcal{U}$, and returns $[\tilde x]_B\in\mathbb{R}^k$, where $k=\dim\mathcal{U}$.

**Solution.** Code: [`code/best_approximation.py`](code/best_approximation.py).

Put the vectors of $B$ in the columns of a matrix $A$. The best approximation $\tilde x = Ac$ is the one whose error $x-\tilde x$ is orthogonal to $\mathcal{U}$, which gives the normal equations

$$
A^TA\,c = A^Tx .
$$

Since $B$ is a basis, the columns of $A$ are linearly independent, $A^TA$ is invertible and the system has a unique solution $c=[\tilde x]_B$.

Example:

$$
x=\begin{pmatrix}2\\3\\8\end{pmatrix},\quad
B=\left\{\begin{pmatrix}1\\0\\1\end{pmatrix},\begin{pmatrix}0\\1\\1\end{pmatrix}\right\}
\quad\Longrightarrow\quad
[\tilde x]_B=\begin{pmatrix}3\\4\end{pmatrix},\quad
\tilde x=\begin{pmatrix}3\\4\\7\end{pmatrix}.
$$

---

## 2. Sparse approximation in the Haar wavelet basis

**Problem.** Write a program that approximates a vector $x\in\mathbb{R}^n$ by keeping only the $k$ largest coefficients (in absolute value) of $[x]_H$, where $H$ is the Haar wavelet basis of $\mathbb{R}^n$. Here $k<n$ is an input parameter and $n$ is a power of 2.

**Solution.** Code: [`code/haar_approximation.py`](code/haar_approximation.py).

The basis is built column by column: the first vector is constant, and the next ones are differences between the two halves of blocks that get smaller at each level. For $\mathbb{R}^4$,

$$
H=\begin{pmatrix}
1 & 1 & 1 & 0\\
1 & 1 & -1 & 0\\
1 & -1 & 0 & 1\\
1 & -1 & 0 & -1
\end{pmatrix}.
$$

The columns are orthogonal but not all unit vectors, so each coefficient is

$$
c_i=\frac{\langle x,h_i\rangle}{\|h_i\|^2}.
$$

Keep the $k$ coefficients with the largest $|c_i|$, set the others to zero and map back with $\tilde x = H\tilde c$.

Example: for $x=(9,7,5,3)^T$, $[x]_H=(6,2,1,1)^T$. With $k=2$ we keep 6 and 2:

$$
[\tilde x]_H=(6,2,0,0)^T,\qquad \tilde x=(8,8,4,4)^T .
$$
