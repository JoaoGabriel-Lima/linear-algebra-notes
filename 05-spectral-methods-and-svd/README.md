# Spectral Methods and the SVD

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JoaoGabriel-Lima/linear-algebra-notes/blob/main/05-spectral-methods-and-svd/spectral_methods_and_svd.ipynb)

## 1. Image compression with the SVD

**Problem.** A grayscale image can be represented by a matrix $A\in\mathbb{R}^{m\times n}$. Approximate it by its first $k$ principal components, where $k$ is the smallest integer that satisfies

$$
\frac{\sum_{i=0}^{k-1}\sigma_i}{\sum_{i=0}^{\operatorname{rank}(A)-1}\sigma_i}\;\ge\;1-\epsilon ,
$$

$\sigma_i$ are the singular values of $A$ and $\epsilon\in[0,1]$ is a tolerance (for example, $\epsilon=0.01$).

**Solution.** Code: [`code/svd_image_compression.py`](code/svd_image_compression.py).

`np.linalg.svd` gives $A=U\Sigma V^T$ with the singular values in decreasing order. Starting from the zero matrix, add one rank-one term at a time while accumulating the singular values, and stop as soon as the sum reaches $(1-\epsilon)$ times the total. For a non-zero matrix this gives the smallest $k$ that meets the criterion:

$$
A_k=\sum_{i=0}^{k-1}\sigma_i\,u_i\,v_i^T .
$$

Example: the singular values of the matrix below are 200, 2 and 0. With $\epsilon=0.01$ one term is enough, since $200/202>0.99$:

$$
A=\begin{pmatrix}100&100&0\\100&100&0\\0&0&2\end{pmatrix},\qquad
A_1=\begin{pmatrix}100&100&0\\100&100&0\\0&0&0\end{pmatrix}.
$$

Run on an image with `python code/svd_image_compression.py image.png 0.01`. It saves `approximation.png`.

---

## 2. Householder tridiagonalization

**Problem.** Implement the tridiagonalization of real symmetric matrices using Householder reflectors.

**Solution.** Code: [`code/householder_tridiagonalization.py`](code/householder_tridiagonalization.py).

For column $k$, let $x$ be the entries below the diagonal. A reflector sends $x$ to a multiple of $e_0$. When $x\ne 0$, choose $\alpha$ with $|\alpha|=\|x\|$ and the sign opposite to $x_0$ (using $-\|x\|$ when $x_0=0$), to avoid cancellation, and set

$$
v=\frac{x-\alpha e_0}{\|x-\alpha e_0\|},\qquad H=I-2vv^T .
$$

If $x=0$ the step is skipped. The reflector is applied to the trailing block from index $k+1$, first to the rows and then to the columns, which is the same as $T\leftarrow\widehat H\,T\,\widehat H$, where $\widehat H$ acts as the identity on the first $k+1$ indices. Multiplying on the left zeros column $k$ below the first subdiagonal; multiplying on the right does the same for row $k$ and keeps the matrix symmetric. Since $\widehat H$ is orthogonal, the eigenvalues are preserved.

Example:

$$
A=\begin{pmatrix}6&3&4\\3&7&0\\4&0&2\end{pmatrix},\qquad
T=\begin{pmatrix}6&-5&0\\-5&3.8&2.4\\0&2.4&5.2\end{pmatrix}.
$$

---

## 3. Solving a singular symmetric system with the spectral decomposition

**Problem.** Let $A\in\mathbb{R}^{n\times n}$ be symmetric with $\operatorname{rank}(A)<n$, and let $b\in\mathcal{C}(A)$. Show that the spectral decomposition of $A$ can be used to find a solution of $Ax=b$.

**Solution.** Code: [`code/spectral_solve.py`](code/spectral_solve.py).

By the spectral theorem, $A=V\Lambda V^T$ with $V$ orthogonal and $\Lambda$ diagonal. With $y=V^Tx$ and $c=V^Tb$, the system $Ax=b$ becomes

$$
\Lambda y=c ,
$$

that is, $\lambda_i y_i=c_i$ for each $i$.

Since $b\in\mathcal{C}(A)$, $b=Az$ for some $z$, so $c=V^TAz=\Lambda V^Tz$. Hence $c_i=0$ whenever $\lambda_i=0$, and we can choose $y_i=0$ there:

$$
y_i=\begin{cases}
c_i/\lambda_i, & \lambda_i\ne 0,\\
0, & \lambda_i=0.
\end{cases}
$$

Going back, $x=Vy$ is a solution, since $Ax=V\Lambda y=Vc=b$. The coordinates attached to zero eigenvalues could take any value without changing $Ax$; setting them to zero gives the solution with the smallest norm.

Example: $A=\begin{pmatrix}2&1&1\\1&2&-1\\1&-1&2\end{pmatrix}$ has rank 2. For $b=(4,2,2)^T$ the code returns $x=(4/3,\,2/3,\,2/3)^T$.
