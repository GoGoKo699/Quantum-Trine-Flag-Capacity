# Bounds on early syndrome information and retained flags

Consider one data-to-flag message with at most $2^s$ possible values. A data instrument produces this classical message and returns its remaining quantum output to the data decoder. The flag instrument acts on all $n$ flags after receiving the message. It returns a classical record of unrestricted size and a quantum register $Q$ of dimension $`D\leq 2^m`$. The final decoder may act jointly on the remaining data, the classical records and $Q$. Here $m$ charges the quantum output returned by the flag processor. All $n$ flags are available to the flag processor when the message arrives.

Let $K$ be the logical dimension and $F_e$ the deterministic block entanglement fidelity. Fix $r>0$. For $`K\geq 2^{nr}`$ and all sufficiently large $n$, there is an exponent $`\gamma_r>0`$ such that
```math
F_e\leq \min\left\{1,2^{s+2m-\gamma_r n}\right\}.
```

This consequence uses the exponential strong converse for finite-dimensional antidegradable channels in Theorem 1 of the preprint by Kondra, Brinster, Kampermann, Bruß and Wyderka. Its fidelity is the overlap with the maximally entangled target, and its bound is uniform over arbitrary encoders and collective decoders. [arXiv:2608.01308v1, Section III](https://arxiv.org/html/2608.01308v1)

## A fixed self-complementary simulation

In the [shared-flag construction](shared-extension.md), each pair $BC$ is supported on its symmetric subspace. The construction's vectors are fixed by the swap of $B$ and $C$. The extension on $n$ uses therefore has data-pair support $`\mathrm{Sym}^2(\mathbb C^2)^{\otimes n}`$. Applying any fixed collective measurement to the shared flags preserves this support.

Each measurement outcome defines an unnormalized completely positive map into the data-pair space. Since the flag marginal is independent of the input, the trace factor of this map is the same outcome probability for every input state. For each outcome of positive probability, divide by this probability to obtain a channel into the symmetric-subspace tensor product.

Define $`\mathcal L`$ as the qutrit-to-qubit channel that embeds a qutrit into $`\mathrm{Sym}^2(\mathbb C^2)`$ and traces out one member of the pair. Its complement traces out the other member. The two marginal maps agree, so $`\mathcal L`$ is self-complementary. On each classical outcome branch, the physical encoder followed by the normalized data-pair map is an encoding for $`\mathcal L^{\otimes n}`$. Applying this fixed channel reproduces the actual receiver's data marginal, and the final decoder can depend on the outcome. The exponential strong converse applies uniformly to each such scheme. Averaging over outcomes gives $`F_e\leq 2^{-\gamma_r n}`$ for any flag-first protocol that returns only a classical record.

## Accounting for the early message and coherent output

Guess the early message uniformly among $2^s$ labels and run the flag operation corresponding to the guess before touching the data. For this simulation, keep the classical record and discard $Q$. Run the actual data instrument and supply $I_Q/D$ to the decoder if the guess matches the data instrument's message. For a fixed guess, the flag and data instruments act on distinct systems and commute. A correct-guess branch has the corresponding original branch's unnormalized marginal state on its reference, remaining data and classical registers, scaled by $2^{-s}$.

For any positive operator $`\tau_{TQ}`$, pinching in a basis of $Q$ gives $`\tau_{TQ}\leq D\tau_T\otimes I_Q`$. The pinching inequality incurs $D$, and each pinched diagonal block is at most $`\tau_T`$. Hence the simulated state with replacement register obeys
```math
\tau_T\otimes \frac{I_Q}{D} \succeq \frac{\tau_{TQ}}{D^2}.
```
Apply this inequality in each correct-guess branch with $T$ including the reference and remaining data. The decoder is completely positive and the target test is positive, so each correct-guess branch contributes at least $2^{-s}D^{-2}$ times its contribution to the original fidelity. On incorrect guesses the simulation outputs a fixed state. This is a flag-first strategy with purely classical retained output at the flag processor. Its exponential bound implies the claim.

Proposition 2 of the same preprint gives a finite-block version with output dimension $2$. For its universal constants $`a,C_{\mathrm{app}}>0`$ and every integer $`\ell`$ with $`4C_{\mathrm{app}}\sqrt n\leq\ell\leq n/2`$,
```math
F_e\leq 2^{s+2m}\left[
2e^{-a\ell^2/n}
+\left(\sum_{j=0}^{\ell}\binom{n}{j}\right)^{1/4}
\min\left\{1,\frac{2^\ell}{K}\right\}^{1/2}\right].
```

Thus $s+2m=o(n)$ cannot support any fixed positive rate in this interface. At the equator, a positive linear budget in either resource suffices for some positive rate. With syndrome bits, dedicate a fraction of the uses to the repetition decoder in the [syndrome-first construction](syndrome-first.md), then concatenate its logical channels. With coherent-output qubits, forward an active fraction of flags intact and apply the capacity-achieving decoder to those uses. The optimal rate at given nonzero budgets remains open.
