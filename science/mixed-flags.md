# When every single input misses a positive rate

[Scientific account](README.md) · [Flag noise](robustness.md) · [Exact checks](../verification/README.md)

Consider the [equatorial channel](model.md) with independent depolarization of each flag. The receiver has unrestricted joint access to the data and flags. The visibility $`v`$ multiplies the flag's Bloch vector. For every

```math
\frac{1659}{2000}\le v\le\frac{83}{100},
```

the **maximum one-use coherent information is zero** and the **unassisted quantum capacity is positive**. At the upper endpoint a five-use repetition input gives more than $`0.000194208`$ qubits per physical use. The [flag-first obstruction](shared-extension.md) still applies if the receiver must turn all the flags into a classical record before accessing the data.

The endpoints serve different purposes. A flag with smaller visibility is obtained by further depolarizing a brighter one. Coherent information cannot increase under this output processing, for any fixed input or block length. We prove the one-use upper bound at the brighter endpoint and the five-use lower bound even at the dimmer one. The interval is a certified example. It need not be maximal.

## Why the maximally mixed test needs a converse

For a pure input the receiver and environment have equal entropies. At $`v=0.83`$, [the center of the Bloch ball](robustness.md) gives about $`-0.004519`$ bits. Neither evaluation rules out a positive value at an intermediate radius. We will bound the entire ball by a chord in **squared** radius along every direction. Concavity for degradable channels is unavailable here.

Rotate the three flags to a real plane. Put $`P_i=X,Y,Z`$ in that order. Write the three flag densities as $`F_i/2`$, with

```math
\begin{aligned}
F_X&=I-v(\sqrt3 X+Z)/2,\\
F_Y&=I+v(\sqrt3 X-Z)/2,\qquad F_Z=I+vZ.
\end{aligned}
```

This is just a change of basis at the receiver. For $`\rho=(I+r\,\mathbf n\cdot\boldsymbol\sigma)/2`$ with unit direction $`\mathbf n`$, let $`t=r^2`$ on this page. The flag latitude stays fixed at $`1/2`$. The only direction parameter we need is

```math
u=n_x^2n_y^2+n_y^2n_z^2+n_z^2n_x^2
=\tfrac12(1-\textstyle\sum_i n_i^4)\in[0,1/3].
```

## Two determinants

Scale both output states by six. Call the scaled receiver matrix $`B`$ (including the flag) and the scaled complementary matrix $`E`$. With $`F=\mathrm{diag}(F_X,F_Y,F_Z)`$, the formulas are

```math
\begin{aligned}
B &=\sum_i P_i\rho P_i\otimes F_i,\\
E &= F^{1/2}(M\otimes I)F^{1/2},\\
M_{ij}&=\mathrm{Tr}(P_i\rho P_j).
\end{aligned}
```

For example, use the Kraus operators $`P_i\otimes F_i^{1/2}|a\rangle/\sqrt6`$ for the two basis labels $`a`$. Their environment Gram matrix gives the stated formula since the flag factors are real symmetric. The Pauli multiplication rule gives $`M=I+rK`$, where $`K`$ is the imaginary cross-product matrix for $`\mathbf n`$, with eigenvalues $`1,0,-1`$.

For $`A=B,E`$ write $`A_0=A(0)`$. Here $`B_0=3I/2`$ and $`E_0=F`$. Set $`w=v^2`$, $`D=1-w`$, $`c=z+3/2`$ and $`h=z^2+2z+D`$. For $`z\ge0`$ expand

```math
\frac{\det(zI+A)}{\det(zI+A_0)}
=1-a_A t+b_A t^2.
```

The coefficients are

```math
\begin{aligned}
a_B&=(1+4w)/(2c^2),\\
b_B&=\big[(1-4w)^2/16+3wD u\big]/c^4,\\
h^3 a_E&=(2-w)z^4+(8-6w)z^3\\
&\quad +D(12-3w)z^2+8D^2z+2D^3,\\
h^3 b_E&=D^2h+3wDuz^2 .
\end{aligned}
```

One way to reproduce the expansion is to move the left square root of $`F`$ to the right inside the determinant. The two constant determinants are $`c^4`$ and $`h^3`$. [The symbolic calculation](../verification/check_pencils.py) substitutes three independent Bloch components and verifies both polynomial identities, without choosing a symmetry axis.

## From spectra to a chord

Use **natural logarithms** for the sign proof. The Hermitian matrix

```math
L_A=(zI+A_0)^{-1/2}\frac{dA}{dr}(zI+A_0)^{-1/2}
```

has determinant polynomial $`\det(I+rL_A)`$ given above. Evenness pairs its nonzero eigenvalues. Write the two pairs as $`\pm\sqrt{\lambda_1},\pm\sqrt{\lambda_2}`$, allowing zeros, with two extra zeros for the environment. Their squared values sum to $`a_A`$ and multiply to $`b_A`$. Positivity at $`r=\pm1`$ gives $`0\le\lambda_i\le1`$, strictly below one when $`z\gt0`$.

Integrating the log determinant ratio over $`z`$ and dividing by six gives the entropy difference $`S(A/6)-S(A_0/6)`$. Indeed the integral of $`\ln(z+x)`$ has primitive $`(z+x)\ln(z+x)-(z+x)`$, and the upper endpoint cancels by equal trace and dimension. Expand each $`-\ln(1-t\lambda_i)`$ and use monotone convergence, also at $`t=1`$. This gives

```math
\begin{aligned}
S(A/6)&=S(A_0/6)-\sum_{k\ge1}c_{A,k}t^k,\\
c_{A,k}&=\frac1{6k}\int_0^\infty
(\lambda_1^k+\lambda_2^k)\,dz .
\end{aligned}
```

Both series are finite at one. We show $`c_{E,k}\ge c_{B,k}`$ for every $`k\ge2`$. This makes $`I_{\mathrm c}=S(B/6)-S(E/6)`$ convex in $`t`$ along the ray. In particular,

```math
I_{\mathrm c}(t)\le (1-t)I_{\mathrm c}(0)+tI_{\mathrm c}(1)
=(1-t)I_{\mathrm c}(0).
```

The center is below $`-0.0031`$ nats. Every mixed input therefore gives strictly negative coherent information, and every pure input gives zero.

### Bounding the coefficients

At fixed sum, the power sum of two nonnegative numbers decreases as their product increases. Thus both integrands decrease with $`u`$. For the receiver the two roots at $`u=0`$ are $`(1\pm2v)^2/(3+2z)^2`$. At $`u=1/3`$ the numerators are $`1,1+8w`$. For either endpoint with numerators $`N_1,N_2`$, integration gives

```math
c_{B,k}=\frac{(N_1/9)^k+(N_2/9)^k}{4k(2k-1)}.
```

For the environment, $`L_E`$ is the congruence of $`K\otimes I`$ by $`(I+z F^{-1})^{-1/2}`$. Its two positive eigenvalues decrease with $`z`$ by the min–max principle applied to the quotient with numerator $`K\otimes I`$ and denominator $`I+z F^{-1}`$. Only subspaces with positive numerator can maximize these two eigenvalues. Taking the positive eigenspace of the numerator shows both values are at least $`(1-v)/(1-v+z)`$. Hence

```math
6k(2k-1)c_{E,k}\ge 2(1-v)=0.34.
```

For the receiver the corresponding scaled upper bound at $`k=7`$ is below $`0.279`$ and decreases thereafter.

For the five remaining orders use a finite rational lower sum. Compute the environment power sums from $`P_0=2`$, $`P_1=a_E`$, $`P_k=a_EP_{k-1}-b_EP_{k-2}`$. Integrate only over $`[0,2]`$, using 1024 panels of width $`1/512`$ and the right endpoint in each. Round each $`P_k/(6k)`$ down to a multiple of $`10^{-12}`$. Monotonicity in $`z`$ makes this a lower bound without a tail approximation.

| Order | Environment direction parameter | Receiver direction parameter | Strict lower bound on the difference in nats |
| --- | --- | --- | ---: |
| 2 | 0 | 0 | 0.00039 |
| 2 | 1/3 | 1/3 | 0.00131 |
| 3 | 1/3 | 0 | 0.00043 |
| 4 | 1/3 | 0 | 0.00086 |
| 5 | 1/3 | 0 | 0.00087 |
| 6 | 1/3 | 0 | 0.00079 |

At order two the **exact** difference is affine in $`u`$, so its two endpoint signs suffice. At higher orders we compared the least favorable values independently. [Exact arithmetic](../verification/check_mixed_flags.py) checks the sums and the sign at the center.

## Five uses

Use a maximally mixed logical qubit encoded by $`|b\rangle\mapsto|b\rangle^{\otimes n}`$ for $`b=0,1`$. Four controlled flips onto four clean targets implement the inner encoder for $`n=5`$. Retain all five flag qubits together with the five data qubits. The capacity theorem permits a joint decoder over many independent inner blocks.

Return to bits. Define the one-site flag matrices

```math
A=(F_X+F_Y)/6,\quad B=F_Z/6,\quad C=(F_X-F_Y)/6 .
```

The input projector on zero produces data blocks $`B,A`$ at zero and one. The off-diagonal input $`|0\rangle\langle1|`$ produces blocks $`-B,C`$ at entries $`01,10`$. The sign of the $`Y`$ term in $`C`$ retains the distinction between two errors that flip the same bit.

For a data string $`x`$, form $`D_x`$ by tensoring $`B`$ at zeros and $`A`$ at ones. Form $`T_x`$ using $`-B,C`$ instead. Write $`\bar x`$ for the complement. The receiver's block at $`x`$ and the reference–receiver block on $`|0,x\rangle,|1,\bar x\rangle`$ are respectively

```math
\frac{D_x+D_{\bar x}}2,\qquad
\frac12\begin{pmatrix}D_x&T_x\\ T_x&D_x\end{pmatrix}.
```

These are subnormalized blocks. Sum their spectral entropies directly before subtracting. Distinct physical errors can act identically on the repetition subspace. Grouping them at the channel output removes the need to identify every physical error.

To verify the small difference without floating-point eigenvalues, use that $`A,B`$ are diagonal and $`C=-vX/\sqrt{12}`$. For $`m\gt0`$ ones in $`x`$, $`T_x`$ flips just those $`m`$ flag bits. If $`a,a'`$ denote entries of $`D_x`$ before and after that flip and $`z`$ the product of the untouched $`B`$ entries, the joint spectrum contains the pair

```math
\frac{a+a'\pm\sqrt{(a-a')^2+4z^2(v^2/12)^m}}4
```

once per flag string. Indeed the two signs in $`(D_x\pm T_x)/2`$ give identical eigenvalue pairs on each two-string orbit. For $`m=0`$ the entries are $`a,0`$. The [rational check](../verification/check_mixed_flags.py) brackets each square root between consecutive multiples of $`10^{-20}`$. It reduces logarithms to $`1\le x\le2`$ by inversion and powers of two. For $`s=(x-1)/(x+1)`$, the first 19 terms of the positive series for $`2\,\mathrm{arctanh}(s)`$ have remainder at most $`2s^{39}/[39(1-s^2)]`$. All comparisons use the enclosing rational endpoints.

At $`v=0.83`$ the four-use repetition value is negative. The five-use value satisfies

```math
0.00097104 \lt I_{\mathrm c}^{(5)} \lt 0.00097105
\quad\text{bits per block}.
```

At $`v=0.8295`$ the same five-use input gives more than $`0.0001`$ **nats** per block. Dividing by five and applying the [quantum capacity theorem](../learning/WATROUS_BRIDGE.md) proves the positive rate. At $`v=0.83`$, the rate lower bound is $`0.00097104/5`$ qubits per use. This calculation leaves the optimum rate, the minimum useful block size over unrestricted encoders, and the cost of a physical outer decoder open.
