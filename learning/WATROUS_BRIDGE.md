# Watrous reading bridge

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, April 2018. Use the [author-hosted standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/). Chapter PDFs below use the author's numbering and pagination.

| Read | Use it here |
| --- | --- |
| [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10), §2.1.3 and §2.2 through Theorem 2.22 | Purify the input, trace a subsystem, and move among Choi, Kraus, and Stinespring descriptions. The three representations describe the same channel. |
| [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43), §2.3.1 and the opening of §2.3.2 | Treat a flag measurement as positive effects summing to identity. Keeping only a classical result is the interface used in the converse. |
| [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=14), §3.1 on the pretty-good measurement and §3.2 on fidelity | Construct the measurement for a syndrome-specific ensemble. Compare the fidelity convention with the project's entanglement-overlap convention. |
| [Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=16), §§5.2–5.3 | Compute entropy from a state's spectrum. Use the typical subspace of the iid average flag state in the decoder error analysis. |
| [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), Chapter 6's treatments of partial transpose and low-dimensional separability, plus Exercise 6.1 | A positive partial transpose guarantees separability in dimensions $`2\times3`$. A channel with a separable Choi state admits a measure-and-prepare description. |
| [Chapter 8](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=20), Lemma 8.25, §8.2, the antidegradability remark in §8.3.2, and Exercise 8.3 | Bound the syndrome-conditioned measurement error, connect coherent information to capacity, and use degradation direction to distinguish capacity formulas from obstructions. |

## Translate the notation

| Watrous | This project |
| --- | --- |
| $`\Phi`$ and a complementary channel $`\Psi`$ | $`\mathcal N:A\to BF`$ and $`\mathcal N^c:A\to E`$. The physical flag $F$ is part of the receiver output. $E$ is the complementary environment. |
| $`J(\Phi)`$ uses an unnormalized vector $`\mathrm{vec}(I)`$ | The proofs use the normalized Choi state, obtained by dividing $`J(\Phi)`$ by the input dimension and arranging the reference before the output. |
| $`H(\rho)`$ and $`I_{\mathrm C}(\rho;\Phi)`$ | $`S(\rho)`$ and $`I_{\mathrm c}(\rho,\mathcal N)=S(BF)-S(E)`$, using base-two logarithms. |
| $`F(P,Q)=\lVert\sqrt{P}\sqrt{Q}\rVert_1`$ | The entanglement fidelity reported here is the overlap with the pure maximally entangled target, equal to the square of Watrous's fidelity for this target. |
| $`\mu(a)`$ in the POVM definition | $M_y$, the effect for classical outcome $y$. In the decoder the family of effects can depend on the syndrome read from $B^n$. |

## From the book to the result

The book supplies channel, measurement, and capacity tools. Three steps use the structure of this channel:

1. The Pauli Bell basis and the linear dependence among trine flag vectors give a symmetric extension with a **single** quantum flag shared by two candidate data outputs. The [extension proof](../science/shared-extension.md) explains why measuring that common flag before decoding produces an antidegradable channel for any block size.
2. The [rate proof](../science/degradability.md) reduces the partial transpose of the complementary Choi state to a small Gram matrix, then evaluates coherent information at the maximally mixed input. The $`2\times3`$ separability criterion is applied to the environment and reference of a single use. The larger degradable interval follows from a different argument using the endpoint maps and channel symmetries.
3. The [coding proof](../science/syndrome-first.md) uses commuting Pauli checks to place the error string in a syndrome bin. The receiver measures the flag block to identify the error inside that bin, corrects the data, and decodes. The stabilizer collision probability and the trine flag spectra connect Chapter 8's measurement bound to a concrete rate.

For a direct route, read [M07–M09](milestones.md#m07--when-does-a-channel-break-entanglement) and then [M16–M19](milestones.md#m16--how-do-the-two-data-outputs-share-a-state) for the converse. Read [M20–M22](milestones.md#m20--where-does-the-small-gram-matrix-come-from) and [M23–M28](milestones.md#m23--what-does-a-stabilizer-syndrome-reveal) for the rate and decoder.

## A fixed memory budget

Apply the Chapter 2 instrument formalism to each outcome operator of the [rank-two flag instrument](../science/matched-memory.md). Verify completeness before comparing rates. Use Chapter 5 to compute the conditional entropy once for the full physical error label and again after the stabilizer cosets have been merged. The [trine hashing converse](../science/memory-converse.md) combines the entropy chain rule and single-qubit posterior spectra to bound the first calculation under arbitrary joint preprocessing.

## A block can change the sign

Read [Chapter 8, Definition 8.14 and Proposition 8.15](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=11) for coherent information and processing at the output. The receiver register here includes every retained flag. [Theorem 8.55 and Eq. (8.427)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.8.pdf#page=75) turn a positive block value into a rate after dividing by the block size. Apply this distinction to [M30](milestones.md#m30--how-do-the-converse-and-decoder-fit-together). For the [mixed trine](../science/mixed-flags.md) we still need two channel-specific steps, a bound along every Bloch ray and a joint spectrum for a repetition input. The sign proof uses natural logarithms internally. Divide by the natural logarithm of two to recover bits.
