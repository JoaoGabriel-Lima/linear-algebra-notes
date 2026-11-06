# Matrix Factorizations

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/04-matrix-factorizations/matrix_factorizations.ipynb)

## 1. QR factorization with modified Gram–Schmidt

**Problem.** Implement the QR factorization of $A\in\mathbb{R}^{m\times n}$ using the modified Gram–Schmidt process. The result should be $Q\in\mathbb{R}^{m\times r}$ and $R\in\mathbb{R}^{r\times n}$, where $r=\operatorname{rank}(A)$.

**Solution.** Code: [`code/qr_modified_gram_schmidt.py`](code/qr_modified_gram_schmidt.py).

At each step, normalize the next column that has not been discarded and immediately remove its projection from all the following columns, using the columns as they have already been updated:

$$
q_r=\frac{v_k}{\|v_k\|},\qquad
r_{rj}=q_r^Tv_j,\qquad
v_j\leftarrow v_j-r_{rj}\,q_r .
$$

If a column has norm $\le 10^{-12}$ it is treated as zero and no new column of $Q$ is created, which avoids normalizing round-off noise. This way $Q$ ends up with $r$ orthonormal columns and $R$ with $r$ rows, where $r$ is the numerical rank.

Example: the third column is the sum of the first two, so $r=2$:

$$
A=\begin{pmatrix}1&1&2\\0&1&1\\0&0&0\end{pmatrix},\qquad
Q=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix},\qquad
R=\begin{pmatrix}1&1&2\\0&1&1\end{pmatrix}.
$$

---

## 2. LU factorization with partial pivoting

**Problem.** Implement the LU factorization of $A\in\mathbb{R}^{m\times n}$ with partial (row) pivoting. The result should be $P\in\mathbb{R}^{m\times m}$, $L\in\mathbb{R}^{m\times m}$ and $U\in\mathbb{R}^{m\times n}$, with $PA=LU$.

**Solution.** Code: [`code/lu_partial_pivoting.py`](code/lu_partial_pivoting.py).

In each column $k$, pick the entry with the largest absolute value on or below the diagonal, swap its row with row $k$ and record the swap in $P$. The multipliers already stored in the previous columns of $L$ are swapped too. Then eliminate:

$$
\ell_{ik}=\frac{u_{ik}}{u_{kk}},\qquad
U_{i,:}\leftarrow U_{i,:}-\ell_{ik}\,U_{k,:}.
$$

If the largest entry is $\le 10^{-12}$ in absolute value, the column is skipped to avoid dividing by a value that is numerically zero.

Example:

$$
A=\begin{pmatrix}0&2\\1&3\\2&4\end{pmatrix},\quad
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\quad
L=\begin{pmatrix}1&0&0\\0&1&0\\\tfrac12&\tfrac12&1\end{pmatrix},\quad
U=\begin{pmatrix}2&4\\0&2\\0&0\end{pmatrix}.
$$

---

## 3. LU factorization with full pivoting

**Problem.** Implement the LU factorization of $A\in\mathbb{R}^{m\times n}$ with full pivoting. The result should be $P\in\mathbb{R}^{m\times m}$, $Q\in\mathbb{R}^{n\times n}$, $L\in\mathbb{R}^{m\times m}$ and $U\in\mathbb{R}^{m\times n}$, with $PAQ=LU$.

**Solution.** Code: [`code/lu_full_pivoting.py`](code/lu_full_pivoting.py).

Same idea as partial pivoting, but the pivot is the entry with the largest absolute value in the whole remaining submatrix. Its row and column are swapped into the pivot position: row swaps go into $P$ and column swaps into $Q$. Elimination then proceeds as before. If every entry of the remaining submatrix is $\le 10^{-12}$ in absolute value, the process stops.

Example, with the same $A$ as above:

$$
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\quad
Q=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
L=\begin{pmatrix}1&0&0\\\tfrac12&1&0\\\tfrac34&\tfrac12&1\end{pmatrix},\quad
U=\begin{pmatrix}4&2\\0&-1\\0&0\end{pmatrix}.
$$

---

## 4. LDLᵀ factorization

**Problem.** Implement the $LDL^T$ factorization ("Cholesky without square roots") of a symmetric positive definite $A\in\mathbb{R}^{n\times n}$. The result should be $L\in\mathbb{R}^{n\times n}$ and $D$, stored as the array of its diagonal.

**Solution.** Code: [`code/ldlt.py`](code/ldlt.py).

Start with $L=I$ and a copy $V$ of $A$. At step $k$, store the pivot in $D$, compute the multipliers and update the lower triangle that is still left:

$$
d_k=v_{kk},\qquad
\ell_{ik}=\frac{v_{ik}}{d_k},\qquad
v_{ij}\leftarrow v_{ij}-\ell_{ik}\,\ell_{jk}\,d_k,\quad i\ge j>k .
$$

Because $A$ is symmetric, only the lower triangle is needed. Because $A$ is positive definite, every $d_k$ is positive, and no square roots are computed.

Example:

$$
A=\begin{pmatrix}4&2&2\\2&3&1\\2&1&2\end{pmatrix},\quad
L=\begin{pmatrix}1&0&0\\\tfrac12&1&0\\\tfrac12&0&1\end{pmatrix},\quad
D=\operatorname{diag}(4,2,1).
$$
