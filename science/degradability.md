# Exact unrestricted capacity on the degradable interval

The latitude channel is degradable exactly when $`1/5\le t\le4/5`$. On this interval its unrestricted quantum capacity is

```math
Q(\mathcal N_t)=1+h_2(t)-\log_2 3.
```

The complement is entanglement-breaking exactly on the smaller interval $`1/3\le t\le2/3`$. The argument below first gives this smaller interval through a direct Choi test, then constructs and bounds a degrading map on the full interval. See the [channel model](model.md) for the receiver access assumptions.

## Complementary Choi matrix

Use labels $i=0,1,2$ in cyclic order for the active Paulis $X,Y,Z$, and denote them by $P_i$. Set $u=1-t$, $v=t$, and $`\omega=e^{2\pi i/3}`$. The flag rays have representatives

```math
|\eta_i\rangle=\omega^i|f_i\rangle=V^i|\eta_0\rangle,\qquad
V=\mathrm{diag}(\omega,\omega^{-1}),\qquad
|\eta_0\rangle=\sqrt u|0\rangle+\sqrt v|1\rangle.
```

Rephasing the flags leaves the receiver's map unchanged and sets a convenient basis for its complementary output $E$. Use the isometry $`|\psi\rangle\mapsto 3^{-1/2}\sum_i P_i|\psi\rangle|\eta_i\rangle|i\rangle_E`$ and the weighted Gram matrix $`G_{ij}=\langle\eta_i|\eta_j\rangle/3`$. Then

```math
\big(\mathcal E_t(\rho)\big)_{ij}=G_{ji}\mathrm{Tr}(P_jP_i\rho),\qquad
\mathcal E_t^\dagger(|i\rangle\langle j|)=G_{ij}P_iP_j.
```

The normalized Choi matrix of $`\mathcal E_t`$, written in blocks on $E$, has $(i,j)$ block $G_{ji}(P_jP_i)^T/2$. Partial transposition on the reference removes the transpose inside each block. Conjugate the resulting matrix by the controlled Pauli $`\sum_i|i\rangle\langle i|_E\otimes P_i`$. Its diagonal blocks are $G_{ii}I/2$ and the off-diagonal blocks are $-G_{ji}I/2$, since $(P_iP_j)^2=-I$ for distinct active labels. Hence the partial transpose is positive exactly when $`2\mathrm{diag}(G)-G^T`$ is positive.

For this two-by-three Choi matrix, positivity of the partial transpose is equivalent to separability by the [Horodecki criterion](https://arxiv.org/abs/quant-ph/9605038). Separability of the Choi matrix characterizes entanglement-breaking channels. Here $`\mathrm{diag}(G)=I_3/3`$ and the eigenvalues of $G$ are $u,v,0$. The latter follows by taking the two nonzero singular values of the flag matrix, since $`3^{-1}\sum_i|\eta_i\rangle\langle\eta_i|=\mathrm{diag}(u,v)`$. Therefore $`\mathcal E_t`$ is entanglement-breaking if and only if $`\max(u,v)\le2/3`$. A channel with an entanglement-breaking complement is Hadamard and, in particular, degradable. [Cubitt, Ruskai and Smith](https://arxiv.org/abs/0802.1360)

## Symmetry reduction for a degrading map

Suppose $`\mathcal D:BF\to E`$ satisfies $`\mathcal D\mathcal N_t=\mathcal E_t`$. Average it over the simultaneous Pauli covariance of the two channels. For conjugation by a Pauli $P$ at the input, the output action on $BF$ is conjugation by $`P\otimes I_F`$. On $E$ it is conjugation by the diagonal signs with entries $`\chi(i,P)`$, defined by $`P_iP=\chi(i,P)PP_i`$. The averaged degrading map obeys the same equality. Each operator block of its adjoint has a fixed conjugation character on $B$, so it has the form

```math
\mathcal D^\dagger(|i\rangle\langle j|)=P_iP_j\otimes X_{ij}.
```

For $i=j$ the trivial character selects $I_B$. For $`i\ne j`$ the character $`\chi(i,P)\chi(j,P)`$ selects the one-dimensional span of $P_iP_j$ on $B$. The Choi matrix of this adjoint is positive exactly when $X=[X_{ij}]$ is positive, by conjugating it with the controlled Pauli. The adjoint is unital exactly when $`\sum_i X_{ii}=I_F`$. Thus these two constraints are also sufficient to define a completely positive trace-preserving $`\mathcal D`$.

The channels also share cyclic covariance. A qubit Clifford implements the cycle $`X\mapsto Y\mapsto Z\mapsto X`$. Combine it with $V$ on $F$ and the cyclic shift on $E$. Averaging can impose this covariance in addition to the Pauli constraints because the Clifford permutes the Pauli group. It gives $`X_{i+1,j+1}=V X_{ij}V^\dagger`$, with indices modulo three. The block matrix with entries $V^{-i}X_{ij}V^j$ is then circulant. Write its Fourier blocks as

```math
X_{ij}= \frac13 V^i \left(\sum_{r=0}^2 \omega^{r(i-j)} M_r\right)V^{-j},
\qquad M_r=\begin{pmatrix}a_r&c_r\\\overline{c_r}&b_r\end{pmatrix}.
```

Positivity of $X$ is equivalent to $`M_r\succeq0`$ for each $r$. The unital constraint gives $`\sum_r a_r=\sum_r b_r=1`$, since summing the diagonal blocks over $i$ cancels the off-diagonal flag entries. Conversely, these conditions on the three $M_r$ give a candidate degrading map.

## Necessary inequality

The matching condition on the off-diagonal environment unit $`|0\rangle\langle1|`$ is

```math
\sum_{k=0}^2 w_k\langle\eta_k|X_{01}|\eta_k\rangle
=\langle\eta_0|\eta_1\rangle=u\omega+v\omega^{-1},
\qquad (w_0,w_1,w_2)=(-1,-1,1).
```

Indeed, the factors $w_k$ are the products of Pauli commutation signs for $P_0P_1$ and $P_k$ in $`\mathcal N_t^\dagger`$. Put $`s=\sqrt{uv}`$. Substituting the Fourier blocks gives the scalar equality

```math
\sum_r\omega^{-r}\left[-u\omega^{-1}a_r-v\omega b_r+4s\,\mathrm{Re}c_r\right]
=3(u\omega+v\omega^{-1}).
```

The diagonal terms use $`\sum_k w_k=-1`$. The off-diagonal terms use $`\sum_k w_k\omega^k=2\omega^2`$ and its conjugate. Taking its real part, then using the two unit sums of diagonal entries, gives

```math
2=\tfrac32(u a_2+v b_1)+2s(\mathrm{Re}c_1+\mathrm{Re}c_2-2\mathrm{Re}c_0)
=\sum_r\mathrm{Tr}(M_r W_r),
```

where

```math
W_0=\begin{pmatrix}0&-2s\\-2s&0\end{pmatrix},\quad
W_1=\begin{pmatrix}0&s\\s&3v/2\end{pmatrix},\quad
W_2=\begin{pmatrix}3u/2&s\\s&0\end{pmatrix}.
```

When $`u\ge4/5`$, the matrix $`L=\mathrm{diag}(3u/2+s,s)`$ dominates each $W_r$. For $L-W_0$, the determinant is $`3s(u/2-s)\ge0`$ because $`u\ge2s`$. For $L-W_1$, the lower diagonal entry $s-3v/2$ is nonnegative and the determinant is $`(3s/2)(u-v-3s/2)\ge0`$. These inequalities follow from $`s\ge2v`$ and $`u-v\ge3s/2`$ in this parameter range, including $v=0$. For $L-W_2$ both diagonal entries equal $s$, and its off-diagonal entries are $-s$. Using $`M_r\succeq0`$ and the unit sums now bounds the right side by $3u/2+2s$. For $u>4/5$, this is strictly less than two, since

```math
\left(2-\frac32u\right)^2-4u(1-u)=\left(\frac52u-2\right)^2>0,\qquad 2-\frac32u>0.
```

This contradicts the necessary equality. Swapping the flag basis and reflecting the cyclic Pauli labels exchanges $u,v$. A rotation of the Bloch sphere can implement that reflection on the Pauli rays with signs, which leave the Pauli channel unchanged. The same exclusion therefore applies for $v>4/5$.

## Endpoint maps and interpolation

At $`u=4/5,\ v=1/5`$, choose $M_2$ to be the two-by-two matrix of ones and set $M_0=M_1=0$. This satisfies positivity and unitality. In the complex matching equation the left side becomes

```math
\omega(-u\omega^{-1}-v\omega+4s)
=-u-v\omega^2+4s\omega=3(u\omega+v\omega^{-1})
```

at $s=2/5$. Cyclic covariance and adjoint preservation give the other off-diagonal matches. All three diagonal matches follow from covariance and unitality: the three scalars $`\mathrm{Tr}(X_{ii}\sum_k|\eta_k\rangle\langle\eta_k|)`$ are equal, and their sum is three. Thus the Fourier blocks define a true degrading map. The second endpoint follows by exchanging $u,v$.

To interpolate, take the coherent direct sums of the two endpoint flags as $`\sqrt\lambda|\eta_i^{(1)}\rangle\oplus\sqrt{1-\lambda}|\eta_i^{(2)}\rangle`$. Their weighted Gram is $`\lambda G^{(1)}+(1-\lambda)G^{(2)}`$. This is the Gram of the latitude channel at the corresponding interpolated parameter because $`G_{ij}=(u\omega^{j-i}+v\omega^{i-j})/3`$. Equal Grams identify the spans of the flag representatives isometrically. After embedding a target flag into the direct-sum realization, measure the summand and use its endpoint degrader. The summand probabilities are independent of the channel input and the resulting environment channel is the convex mixture of the endpoint complements. This is the correct complement because its matrix elements are linear in the weighted Gram. Hence the entire interval admits a degrading map.

## Capacity formula

By the [Devetak–Shor theorem](https://arxiv.org/abs/quant-ph/0311131), degradability makes coherent information single-letter and concave in the input. Pauli covariance makes coherent information invariant under each input Pauli, so Pauli averaging shows that $I/2$ attains its maximum. The receiver output at this input is $`(I_B/2)\otimes\mathrm{diag}(u,v)`$ and the complementary output is $I_E/3$. Their entropy difference is $`1+h_2(t)-\log_2 3`$. The same expression at $I/2$ gives a lower bound outside the degradable interval. The identical flags at $t=0,1$ give zero capacity by the [shared extension](shared-extension.md). The exact capacity for $`0\lt t\lt 1/5`$ and $`4/5\lt t\lt 1`$ remains open in this analysis.

The flagged channel model and the single-letter expression for degradable flagged Pauli channels appear in [Kianvash, Fanizza and Giovannetti, §5.3](https://arxiv.org/pdf/2008.02461). The channel-specific endpoint maps and necessity calculation above give the latitude range on which that expression is exact.
