# Related work

## Flagged Pauli channels

Kianvash, Fanizza and Giovannetti write the pure-flagged Pauli family in Sec. 5.3, Eq. (36). They give sufficient degradability conditions and derive the one-letter coherent information of a degradable flagged extension in Eq. (43). Their goal is a capacity upper bound on the underlying Pauli channel. The pure-flag channel considered here belongs to that family. The operational comparison here holds the flagged channel fixed and changes whether its flags are measured before or after the data supply a syndrome. [Bounding the quantum capacity with flagged extensions](https://doi.org/10.22331/q-2022-02-09-647).

Fanizza, Kianvash and Giovannetti use nonorthogonal flags for the identity and completely depolarizing branches. The flag overlap changes the degradable-extension bound. The three Pauli labels used here instead carry a trine with a linear dependence that survives every collective flag measurement. [Quantum Flags and New Bounds on the Quantum Capacity of the Depolarizing Channel](https://doi.org/10.1103/PhysRevLett.125.020503).

The nearest portfolio comparison uses binary commuting phase errors and obtains the full capacity as a function of retained flag memory. The early-syndrome companion quantifies how sublinear linear-syndrome advice affects a pure-record information frontier. This project uses three noncommuting errors and a separate finite-block broadcast converse under the flags-first interface. [Quantum-Flag-Memory-Capacity](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity) · [Quantum-Syndrome-Memory](https://github.com/GoGoKo699/Quantum-Syndrome-Memory).

## Pauli cloning and the flag-first converse

Cerf's double-Bell expansion gives the recoupling transform behind Pauli cloning and uses identical marginals to bound quantum transmission. Here the amplitude vector has a shared quantum flag as a coefficient system. Keeping that flag shared gives a marginal extension that can be converted into an ordinary broadcast extension after any flag measurement, including a joint measurement across the whole block. [Quantum cloning and the capacity of the Pauli channel](https://arxiv.org/abs/quant-ph/9803058).

In [Lemma 5](https://arxiv.org/abs/0812.3667), Myhr and Lütkenhaus show that a channel is antidegradable exactly when its Choi state admits a symmetric extension. Antidegradability implies zero quantum capacity by no-cloning. The criterion that PPT implies separability of the complementary Choi matrix in dimensions two by three is the low-dimensional Horodecki theorem. [Cubitt–Ruskai–Smith](https://arxiv.org/abs/0802.1360) · [Horodecki–Horodecki–Horodecki](https://doi.org/10.1016/S0375-9601(96)00706-2).

## Stabilizer syndromes and quantum side information

Devetak and Winter show that the optimal compression rate of classical data with quantum side information is the conditional entropy. The syndrome decoder realizes the bins as commuting checks on noisy encoded data, with the flag register carrying the corresponding side information. The Hayashi–Nagaoka inequality controls the resulting pretty-good measurement, and the one-way hashing bound gives the rate of the finite repetition-code construction. [Devetak–Winter](https://doi.org/10.1103/PhysRevA.68.042301) · [Hayashi–Nagaoka](https://doi.org/10.1109/TIT.2003.813556) · [Bennett–DiVincenzo–Smolin–Wootters](https://doi.org/10.1103/PhysRevA.54.3824).

Environment-assisted capacity addresses classical records from the complementary channel. This paper's receiver gets a specified noisy flag and the physical complement stays inaccessible. Work on incoherent codes instead restricts operations in a fixed basis, including examples with orthogonal error records. [Winter](https://arxiv.org/abs/quant-ph/0507045) · [Shaya–Baghali Khanian](https://arxiv.org/abs/2611.32514).

## Early-syndrome bound

The early-advice extension uses a separate theorem on the exponential strong converse for fixed antidegradable channels. The reduction to a single symmetric-subspace channel and the guessing bound are specific to this timing problem. [Kondra, Brinster, Kampermann, Bruß and Wyderka, arXiv v1](https://arxiv.org/abs/2608.01308v1).

## Superadditivity with a mixed quantum flag

[Leditzky, Leung and Smith](https://arxiv.org/abs/1806.08327v3) analyze repetition inputs and coherent information for dephasing followed by erasure. The repetition idea and the distinction between a one-use optimum and a regularized rate are established. Here all three errors act on the data qubit, and their mixed, nonorthogonal flags supply no erasure symbol. A lowering of visibility changes their distinguishability while keeping the receiver interface fixed. The [mixed-trine proof](../science/mixed-flags.md) bounds the full Bloch ball and certifies a five-use sign change for this channel. The pure-flag degradability argument above does not apply after this output noise. The coding implication uses [Watrous, Theorem 8.55](../learning/WATROUS_BRIDGE.md).
