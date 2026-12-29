# Model and capacity statements

## One use

Let $B$ be a data qubit at the receiver and $F$ a flag qubit. Define $P_0=X$, $P_1=Y$, $P_2=Z$, and $`\omega=e^{2\pi i/3}`$. For a calibrated latitude $`0\le t\le1`$, set

```math
|f_j(t)\rangle=\sqrt{1-t}|0\rangle+\sqrt t\,\omega^j|1\rangle,
\qquad
\mathcal N_t(\rho)
=\frac13\sum_{j=0}^2 P_j\rho P_j^\dagger\otimes |f_j(t)\rangle\langle f_j(t)|.
```

The error choice is independent of the input and any reference. Channel uses are independent, with the same $t$ in every use. At $t=1/2$ the three states are the equatorial trine, with squared pairwise overlap $1/4$. Their average density matrix has eigenvalues $1-t,t$. The flag identifies the classical cause only imperfectly.

For any channel $`\mathcal M`$, the normalized Choi matrix is $`(\mathrm{id}\otimes\mathcal M)(|\Phi\rangle\langle\Phi|)`$ with $`|\Phi\rangle`$ a unit maximally entangled vector of the input dimension. All rates use base-two logarithms and count all data-channel uses.

## Receiver timing

The sender has an arbitrary block encoder. No entanglement is shared in advance. The decoder must transfer an arbitrary logical state, including its correlations with an inaccessible reference.

- **Flags before data.** An arbitrary POVM acts on all $F^n$ and its entire classical outcome is retained. Only then may the decoder use $B^n$. The flag measurement has no earlier data or syndrome access.
- **Syndrome before flag readout.** The decoder measures commuting stabilizer checks on $B^n$ and uses their classical syndrome to choose a measurement on $F^n$. It uses the classical flag outcome for a Pauli correction on the data, then decodes. There is no joint quantum gate between data and flags.
- **Coherent receiver.** The receiver can apply any decoder to $B^nF^n$. This includes the syndrome-first protocol.
- **Limited flag memory.** Before the data are accessible, a flag instrument may preserve a quantum system of dimension at most $D$ as well as an arbitrary classical record. Any receiver-side coherent ancilla retained through this boundary is included in $D$.

The restriction applies to the timing of decoder access. It leaves arbitrary encoding, shared classical randomness, and arbitrary later classical and quantum processing available within the stated interface.

## Results

The [shared-flag extension](shared-extension.md) proves that flags-before-data gives a two-extendible channel at every block size for every $t$. A code of logical dimension $K$ then has entanglement fidelity at most $(1+1/K)/2$. Standard vanishing-error transmission gives zero quantum capacity in this order.

The [degrading-map proof](degradability.md) establishes degradability exactly for $`1/5\le t\le4/5`$. The complement is entanglement-breaking precisely for $`1/3\le t\le2/3`$. On the full degradable interval, Pauli covariance gives the exact capacity

```math
Q(\mathcal N_t)=1+h_2(t)-\log_2 3,
\qquad
h_2(t)=-t\log_2t-(1-t)\log_2(1-t).
```

The [syndrome-first decoder](syndrome-first.md) achieves every positive rate below the right-hand side wherever the expression is positive. Its asymptotic argument uses random stabilizers and a syndrome-conditioned POVM on the flags. At the equator, a five-use repetition code followed by outer hashing also produces a positive rate with individual flag measurements. The [resource account](resources.md) addresses sustained quantum flag memory, early syndrome bits, and the circuit assumptions of the decoders.

## Mixed equatorial flags

To vary the quality of the record independently of latitude, keep the equatorial rays and apply [depolarization](robustness.md) of visibility $`v`$ to each flag. The [five-use witness](mixed-flags.md) uses the coherent receiver. At $`v=0.83`$ its positive rate rules out degradability because the best one-use coherent information vanishes. The pure-state degradability interval above refers only to the unperturbed family.
