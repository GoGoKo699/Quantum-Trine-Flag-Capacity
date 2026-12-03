# A symmetric extension with a shared flag

Let $R$ denote the input reference and $B,C$ two candidate data outputs. Use the normalized Choi convention $`J(\mathcal N)=(\mathrm{id}_R\otimes\mathcal N)(|\Phi^+\rangle\langle\Phi^+|)`$ with $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$. In particular, $`J(\mathcal N)`$ has trace one and reference marginal $I_R/2$. The construction applies to the latitude flags in the [model](model.md), and more generally to probabilities $p_i$ and flag rays $f_i$ that admit representatives satisfying $`\sum_i g_i=0`$, where $`g_i=\sqrt{p_i}e^{i\theta_i}f_i`$. An output Pauli may move the omitted error to the identity, so use the active labels $i=X,Y,Z$.

## Pauli coordinates for the swap

Write $`\sigma_0=I`$ and $`|\Phi_i\rangle=(I\otimes\sigma_i)|\Phi^+\rangle`$ for $i=0,X,Y,Z$. Let $M$ be a four-dimensional Pauli coordinate register and $Q$ a qubit. The map $`T:M Q\longrightarrow R B C`$ given by

```math
T(|i\rangle|q\rangle)=|\Phi_i\rangle_{RB}\otimes\sigma_i|q\rangle_C
```

is unitary because the four Bell vectors are orthonormal and each $`\sigma_i`$ is unitary. With $S_{BC}$ the swap, contraction in the computational reference basis gives

```math
(\langle i|\otimes I_Q)T^\dagger S_{BC}T(|j\rangle\otimes I_Q)
=\frac12(\sigma_i\sigma_j)^2.
```

For example, swapping the vector in coordinate $j$ gives $`2^{-1/2}\sum_a |a\rangle_R\otimes\sigma_j|q\rangle_B\otimes\sigma_j|a\rangle_C`$. Pairing its first two factors with $`\langle\Phi_i|`$ and applying $`\sigma_i`$ on the last factor yields the displayed block. Thus $`T^\dagger S_{BC}T=H\otimes I_Q`$, where

```math
H=\frac12\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
```

For a vector with coordinates $(0,v_X,v_Y,v_Z)$, including vector-valued coordinates, its identity coordinate after $H$ is $`\tfrac12\sum_i v_i`$. Its active coordinate $i$ is $`v_i-\tfrac12\sum_jv_j`$. In particular, a zero-sum active vector is fixed by $H$. This is the Pauli change of Bell pairing used in [Cerf's cloning construction](https://arxiv.org/abs/quant-ph/9805024).

## The shared register and the collective converse

Set $`|\Gamma\rangle_{MF}=\sum_{i=X,Y,Z}|i\rangle|g_i\rangle`$, a unit vector, and define

```math
\Omega_{RBCF}=(T\otimes I_F)
\left(|\Gamma\rangle\langle\Gamma|_{MF}\otimes\frac{I_Q}{2}\right)
(T^\dagger\otimes I_F),
```

where the tensor factors are ordered according to their labels. Since $`(H\otimes I_F)|\Gamma\rangle=|\Gamma\rangle`$, every vector in the support of $`\Omega`$ lies in the $+1$ eigenspace of $`S_{BC}\otimes I_F`$. Tracing out $C$ multiplies the term with coordinates $i,j$ by $`\mathrm{Tr}(\sigma_i\sigma_j)/2=\delta_{ij}`$. Consequently,

```math
\Omega_{RBF}=\sum_i p_i |\Phi_i\rangle\langle\Phi_i|_{RB}\otimes
 |f_i\rangle\langle f_i|_F=J(\mathcal N),
```

and the same equality holds on $RCF$. For the latitude flags $`f_j=\sqrt{1-t}|0\rangle+\sqrt t\,\omega^j|1\rangle`$, take $`g_j=\omega^j f_j/\sqrt3`$. Its two components sum to zero because $`\sum_j\omega^j=\sum_j\omega^{2j}=0`$.

This construction has one shared register $F$. For $n$ uses, take $`\Omega^{\otimes n}`$ and perform the receiver's chosen POVM on its shared $F^n$. Copy the classical outcome $y$ into separate classical registers $Y_B,Y_C$. The resulting state is symmetric under $`(B^n,Y_B)\leftrightarrow(C^n,Y_C)`$, and each marginal is the Choi state of the measured channel. Its reference marginal is $I_{R^n}/2^n$, so it defines a trace-preserving channel with two equal output marginals. This argument permits a joint POVM on all flags, including any flag-side adaptive measurement assembled into a POVM, provided the choice receives no information from the data outputs. A data syndrome sent to choose the flag measurement changes the access model.

## Finite-block entanglement fidelity

Apply the encoder once to the broadcast channel and apply the same decoder to each output. For logical dimension $K$, this gives a state $`\tau_{R L_1 L_2}`$ whose two reference–logical marginals have identical entanglement fidelity $F_e$ for the maximally entangled target. Let $`P_1=|\Phi_K\rangle\langle\Phi_K|_{R L_1}\otimes I_{L_2}`$ and $`P_2=|\Phi_K\rangle\langle\Phi_K|_{R L_2}\otimes I_{L_1}`$. Then

```math
2F_e=\mathrm{Tr}\tau(P_1+P_2)\le \|P_1+P_2\|_\infty=1+\frac{1}{K}.
```

For the norm identity, the isometries into the ranges of $P_1,P_2$ insert a maximally entangled vector and preserve the free output. Their overlap, in matched bases, is $I_K/K$. The Gram matrix of the two isometries is the block matrix with identity diagonal blocks and $I_K/K$ off the diagonal. Its largest eigenvalue, which also equals the norm of their sum of range projectors, is $1+1/K$.

In particular $`F_e\le 3/4`$ for any $`K\ge2`$. Ancillas and arbitrary joint processing of the retained data and classical outcome at the decoder are included. The fidelity averages over every outcome. This proves zero unassisted quantum capacity under the flag-first restriction and prevents asymptotically reliable transmission of even one qubit.

## When pure sparse flags admit this construction

For channels with at most three active Pauli errors and pure flags, phase balance also characterizes when **every** single-use flag measurement leaves a channel with a Choi symmetric extension. Consider a flag measurement and a symmetric extension of its classical-record Choi state. Dephase each extension record in its classical basis. Its positive block for records $y,z$ is supported on active Bell labels in $RB$ and $RC$. In the $T$ coordinates, every ket in that block therefore has a zero identity coordinate both before and after $H$, so its active coordinates sum to zero.

For fixed $y$, combine these kets, weighted by square roots of their positive eigenvalues, in a direct sum over $z$ and their spectral indices. The resulting three vectors still sum to zero. Their squared norms equal the unnormalized conditional Pauli weights, because a Bell-coordinate projector on $RB$ is the corresponding coordinate projector in the $T$ basis. A rank-one effect proportional to $`|m\rangle\langle m|`$ then implies triangle inequalities among $`|\langle m|\sqrt{p_i} f_i\rangle|`$ for every $m$.

If the weighted flags have rank three, take $m$ orthogonal to two but with nonzero inner product with the third. At rank two with three active flags, the inequalities exclude collinearity of any pair. Let $c_i$ be the coefficients of their unique linear dependence. Taking $m$ orthogonal to the third flag makes the two remaining overlaps equal in magnitude. The dependence then requires $|c_i|=|c_j|$ for each pair. Rephase and rescale the coefficients to unit magnitude. At rank one the triangle inequalities give the ordinary planar polygon construction. With two active errors the two magnitudes have to agree for every $m$, forcing coincident flag rays and $p_1=p_2=1/2$. One active error fails the triangle inequality. Phase balance is sufficient by the shared-register construction above, including for collective flag measurements.
