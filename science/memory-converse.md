# Exact benchmarks for paid trine flag memory

Suppose each data qubit undergoes a uniformly chosen Pauli from $`X,Y,Z`$ and receives its associated equatorial trine flag $`|f_j\rangle`$. On $`n`$ independent uses, a flag processor acts before the data or any data-derived syndrome is available. It keeps a classical outcome $`Y`$ and a shared quantum register $`M`$ of dimension at most $`D`$. Every persistent coherent system is included in $`M`$. The budget is $`q=\limsup_n (\log_2 D)/n`$ qubits per physical use. Write $`C=\log_2(4/3)`$ for the unrestricted equatorial capacity.

## Raw error-string hashing

For a maximally mixed physical input the $`3^n`$ Pauli strings give orthogonal Bell vectors. Denote the full physical error string by $`E`$. The coherent information is

```math
I_{\rm raw}=n-H(E\mid YM).
```

This is the raw hashing expression. Stabilizer bins and a decoder with quantum flag side information give its coding interpretation by the quantum-side-information compression principle of [Devetak and Winter](https://doi.org/10.1103/PhysRevA.68.042301). The general pure-record helper framework is due to [Hsieh and Watanabe](https://arxiv.org/abs/1511.06071), as developed for the memory cut in [Quantum-Syndrome-Memory](https://github.com/GoGoKo699/Quantum-Syndrome-Memory/blob/84530d40345838801443b2ce7f2fb06a84a820f0/science/MODEL_AND_FRONTIER.md). The derivation below evaluates the trine instance in finite blocks.

For an upper bound, refine the instrument to one Kraus map $`K_y`$ per classical outcome without changing the dimension of $`M`$. Ignoring the added outcome recovers the original instrument, so retaining it cannot decrease coherent information. The equatorial flags average to $`I/2`$. Conditional on an outcome of positive probability, set

```math
\sigma_y=\frac{K_y^\dagger K_y}{\mathrm{Tr}(K_y^\dagger K_y)},
\qquad
\Pr(E=e\mid y)=\mathrm{Tr}\!\left[
\sigma_y\bigotimes_{i=1}^n \frac23 |f_{e_i}\rangle\langle f_{e_i}|
\right].
```

The normalized average residual is $`K_yK_y^\dagger/\mathrm{Tr}(K_y^\dagger K_y)`$, which has the same nonzero eigenvalues as $`\sigma_y`$. Each residual conditioned on $`(e,y)`$ is pure. It follows that $`I(E;M\mid Y)=\sum_y p_y S(\sigma_y)`$ in the refined instrument.

### The trine entropy inequality

Let $`\mathcal T`$ be the qubit POVM with effects $`2|f_j\rangle\langle f_j|/3`$, and let $`a=\log_2(3/2)`$. For every state $`\rho`$,

```math
H(\mathcal T(\rho))\ge 1+a S(\rho).
```

At equatorial Bloch radius $`r`$, the three probabilities are $`(1+r\cos(\theta-2\pi j/3))/3`$. Their sum and sum of squares are fixed. For $`0\lt r\lt 1`$, stationarity of entropy under these two constraints requires $`\ln p_j`$ to be affine in $`p_j`$. Strict concavity of the logarithm then gives at most two distinct probabilities at an extremum. The candidates are $`(1\pm r,1\mp r/2,1\mp r/2)/3`$. The minus sign minimizes entropy. To see this, write the relative entropy from the uniform distribution using $`g(x)=(1+x)\ln(1+x)`$. In the difference $`g(-r)+2g(r/2)-g(r)-2g(-r/2)`$, the linear and even terms cancel and every remaining odd term is positive by the power series of $`g`$. The endpoints follow by continuity. A perpendicular Bloch component leaves the three probabilities fixed and decreases the input entropy.

Let $`f(r)`$ be the relative entropy in bits of the minimizing distribution from the uniform trit, and let $`b(r)=1-h_2((1+r)/2)`$ be the binary relative entropy from the uniform bit. Both functions and their first derivatives vanish at zero. Direct differentiation gives

```math
f''(r)=\frac{1}{(1-r)(2+r)\ln 2},
\qquad
b''(r)=\frac{1}{(1-r^2)\ln 2}.
```

The ratio $`f''/b''=(1+r)/(2+r)`$ is increasing. Consequently $`f'/b'`$ is increasing, since integration expresses it as a weighted average of $`f''/b''`$ on $`[0,r]`$ with positive weights $`b''`$. The same argument with weights $`b'`$ makes $`f/b`$ increasing. Hence $`f(r)\le [f(1)/b(1)]b(r)=a b(r)`$, which gives the stated inequality.

Apply the inequality to the conditional one-site states after measuring all earlier sites of a possibly correlated state $`\sigma`$ on $`F^n`$. Write $`T_i`$ for the measurement outcome at site $`i`$ and $`T^{i-1}`$ for the outcomes at preceding sites. Data processing and the chain rule give

```math
\begin{aligned}
H(T^n)&=\sum_i H(T_i\mid T^{i-1})
\ge n+a\sum_i S(F_i\mid T^{i-1})\\
&\ge n+a\sum_i S(F_i\mid F^{i-1})=n+aS(\sigma).
\end{aligned}
```

Average over $`\sigma_y`$ and use the residual purity identity. The resulting finite-block inequality is

```math
I_{\rm raw}\le C\sum_y p_y S(\sigma_y)\le C\log_2 D.
```

Equality at every integer memory size $`m=\log_2 D`$ between zero and $`n`$ follows by retaining $`m`$ predetermined flags intact and applying the anti-trine POVM on each other flag. Its outcome excludes one error and makes the remaining two equiprobable. Thus the unmeasured sites contribute $`C`$ each to $`I_{\rm raw}`$, and the measured sites contribute zero. The asymptotic raw line is $`C\min(q,1)`$.

## An arbitrary-encoder converse for a designated split

Suppose the receiver keeps a fixed set of $`m`$ flags intact and acts on the remaining flags separately, allowing an arbitrary collective measurement on those remaining flags. The resulting channel is the product of the degradable full-flag channel on $`m`$ sites and an antidegradable measured-flag channel on the other sites. The latter follows from the [shared-flag extension](shared-extension.md), which supplies the same classical record to two symmetric data outputs. The full-flag factor has maximum coherent information $`mC`$ by [degradability and Pauli covariance](degradability.md).

For any pure reference and block input, dilate the two factors to outputs $`B,U`$ and environments $`A,V`$, respectively. The antidegrading map sends $`V`$ to $`U`$, so data processing gives $`I(R\rangle BU)\le I(R\rangle BV)`$. Global purity gives

```math
\begin{aligned}
2I(R\rangle BU)
&\le I(R\rangle BU)+I(R\rangle BV)\\
&=S(B\mid U)-S(A\mid U)+S(B\mid V)-S(A\mid V)\\
&\le 2[S(B)-S(A)]\le 2mC.
\end{aligned}
```

For each of the two conditional entropy differences the first upper bound uses the degrading map from $`B`$ to $`A`$ and mutual-information data processing. Concavity of conditional entropy extends the bound by pure-state decomposition to arbitrary encoded reference-input states. Arbitrary late decoding can only decrease coherent information. A reliable code has decoded coherent information approaching its number of logical qubits, by continuity of conditional entropy. This yields the matched time-sharing capacity within the designated-split class. The argument is an instance of the [symmetric side-channel method of Smith, Smolin and Winter](https://arxiv.org/abs/quant-ph/0607039). It applies regardless of the code or the collective measurement on the unretained flags.

## How a degenerate code could improve on this benchmark

For an $`[[n,k]]`$ stabilizer code at maximally mixed logical input, the syndrome $`S`$ and logical Pauli $`L`$ are functions of $`E`$. The encoded Bell states are orthogonal for distinct pairs $`(S,L)`$. States within a single pair have the same action on the code space up to phase, so the logical coherent information is $`I_{\rm code}=k-H(L\mid SYM)`$. The chain rule gives

```math
I_{\rm code}-I_{\rm raw}
=H(E\mid SLYM)-\bigl[n-k-H(S\mid YM)\bigr].
```

The bracket is nonnegative because the syndrome has at most $`n-k`$ bits. Any stabilizer advantage over the full raw line therefore requires residual uncertainty among physical errors that act as the same logical Pauli in the same syndrome. The gain from that degeneracy must exceed both the syndrome entropy deficit and the shortfall of the instrument's raw expression. The binary phase-flag project's arbitrary-code converse uses commuting errors and the computational diagonal to construct a degrading map. That step does not carry over to jointly processed trine flags. The unrestricted encoded capacity with a joint early instrument remains open.
