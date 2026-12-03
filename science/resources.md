# Memory and early syndrome

The two decoding orders differ in when the flag register can receive information from the data. Here are quantitative bounds for two corresponding interfaces. Rates include every physical channel use.

## Retained quantum flag memory

Before any data or data-derived syndrome is available, the flag processor may perform an arbitrary instrument on $F^n$. It retains an unrestricted classical record $Y$ and a quantum register $M$ of dimension $D_n$. The data processor later receives both registers. The budget in qubits per use is $`q=\limsup_n n^{-1}\log_2 D_n`$. Let $`Q_{\mathrm{mem}}(q)`$ be the corresponding transmission capacity, and let $Q(t)$ be the unrestricted capacity of the same channel.

On the [capacity interval](degradability.md), for which $h_2(t)>0$ and $`Q(t)=1+h_2(t)-\log_2 3`$, the bounds are

```math
Q(t)\min\left\{1,\frac{q}{h_2(t)}\right\}
\ \le Q_{\mathrm{mem}}(q)\le \min\{Q(t),q\}.
```

In particular, the capacity is positive for every fixed $q>0$ there. It is zero under sublinear retained quantum memory, and it equals the unrestricted capacity once $`q\ge h_2(t)`$. These bounds leave the capacity within the positive-memory interval open. At the equator, the [raw-error converse](memory-converse.md) fixes the hashing bound based on recovery of the entire physical error string. The [encoded tests](matched-memory.md) examine the distinct question of whether stabilizer degeneracy can improve on that bound.

### Converse

For any encoding, the [shared-flag extension](shared-extension.md) gives a symmetric pre-decoding state on the reference $R$, two symmetric data outputs $B,C$, and flags $F^n$. Apply the instrument to the shared flags. For each classical outcome $Y=y$, the conditional state on $RBCM$ is still symmetric under $`B\leftrightarrow C`$.

Weak monotonicity of conditional entropy gives $`S(R|BM,y)+S(R|C,y)\ge0`$. The second term is $S(R|B,y)$ by symmetry. After averaging over the classical outcomes,

```math
2I_c(R\rangle BMY)
\le I(R:M\,|\,BY)\le 2\log_2 D_n.
```

The final inequality uses that each entropy of $M$ conditional on another register lies in $`[-\log_2D_n,\log_2D_n]`$. Arbitrary decoding can only decrease coherent information. For a reliable code carrying $k_n$ qubits, the decoded reference-output pair approaches a maximally entangled state, so continuity of conditional entropy on the $2^{k_n}$-dimensional reference gives decoded coherent information at least $k_n-o(k_n)-o(1)$. Dividing by $n$ yields the upper bound by $q$. The unrestricted rate bounds the same code from above.

This converse permits an instrument that acts on all flags jointly. It requires that no data-derived information selects the early instrument.

### Achievability

The average one-use flag state has entropy $h_2(t)$. Preserve the flags on a designated fraction $`\alpha`$ of uses by [Schumacher compression](https://doi.org/10.1103/PhysRevA.51.2738) of that block and send a fixed input on other uses. For a chosen compression tolerance $`\delta>0`$, the retained memory has asymptotic rate $`\alpha[h_2(t)+\delta]`$.

The selected flags may be correlated with the data and reference. For each physical error string the flag is pure and in product with the conditional data-reference state. Average trace-norm error for this flagged mixture tends to zero by the typical flag projector and the gentle measurement bound for each pure flag. Thus the compression and decompression change the entanglement fidelity of the later decoder by a vanishing amount. After decompression, use a capacity-achieving code on the designated fraction. Letting the coding and compression slacks tend to zero gives the lower bound, including the capacity value at $q=h_2(t)$ by approaching that point from below.

## Early syndrome bits

In this second interface the decoder can hold the flags until a data processor has sent up to $nr+o(n)$ classical bits describing its stabilizer syndrome. The flag processor then measures and forwards a classical report. It keeps no coherent flag register after that measurement. The waiting period before the syndrome can require flag storage, which this interface does not charge as a separate rate.

On the same capacity interval, the [syndrome-first construction](syndrome-first.md) yields an achievable supremum at least

```math
Q(t)\min\left\{1,\frac{r}{1-Q(t)}\right\}.
```

To see this, apply the construction on a predetermined fraction $`\alpha`$ of the uses at an inner rate approaching $Q(t)$. It needs $`\alpha(1-Q(t))`$ early syndrome bits per physical use in the limit and produces $`\alpha Q(t)`$ transmitted qubits per physical use. At zero data-to-flag communication the [flag-first converse](shared-extension.md) applies even to joint flag measurements. The achievable curve for positive $r$ leaves open the minimum early-syndrome rate required to reach the unrestricted capacity.

For a single early message and a bounded quantum return from the flag processor, [the sublinear-advice bound](sublinear-advice.md) applies the exponential strong converse of Kondra et al. to the shared-flag extension. It rules out positive rates when the advice and quantum return are both sublinear, using Theorem 1 of [their 2026 preprint](https://arxiv.org/html/2608.01308v1).
