# Robustness of the decoding-order separation

The shared-flag extension is preserved by any fixed channel on the flag. The phase of a pure flag and the possibility of measuring many flags collectively already enter the exact converse. Here two further perturbations illustrate the strength and scope of the result.

## Depolarized flags

At the equatorial trine, send

```math
\tau_j(v)=v |f_j(1/2)\rangle\langle f_j(1/2)|+(1-v)I/2,
\qquad 0\le v\le1.
```

Apply the same depolarization to the shared flag in the [symmetric extension](shared-extension.md). The entire converse continues to hold. At the maximally mixed input the receiver output has entropy $2$. The reference–receiver state is a direct sum of three orthogonal Bell sectors, each with flag eigenvalues $(1+v)/2,(1-v)/2$. Thus

```math
I_{\mathrm c}(I/2,\mathcal N_{1/2,v})
=2-\log_2 3-h_2((1+v)/2).
```

This lower bound is positive whenever $`h_2((1+v)/2)\lt\log_2(4/3)`$. At 83% visibility this expression is negative. The [mixed-flag proof](mixed-flags.md) treats all inputs and exhibits a positive rate from five uses despite a zero one-use maximum. The exact mixed-flag capacity remains open.

## General small channel perturbations

Write $J$ for the normalized trine-channel Choi matrix on $RBF$ and $`\Omega`$ for its normalized shared-flag Choi extension on $RBCF$, with $B,C$ interchangeable. With maximally mixed single-qubit states $`\pi_B`$ and $`\pi_C`$, set

```math
J_\delta=(1-\delta)J+\delta I_{RBF}/8,
\qquad
\Omega_\delta=(1-\delta)\Omega+\delta I_{RBCF}/16.
```

Then $`\Omega_\delta\succeq(\delta/16)I`$. For a normalized channel Choi perturbation $`\Delta=J'-J_\delta`$, write $`\Delta_{RF}=\mathrm{Tr}_B\Delta`$. Form the symmetric lift

```math
L(\Delta)=\Delta_{RBF}\otimes\pi_C+\Delta_{RCF}\otimes\pi_B
-\Delta_{RF}\otimes\pi_B\otimes\pi_C,
```

where tensor factors are placed in the register order $RBCF$. Its $RBF$ marginal is $`\Delta`$ and its operator norm is bounded by $`3\|\Delta\|_\infty/2`$. The latter follows from $`\|\mathrm{Tr}_B\Delta\|_\infty\le2\|\Delta\|_\infty`$. When $`\|\Delta\|_\infty\lt\delta/24`$, the matrix $`\Omega_\delta+L(\Delta)`$ is positive and its reference marginal is $I/2$. It is a shared-flag extension of $J'$.

For sufficiently small fixed $`\delta>0`$, continuity of the two finite-dimensional entropies in the maximally mixed input's coherent information gives a positive achievable rate throughout a smaller ball around $`J_\delta`$. Every channel in that ball still has zero flag-first capacity. Thus the separation occurs on an open set in the finite-dimensional space of split-output channels, including channels beyond pure Pauli flags. The ball is a sufficient region. It does not describe the noisy boundary or establish the syndrome-first rate there.
