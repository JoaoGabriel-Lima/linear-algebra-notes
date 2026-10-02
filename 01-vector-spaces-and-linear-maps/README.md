# Vector Spaces and Linear Maps

## 1. A smoothing operator on a discrete signal

**Problem.** Let $f:\tau\to\mathbb{R}$ be a signal (time series), where $\tau$ is a finite set of time instants. Define $T(f):\tau\to\mathbb{R}$ by

$$
T(f)_0 = f_0,\qquad
T(f)_i = \frac{1}{4}\left(f_{i-1} + 2f_i + f_{i+1}\right),\quad i\in\{1,\dots,|\tau|-2\},\qquad
T(f)_{|\tau|-1} = f_{|\tau|-1}.
$$

1. Is $T$ a linear transformation?
2. Can $T$ be written as a matrix–vector product? If so, find the matrix.

**Solution.**

*(a)* Let $f,g:\tau\to\mathbb{R}$ and $\alpha,\beta\in\mathbb{R}$. At $i=0$,

$$
T(\alpha f+\beta g)_0 = \alpha f_0+\beta g_0 = \alpha T(f)_0+\beta T(g)_0 .
$$

For $i\in\{1,\dots,|\tau|-2\}$,

$$
\begin{aligned}
T(\alpha f+\beta g)_i
&= \frac{1}{4}\Big((\alpha f+\beta g)_{i-1} + 2(\alpha f+\beta g)_i + (\alpha f+\beta g)_{i+1}\Big)\\
&= \frac{1}{4}\Big[\alpha\,(f_{i-1}+2f_i+f_{i+1}) + \beta\,(g_{i-1}+2g_i+g_{i+1})\Big]\\
&= \alpha T(f)_i+\beta T(g)_i .
\end{aligned}
$$

The last index behaves like the first one. Hence $T(\alpha f+\beta g)=\alpha T(f)+\beta T(g)$, so $T$ is linear.

*(b)* Yes. With $n=|\tau|$, identify $f$ with the vector $(f_0,f_1,\dots,f_{n-1})^T$. Then $T(f)=Af$ with

$$
A=
\begin{bmatrix}
1 & 0 & 0 & 0 & \cdots & 0 & 0 & 0\\
\tfrac14 & \tfrac12 & \tfrac14 & 0 & \cdots & 0 & 0 & 0\\
0 & \tfrac14 & \tfrac12 & \tfrac14 & \cdots & 0 & 0 & 0\\
\vdots & & \ddots & \ddots & \ddots & & & \vdots\\
0 & 0 & 0 & 0 & \cdots & \tfrac14 & \tfrac12 & \tfrac14\\
0 & 0 & 0 & 0 & \cdots & 0 & 0 & 1
\end{bmatrix},
\qquad
Af=
\begin{bmatrix}
f_0\\
\tfrac14(f_0+2f_1+f_2)\\
\vdots\\
\tfrac14(f_{n-3}+2f_{n-2}+f_{n-1})\\
f_{n-1}
\end{bmatrix}.
$$

---

## 2. A bit-permutation cipher over $\mathbb{F}_2$

**Problem.** Consider the field $\mathbb{K}=\{0,1\}$ with addition and multiplication taken mod 2. A 32-bit message $p\in\mathbb{K}^{32}$ is encrypted using a list $L$ that contains each integer from 0 to 31 in some order:

1. permute the bits of $p$ according to $L$: $\hat p_i = p_{L_i}$;
2. add the key $k\in\mathbb{K}^{32}$, defined by $k_i = L_i \bmod 2$, to obtain the ciphertext $c=\hat p + k$.

Show that, for a fixed $L$, this scheme is an affine transformation. Then think about how secure it is when an attacker does not know $L$.

**Solution.** For a fixed $L$, the first step only reorders the bits of $p$, so it is given by a permutation matrix $P_L$:

$$
\hat p = P_L\,p .
$$

The key is also fixed once $L$ is fixed, since $k_i = L_i \bmod 2$. Adding it gives

$$
c = P_L\,p + k .
$$

An affine map has the form $F(x)=Ax+b$, with a linear part $A$ and a constant vector $b$. Here $A=P_L$ and $b=k$, so the scheme is affine.

*On security.* The scheme only reorders bits and flips a fixed pattern of them. It is deterministic: the same message always produces the same ciphertext. Every ciphertext bit depends on a single plaintext bit, and the structure is affine. So an attacker who collects enough message/ciphertext pairs, or even just ciphertexts with recognizable structure, can recover the permutation and the key pattern. The scheme is not secure.

---

## 3. Minimal linearly dependent subsets

**Problem.** Let $\mathcal{V}=\{v_0,v_1,\dots,v_{m-1}\}\subset\mathbb{R}^n$ be a linearly dependent set that does not contain the zero vector. Show that there is a minimal linearly dependent subset $\mathcal{U}\subseteq\mathcal{V}$: removing any vector from $\mathcal{U}$ leaves a linearly independent set.

**Solution.** $\mathcal{V}$ is finite and linearly dependent, so the family of its linearly dependent subsets is non-empty and finite. Pick one with the smallest number of vectors and call it $\mathcal{U}$.

If removing some vector from $\mathcal{U}$ left a set that was still dependent, that set would be a dependent subset of $\mathcal{V}$ with fewer vectors than $\mathcal{U}$, which contradicts the choice of $\mathcal{U}$. So removing any vector from $\mathcal{U}$ leaves a linearly independent set, and $\mathcal{U}$ is the minimal subset we wanted.
