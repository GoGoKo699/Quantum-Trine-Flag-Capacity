# Matched memory for equatorial trine flags

The early flag processor acts before it has access to any data qubit or data-derived syndrome. The processor keeps the complete classical outcome $`Y`$ and a quantum register $`M`$ of dimension at most $`D_n`$. Any coherent ancilla crossing the boundary consumes part of $`D_n`$. The budget is $`q=\limsup_n(\log_2 D_n)/n`$ flag qubits per physical channel use. Here the equatorial trine tags independent uniform $`X,Y,Z`$ errors, as in the [channel model](model.md).

The [raw error-string converse](memory-converse.md) proves that the hashing rate based on identifying the full error string has exact frontier $`q\log_2(4/3)`$ for $`0\le q\le 1`$. At $`q=1/2`$ the benchmark is **0.207518749639 qubits per physical use**. Joint flag preprocessing improves on the tested two-use repetition baselines and the best tested longer code that encodes across the flag split reaches **0.184782790160**. The possibility of an arbitrary encoded input exceeding the frontier remains open.

The binary commuting phase-error problem has a different outcome. There the optimal rate is single-letter, and in the interior of the memory range it exceeds time-sharing between its endpoints. Compare [Quantum-Flag-Memory-Capacity](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity).

## Coherent information after the syndrome

Use a stabilizer encoding of $`k`$ logical qubits into $`n`$ physical qubits. Write $`S`$ for the syndrome read from the data after the memory boundary and $`L`$ for the residual logical Pauli class after a syndrome-dependent reference correction. Errors differing by a stabilizer have identical action on the code. In the $`ZZ`$ repetition pilot, the even-syndrome classes are $`\{XX,YY\}`$, $`\{XY,YX\}`$ and $`\{ZZ\}`$, while the four odd-syndrome classes are singletons.

An outcome of an efficient early instrument has Kraus operator $`K_y`$, with $`\sum_y K_y^\dagger K_y=I`$. For each error string $`e`$, let $`|f_e\rangle`$ be its product flag. Set

```math
A_{ys\ell}=3^{-n}\!\!\sum_{e:s(e)=s,\,\ell(e)=\ell}
K_y |f_e\rangle\langle f_e|K_y^\dagger,
\qquad A_{ys}=\sum_\ell A_{ys\ell}.
```

For a maximally mixed logical input the conditional data output is maximally mixed after correction. With its purifying reference, distinct logical Paulis in a syndrome branch give orthogonal Bell states. The coherent information per physical use is therefore

```math
\frac{k-H(L|MSY)}{n}
=\frac{k-\sum_{ys}\left[\sum_\ell h(A_{ys\ell})-h(A_{ys})\right]}{n},
\qquad h(A)=-\operatorname{Tr}(A\log_2 A).
```

The matrices are subnormalized and their total trace over all branches is one. This expression retains the quantum side information pending the decoding. A positive value is an achievable outer hashing rate: treat each inner block as one flagged logical Pauli channel and apply random stabilizer hashing with classical–quantum side information [as in the syndrome-first decoder](syndrome-first.md). For the raw hashing comparison use $`1-H(E^n|MY)/n`$, keeping the physical error labels separate.

## Two uses with one retained flag qubit

Every row except the full-flags reference keeps at most one flag qubit per two uses. The parity split uses the original flag computational basis. The Bell bins use $`\Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2`$ and $`\Psi^\pm=(|01\rangle\pm|10\rangle)/\sqrt2`$ in that same basis, retaining coherence within each bin. In the anti-trine measurement the effects are $`\tfrac23 |f_j^\perp\rangle\langle f_j^\perp|`$ and each outcome excludes exactly one error.

| Early flag instrument | Encoded coherent information per use | Raw hashing expression per use |
| --- | ---: | ---: |
| Keep one flag, trace out the other | −0.065681332683 | −0.084962500721 |
| Keep one flag, measure the other with the anti-trine POVM | 0.138345833093 | 0.207518749639 |
| Computational parity bins | −0.032257207187 | −0.084962500721 |
| Bell bins $`\{\Phi^+,\Psi^+\}`$ and $`\{\Phi^-,\Psi^-\}`$ | −0.004177973610 | 0.022657026527 |
| Bell bins $`\{\Phi^+,\Psi^-\}`$ and $`\{\Phi^-,\Psi^+\}`$ | 0.053897196188 | 0.016467623012 |
| Joint rank-two residual instrument below | 0.182235823879 | 0.157181754771 |
| Keep both flags, $`q=1`$ | 0.278621742400 | 0.415037499279 |

The joint instrument's logical coherent information is 0.364471647759 qubits per two-use block. Stabilizer degeneracy improves on the raw hashing expression for this particular instrument. The keep-one anti-trine raw strategy instead attains the matched benchmark.

### An explicit joint instrument

Let $`|+\rangle=|f_Z\rangle`$ and $`|-\rangle=|f_Z^\perp\rangle`$ with relative phase chosen so the $`X,Y`$ flag vectors are $`(1,\mp i\sqrt3)/2`$ up to global phase. Order the two-flag basis as $`++,+-,-+,--`$. Define $`a=0.25974446`$, $`b=0.08482074`$, $`c=1-2a-b`$, and $`p=1/(4a)`$. Use

```math
K=\begin{pmatrix}
\sqrt a &-i\sqrt b&0&0\\
0&0&\sqrt c&-i\sqrt a
\end{pmatrix},
\qquad J=\frac1{\sqrt2}\begin{pmatrix}0&1&0&0\\0&0&1&0\end{pmatrix}.
```

Take $`U`$ over the eight unitaries $`(\operatorname{diag}(1,u)\otimes\operatorname{diag}(1,v))\mathrm{SWAP}^d`$, with $`u,v\in\{+1,-1\}`$ and $`d\in\{0,1\}`$. The outcomes are $`\sqrt{p/2}\, K U`$ and $`\sqrt{(1-p)/2}\, J U`$ for each $`U`$. Averaging the effects over $`U`$ removes the off-diagonal entries and equates the middle diagonals. The two end diagonals of the weighted average are $`pa=1/4`$. Its trace is one, so the middle diagonals are also $`1/4`$ and the outcome effects sum to identity. Each map has only a two-dimensional residual.

To find the instrument, the [verifier](../verification/trine_pilot.py) searched over normalized complex $`2\times 4`$ outcome operators. The cost is homogeneous in the effect. The symmetry that swaps $`X`$ and $`Y`$ at either site and interchanges the two sites preserves the syndrome and permutes the logical classes. Averaging each trial effect over these symmetries reduces completeness to two diagonal moment constraints and normalization. A linear program selects a distribution on candidate representatives; multistart nonlinear minimization searches for improving representatives. The coefficients above give a compact reproducible candidate from the observed family. This procedure supplies a feasible value. Global optimality of the instrument is unproved.

For the explicit instrument, 96 random Bloch directions plus the coordinate axes and 103 constrained starts agree with the maximally mixed logical input as the best observed input. The branch-weighted residual entropy is $`S(M|Y)=0.931779523509`$ qubits per pair. Conditional Schumacher compression over independent blocks can reduce the memory cost to $`0.465889761754`$ qubits per physical use, asymptotically. Mixing that compressed receiver with the full-capacity endpoint to raise its memory back to $`1/2`$ gives $`0.197103392488`$ qubits per use. A separate sampled search over outcomes of rank up to four, scoring coherent information minus $`\log_2(4/3)`$ times residual entropy, found no positive score after enforcing completeness.

## Longer degenerate codes

Each rate counts all data uses and all early records. The odd-length perfect code uses equal numbers of the two flag allocations on separate blocks to meet the memory budget. The other rows have a fixed hard budget per block.

| Stabilizer code | Flag preprocessing | Coherent information per physical use |
| --- | --- | ---: |
| Four-qubit repetition | Keep two flags and read the other two with anti-trine POVMs | 0.061915942756 |
| Six-qubit repetition | Keep alternate flags and read the others projectively | 0.030104526088 |
| $`[[4,2,2]]`$, checks $`XXXX,ZZZZ`$ | Keep two flags and read the other two with anti-trine POVMs | 0.184782790160 |
| $`[[4,2,2]]`$, checks $`XXXX,ZZZZ`$ | Apply the explicit joint rank-two instrument to each flag pair | 0.136994483432 |
| $`[[5,1,3]]`$ perfect code | Mix keeping two and three flags, reading the other flags with anti-trine POVMs | 0.112002862318 |

The [four-use scan](../verification/scan_four_use.py) exhausts stabilizer check lists with the fixed keep-two/anti-trine receiver, up to local Pauli relabeling and within-group site permutations. The best $`k=2,3,4`$ rates reach the raw benchmark. Representative maximizing codes use single-site stabilizers on measured-flag sites and send unencoded input on the kept-flag sites. Among tested $`k=1`$ stabilizers the best rate was 0.139310871200 qubits per use. The tests do not cover arbitrary longer codes or arbitrary joint preprocessing for those codes.

## Proof and reproduction

The [memory converse](memory-converse.md) proves the raw hashing frontier and specifies where the all-encoder capacity question remains open. The [verification commands](../verification/README.md) reproduce the finite comparisons, including independent enumerations of the same two-use instrument.
