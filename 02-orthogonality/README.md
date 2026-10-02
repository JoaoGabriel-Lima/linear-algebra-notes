# Orthogonality

## 1. Orthogonal sets are bases

**Problem.** Two vectors $x,y\in\mathbb{R}^n$ are orthogonal if $\langle x,y\rangle=0$. Prove that a set of $n$ non-zero, pairwise orthogonal vectors $\{v_0,v_1,\dots,v_{n-1}\}\subset\mathbb{R}^n$ is a basis of $\mathbb{R}^n$.

**Solution.** Suppose

$$
a_0v_0+a_1v_1+\cdots+a_{n-1}v_{n-1}=0 .
$$

Take the inner product of both sides with any $v_j$:

$$
\left\langle a_0v_0+\cdots+a_{n-1}v_{n-1},\,v_j\right\rangle=\langle 0,v_j\rangle=0 .
$$

Since $\langle v_i,v_j\rangle=0$ for $i\neq j$, only one term survives:

$$
a_j\langle v_j,v_j\rangle=0 .
$$

Because $v_j\neq 0$, we have $\langle v_j,v_j\rangle=\|v_j\|^2>0$, so $a_j=0$. This holds for every $j$, so the vectors are linearly independent. Any $n$ linearly independent vectors in $\mathbb{R}^n$ form a basis.

---

## 2. The column space is orthogonal to the left null space

**Problem.** Let $A\in\mathbb{R}^{m\times n}$. Show that $\mathcal{C}(A)$ is orthogonal to $\mathcal{N}(A^T)$, and that $\mathcal{C}(A)+\mathcal{N}(A^T)=\mathbb{R}^m$.

Two subspaces $\mathcal{U}$ and $\mathcal{V}$ are orthogonal if $\langle u,v\rangle=0$ for all $u\in\mathcal{U}$ and $v\in\mathcal{V}$, and $\mathcal{U}+\mathcal{V}=\{u+v \mid u\in\mathcal{U},\,v\in\mathcal{V}\}$.

**Solution.** Let $u\in\mathcal{C}(A)$, so $u=Ax$ for some $x\in\mathbb{R}^n$. Let $v\in\mathcal{N}(A^T)$, so $A^Tv=0$. Then

$$
\langle u,v\rangle=\langle Ax,v\rangle=(Ax)^Tv=x^TA^Tv=x^T0=0 .
$$

So $\mathcal{C}(A)\perp\mathcal{N}(A^T)$.

For the second part, let $r=\operatorname{rank}(A)$. Then $\dim\mathcal{C}(A)=r$. Since $\operatorname{rank}(A^T)=r$, the rank–nullity theorem gives $\dim\mathcal{N}(A^T)=m-r$.

Orthogonal subspaces share only the zero vector (if $w$ lies in both, then $\langle w,w\rangle=0$). Therefore

$$
\dim\big(\mathcal{C}(A)+\mathcal{N}(A^T)\big)=r+(m-r)=m .
$$

A subspace of $\mathbb{R}^m$ with dimension $m$ is $\mathbb{R}^m$ itself, so $\mathcal{C}(A)+\mathcal{N}(A^T)=\mathbb{R}^m$.

---

## 3. Matrices with orthonormal columns preserve length

**Problem.** Let $A\in\mathbb{R}^{m\times n}$ have orthonormal columns. Show that

1. $\|Ax\|=\|x\|$ for all $x\in\mathbb{R}^n$;
2. $\|A^Ty\|=\|y\|$ for all $y\in\mathcal{C}(A)$.

**Solution.**

*(a)* The columns of $A$ are orthonormal, so $A^TA=I$: inner products between different columns are 0 and each column has inner product 1 with itself. Hence

$$
\|Ax\|^2=(Ax)^T(Ax)=x^TA^TAx=x^Tx=\|x\|^2 ,
$$

and since norms are non-negative, $\|Ax\|=\|x\|$.

*(b)* If $y\in\mathcal{C}(A)$, then $y=Ax$ for some $x$, and $A^Ty=A^TAx=x$. Using (a),

$$
\|A^Ty\|=\|x\|=\|Ax\|=\|y\| .
$$
