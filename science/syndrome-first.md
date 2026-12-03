# Syndrome-first decoding

A data stabilizer syndrome is classical and leaves the encoded input intact conditional on the physical Pauli error. It can select a measurement on the flag register. The measurement returns an error guess and the data processor applies its inverse. This decoder uses classical communication between the registers. Operations within each register may act on a whole block.

## Rate and finite-block bound

Use the [channel model](model.md) and let $h_2(t)$ denote binary entropy in bits. The syndrome-first decoder achieves every strictly positive rate below

```math
q_0(t)=1+h_2(t)-\log_2 3.
```

Where the [capacity converse](degradability.md) identifies $Q=q_0(t)$, this reaches the unrestricted quantum capacity. At $t=1/2$, for any $`0\le k\le n`$, there is an $[[n,k]]$ stabilizer code with the syndrome-first decoder whose entanglement infidelity is at most

```math
\min\{1,4\,2^k(3/4)^n\}.
```

The result uses one flag qubit per physical use and $n-k$ classical syndrome bits from the data processor to the flag processor. There is a classical error estimate in the other direction. A decoder can report failure as well. Every outcome is counted.

### Syndrome measurement

Represent Pauli errors, disregarding their overall phases, by the binary symplectic vector space $`\mathbb F_2^{2n}`$. Draw a uniformly random isotropic subspace $S$ of dimension $n-k$. Choose a stabilizer with this subspace, so its joint positive eigenspace has dimension $2^k$. For a code state and any error $e$, measuring the checks gives the commutation syndrome $s(e)$ with certainty and preserves the errored code state, including any reference.

Distinct error labels $e,e'$ collide precisely if $`e-e'\in S^\perp`$. The symplectic group acts transitively on nonzero vectors and preserves the distribution of $S$. Since $`S^\perp`$ has $2^{n+k}-1$ nonzero vectors, the collision probability is

```math
\Pr_S[s(e)=s(e')]
=\frac{2^{n+k}-1}{2^{2n}-1}
\le 2^{-(n-k)}.
```

### Flag measurement and correction

Let $`\mathcal E=\{X,Y,Z\}^n`$, write $`|f_e\rangle`$ for the product flag of label $e$, and let

```math
\rho_F=\frac13\sum_{j=X,Y,Z}|f_j\rangle\langle f_j|
=\mathrm{diag}(1-t,t).
```

Let $`\Pi`$ be a spectral typical projector for $`\rho_F^{\otimes n}`$. Define $`A_e=\Pi|f_e\rangle\langle f_e|\Pi`$. In the reported syndrome bin $s$, use the square-root measurement with elements $T_s^{-1/2}A_eT_s^{-1/2}$ for $s(e)=s$, where $`T_s=\sum_{s(e)=s}A_e`$ and the inverse is on the support. Its remaining POVM effect is the failure outcome. For every guessed error, apply its inverse to the data and decode the stabilizer code, using an arbitrary fixed output if needed. A correct guess recovers the input exactly.

The Hayashi–Nagaoka operator inequality bounds the error for label $e$ by the expectation of $`2(I-A_e)+4\sum_{e'\ne e:s(e')=s(e)}A_{e'}`$ in $`|f_e\rangle`$. The first term averages to at most $`4(1-\mathrm{Tr}\Pi\rho_F^{\otimes n})`$, using $`1-a^2\le2(1-a)`$ for the projection acceptance probability $a$. For the collision term use the bound above and include the nonnegative diagonal terms when summing over all errors. Then

```math
\mathbb E_S P_{\mathrm{err}}(S)\le
4(1-\mathrm{Tr}\Pi\rho_F^{\otimes n})
+4\,2^{-(n-k)}3^n\mathrm{Tr}\!\big[\Pi(\rho_F^{\otimes n})^2\big].
```

The last trace is at most $`2^{-n(h_2(t)-\delta)}`$ for typical tolerance $`\delta>0`$. The bound tends to zero at any rate below $q_0(t)$ by choosing $`\delta`$ within the rate slack. One choice of stabilizer attains at most the average error, and its entanglement infidelity is at most its classical error probability. For the equatorial flags $`\rho_F=I/2`$ we can use $`\Pi=I`$ at every $n$, giving the finite-block bound.

## Two uses already beat the flag-first fidelity cap

At the equator use the two-qubit code with stabilizer $ZZ$ and logical basis $`|00\rangle,|11\rangle`$. The measured syndrome has bins $`\{XX,XY,YX,YY,ZZ\}`$ and $`\{XZ,YZ,ZX,ZY\}`$. For each bin let $G_s$ be the Gram matrix of its product flag vectors. The square-root measurement guesses $f$ given actual label $e$ with probability $`|(\sqrt{G_s})_{fe}|^2`$.

The two Gram spectra are $`\{0,3/4,3/4,5/4,9/4\}`$ and $`\{0,1,3/2,3/2\}`$. These follow by using $`\langle f_j|f_k\rangle=(1+\omega^{k-j})/2`$ in the product Gram matrices, with $`\omega=\exp(2\pi i/3)`$. For each positive eigenvalue $`\lambda`$, its projector is $`\prod_{\mu\ne\lambda}(G_s-\mu I)/(\lambda-\mu)`$ over the distinct other eigenvalues. Multiply the projectors by $`\sqrt\lambda`$ to evaluate the outcome probabilities. Recovery succeeds for the exact label or for a label differing by the stabilizer $ZZ$. Summing these entries over the bins with weight $1/9$ for each actual error gives

```math
F_e=\frac{26}{45}+\frac{\sqrt5}{60}+\frac{\sqrt6}{18}
\approx 0.75112834>\frac34.
```

The strict comparison follows already from $`\sqrt5>223/100`$ and $`\sqrt6>244/100`$. The [shared-flag converse](shared-extension.md) caps all flag-first codes for one logical qubit at $3/4$, at any block length. This numerical scale is a fidelity separation for one block. The capacity result uses long codes.

## A five-use code with individual flag measurements

For equatorial flags, the decoding-order separation already occurs with individual flag projectors. Use an odd-length repetition code with stabilizers $Z_iZ_{i+1}$ and code basis $`|0^n\rangle,|1^n\rangle`$. Write Pauli errors as $X^xZ^z$ up to phases. Thus $x_i=1$ for $X,Y$ and $x_i=0$ for $Z$. The syndrome determines the string $`\hat x`$ with a majority of ones among the two strings compatible with it. Let $`w=|\hat x|>n/2`$.

Use a separate flag measurement on each site. At sites with $`\hat x_i=0`$, measure in the $`f_Z,f_Z^\perp`$ basis. Call the second outcome a click. At sites with $`\hat x_i=1`$, use the equal-prior Helstrom measurement for $f_X,f_Y$. Either basis can be implemented by a one-qubit rotation and a computational-basis readout. Keep all outcomes. Apply $`X^{\hat x}`$ to the data and decode the repetition code. The residual logical X bit is the indicator of $`x=\hat x\oplus 1^n`$, and the logical Z bit is the parity of $z$.

For the majority branch $`x=\hat x`$, a click is impossible. In the other branch, each expected zero independently clicks with probability $3/4$, the same for the true $X,Y$ errors. At sites with $`\hat x_i=1`$, the Helstrom outcomes are uniform under either true $Z$ or the equal mixture of $X,Y$, since the trine Bloch direction for $Z$ is orthogonal to the difference of the other two. Thus in every no-click record the posterior odds of the majority branch are $2^{2w-n}4^{n-w}=2^n$. Any click identifies the minority branch.

Given the majority branch and the full record, the phase parity has bias in magnitude $`(\sqrt3/2)^w`$. Each of its $w$ uncertain binary phase bits has bias $`\sqrt3/2`$ from the Helstrom measurement and the corresponding posterior distributions factor. In the minority branch with $`w\lt n`$, at least one uncertain X/Y phase bit is measured in the phase-blind $`f_Z,f_Z^\perp`$ basis, leaving the phase parity uniform. If the minority branch has $w=n$, all true Pauli errors are $Z$ and the phase parity is known.

Let $C$ be the complete classical record, including the data syndrome, and let $L$ be the resulting two-bit logical Pauli label. The block is a logical Pauli channel with a classical record, and its maximally mixed input has coherent information $1-H(L|C)$. Define

```math
\begin{aligned}
a_w&=\binom nw(2/3)^w(1/3)^{n-w},\\
A_n&=\sum_{w>n/2}a_w,\\
\Delta_n&=\sum_{w>n/2}a_w
\left[1-h_2\!\left(\frac{1+(\sqrt3/2)^w}{2}\right)\right].
\end{aligned}
```

The chain rule for the two logical Pauli bits and the conditional distributions just derived give

```math
I_{c,n}=\Delta_n+3^{-n}
-(1+2^{-n})A_n h_2\!\left(\frac{1}{2^n+1}\right).
```

At $n=5$, $A_5=64/81$ and $`\sum_{w>5/2}a_w(3/4)^w=79/288`$. The entropy deficit inequality $`1-h_2((1+b)/2)\ge b^2/(2\ln 2)`$ gives $`\Delta_5\ln 2\ge79/576`$. Also $`h_2(1/33)\ln 2\le(1+\ln 33)/33\lt 5/33`$. Hence $`I_{c,5}\ln 2>79/576-10/81>0`$. Direct evaluation gives $`I_{c,5}\approx0.0565162`$ per block, or $`I_{c,5}/5\approx0.0113032`$ per physical use. Independent blocks and a stabilizer hashing code for the resulting flagged logical Pauli channel achieve rates strictly below that value. For the hashing step, the classical records are available and conditional typical sets of logical Pauli labels have size at most $`2^{m(H(L|C)+\delta)}`$ for $m$ inner blocks. A random outer syndrome separates the typical label with high probability by the same collision argument.

The comparison holds with the data syndrome selecting only single-flag measurement settings. The rate from this code is a lower bound under that restriction. The [finite verifier](../verification/check_decoder.py) independently enumerates the full outcome distribution for the repetition construction.

## Sources

- Devetak and Winter, [Classical data compression with quantum side information](https://doi.org/10.1103/PhysRevA.68.042301), gives the conditional-entropy coding principle behind the first construction.
- Hayashi and Nagaoka, [General formulas for capacity of classical-quantum channels](https://arxiv.org/abs/quant-ph/0206186), prove the operator inequality used for the square-root measurement.
- Bennett, DiVincenzo, Smolin and Wootters, [Mixed-state entanglement and quantum error correction](https://doi.org/10.1103/PhysRevA.54.3824), give the Pauli hashing connection to quantum codes.
