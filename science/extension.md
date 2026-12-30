# A limit for arbitrary encoders with a small flag memory

A retained qubit cannot be given to two receivers. One can still test **two possible uses of the same qubit** on a common state. The overlap between those tests limits how well the real receiver can recover its message.

## Setting and result

Use the [trine channel](model.md) independently $`n`$ times. An arbitrary encoding channel takes a logical system of dimension $`K`$ into the data inputs. Before access to any data or data-derived information, an instrument on all flags produces a classical outcome $`y`$ and a residual quantum register $`M`$ of dimension at most $`D`$ on **every** outcome. This bound includes coherent ancillary systems carried forward. The decoder may use all data, the entire classical record and the residual jointly. There is no preshared entanglement or extra route from sender to receiver.

Let $`F_e`$ be the probability of passing the normalized maximally entangled test between the original reference and the decoded logical output. Count all outcomes. Then

```math
F_e \le \min\left\{1,\frac{1+D/K}{2}\right\}.
```

For example, transmitting three logical qubits with one retained flag qubit gives $`F_e\le 5/8`$ for any block length. A sequence with rate strictly above the asymptotic memory budget in qubits per use has limiting upper fidelity at most one half. Thus every reliable rate at budget $`q`$ obeys $`R\le q`$. For equatorial trines, combine this with [unrestricted capacity](degradability.md) and the [achievable rate](memory-converse.md) to obtain, for $`0\le q\le1`$,

```math
q\log_2(4/3)\le Q(q)\le\min\{q,\log_2(4/3)\}.
```

This leaves a gap in the interior. The fidelity bound applies even if the decoder never identifies a physical error string.

## A single residual register

The [shared-flag construction](shared-extension.md) gives a channel with outputs $`B,C,F`$ whose $`BF`$ and $`CF`$ marginals both equal the actual channel. Indeed its positive Choi extension has the required input marginal. Take the tensor power, using $`B,C,F`$ now for the whole blocks. Feed the encoded half of the logical maximally entangled state through this channel and apply the early instrument **once** to $`F`$.

Condition on an outcome of positive probability. The state $`\rho_{RBCM}`$ then has identical $`RBM`$ and $`RCM`$ marginals. The decoder for this outcome can be inserted on either marginal. The argument bounds the sum of the two performance tests on this one state, so it requires no joint execution of incompatible decoders.

## Pulling the two tests back

For clarity allow separate decoder isometries $`V_B:BM\to LE_B`$ and $`V_C:CM\to LE_C`$, where $`L`$ has dimension $`K`$ and the environments are discarded. Put

```math
A_{im}=\langle i|_L V_B |m\rangle_M,\qquad
G_{im}=\langle i|_L V_C |m\rangle_M.
```

Here $`A_{im}:B\to E_B`$ and $`G_{im}:C\to E_C`$. For each fixed $`m`$, the sums over $`i`$ of $`A_{im}^\dagger A_{im}`$ and $`G_{im}^\dagger G_{im}`$ are the respective identities.

In either decoding experiment project the reference and logical output onto $`|\Phi_K\rangle=K^{-1/2}\sum_i|ii\rangle`$. Including the unused system identically, the test amplitudes on $`RBCM`$ are contractions

```math
T_B=(\langle\Phi_K|_{RL}\otimes I)(I_R\otimes V_B\otimes I_C),\qquad
T_C=(\langle\Phi_K|_{RL}\otimes I)(I_R\otimes I_B\otimes V_C),
```

where tensor factors are ordered by label. Output spaces are $`E_B C`$ and $`B E_C`$. Stack these maps into a column $`T`$. The diagonal blocks of $`TT^\dagger`$ are bounded by identity. Contracting the common reference and memory indices gives the off-diagonal block

```math
T_B T_C^\dagger=\frac1K\sum_m\sum_i A_{im}\otimes G_{im}^\dagger.
```

For fixed $`m`$, factor the inner sum by first applying the column of $`A_{im}\otimes I_{E_C}`$ to $`BE_C`$. This column is an isometry into the direct sum over $`i`$. Then apply the row of $`I_{E_B}\otimes G_{im}^\dagger`$. Its adjoint is an isometry. Each summand **after summing over the logical label** therefore has norm at most one. Summing over the memory label costs at most $`D`$.

For a vector with components $`u,v`$ the Gram quadratic form is at most $`\|u\|^2+\|v\|^2+2(D/K)\|u\|\|v\|`$. Hence $`\|T^\dagger T\|=\|TT^\dagger\|\le1+D/K`$. Choosing identical decoding maps on the two equal marginals yields

```math
2F_e(y)=\mathrm{Tr}(\rho_{RBCM}T^\dagger T)\le1+D/K.
```

Averaging proves the claim, also for outcome-dependent dimensions by padding. Continuous records use the same inequality almost everywhere and integration. The reference marginal need not be maximally mixed after conditioning.

## Where the dimension enters

For $`D=1`$ this recovers the finite-block broadcasting bound. For $`D=K`$ both hypothetical decoders could simply return the entire shared memory, so the overlapping-test argument alone cannot force a fidelity gap. This observation concerns the abstract test, with no claim of such a trine encoding. More generally take $`K=dD`$, factor the logical output as a $`d`$-level data register and the memory, and use identity decoders on each. Both tests contain the same Bell projector on the memory factor. On its range their sum has norm $`1+1/d`$ by the two-projector calculation in the [broadcast proof](shared-extension.md). The factor $`D`$ is necessary for a universal inequality on these tests.

The proof also works for any channel admitting the same type of shared extension, including flags degraded by a fixed channel. Allowing data-dependent choice of the early instrument invalidates the equal-marginal argument. A bound on average entropy alone does not give a hard dimension cap on each outcome.

## Sources and check

The [background on flagged extensions and cloning](../references/RELATED_WORK.md) describes the common Choi construction and the [symmetric-extension criterion of Myhr and Lütkenhaus, Lemma 5](https://arxiv.org/abs/0812.3667). The extra step here is the contraction for decoders whose quantum inputs overlap. The [finite check](../verification/check_extension.py) builds the two pulled-back tests by direct tensor contraction and compares their largest eigenvalue to the bound. It requires NumPy.
