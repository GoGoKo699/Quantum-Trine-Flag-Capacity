# Understanding the trine-flag channel

The first twelve milestones develop the vocabulary needed to compare a physical flag with a classical record. The next eighteen follow the proofs in order, from the swap identity to the achievable code and its resource limits. The [Watrous bridge](WATROUS_BRIDGE.md) links to the exact textbook sections.

## Background and preliminaries

### M01 · What does one Pauli error change?

**Understanding target.** Track the action of $X,Y,Z$ on computational-basis states and explain which pairs anticommute. Recognize that a Pauli product may carry a phase irrelevant to conjugating a density operator.

**Dependencies and connection.** Start with a single qubit. The swap calculation later uses Pauli multiplication itself, where its phases determine signs. See the [channel model](../science/model.md) and the bridge's Chapter 2 reading.

### M02 · What does a reference test?

**Understanding target.** Explain why preserving half of a maximally entangled state checks preservation of an unknown encoded state and its correlations.

**Dependencies and connection.** Build on M01 by adding an untouched register. This is the entanglement-transmission test for every rate claim. See the bridge's Chapters 2–3 reading and the [extension proof](../science/shared-extension.md).

### M03 · How do channels and environments describe the same evolution?

**Understanding target.** Given an input isometry with two outputs, identify the channel and its complement by tracing opposite outputs. Distinguish the physical flag and the complementary environment.

**Dependencies and connection.** Combine the register labels of M02 with mixed states from discarding a register. The rate proof compares entropy on these two complementary outputs. See the bridge's Chapter 2 reading and the [rate proof](../science/degradability.md).

### M04 · Why use a Choi state?

**Understanding target.** Construct the normalized Choi state by applying the channel to half of a maximally entangled state. Relate its reference marginal to trace preservation and explain why equal Choi marginals imply equal channels.

**Dependencies and connection.** Use M02–M03. Representing a channel as one state makes it possible to ask whether two output copies can be consistent with one input. See the bridge's Chapter 2 reading and the [extension proof](../science/shared-extension.md).

### M05 · When can a measurement identify a quantum flag?

**Understanding target.** Infer the probability of a flag measurement outcome from its POVM effect and the flag density operator. For two pure states, connect a nonzero overlap to ambiguity.

**Dependencies and connection.** Use M01 and M03. This explains why classical outcomes contain incomplete error information and why choosing a measurement matters. See the bridge's Chapters 2–3 reading and the [channel model](../science/model.md).

### M06 · What does measuring a flag make copyable?

**Understanding target.** Represent a measurement as a channel from a quantum system to a classical register. Describe how the same classical outcome can be sent to two recipients.

**Dependencies and connection.** Use M04–M05. Copying the outcome allows the shared-flag extension to be turned into an ordinary two-output extension. See the bridge's Chapter 2 reading and the [extension proof](../science/shared-extension.md).

### M07 · When does a channel break entanglement?

**Understanding target.** Connect measure-and-prepare channels to separable Choi states. Identify the role of partial transpose and the $`2\times3`$ dimension restriction in the test for separability.

**Dependencies and connection.** Use M02–M04. In the project, the separability test is applied to the complementary channel. See the bridge's Chapter 6 reading and the [rate proof](../science/degradability.md).

### M08 · Which way does degradation run?

**Understanding target.** Draw the simulation map from receiver output to environment for a degradable channel and the reverse map for an antidegradable channel. Relate a two-output extension to the second direction.

**Dependencies and connection.** Use M03–M07. These are different simulation questions for the original flagged channel and for the measured channel. See the bridge's Chapter 8 reading and the [extension proof](../science/shared-extension.md).

### M09 · What measures an achievable transmission rate?

**Understanding target.** Interpret $k/n$ as the number of logical qubits per channel use. Relate increasing block length and fidelity approaching one to the definition of unassisted capacity. Compute coherent information from the receiver and environment entropies.

**Dependencies and connection.** Use M02–M03 and M08. This is the quantity whose exact value depends on the timing of flag measurements. See the bridge's Chapters 5 and 8 reading and the [rate proof](../science/degradability.md).

### M10 · How does a stabilizer distinguish errors?

**Understanding target.** Explain how a commuting Pauli check gives a sign from commutation with the error while preserving the encoded state within the observed syndrome subspace.

**Dependencies and connection.** Use M01–M02 and M09. A syndrome partitions the plausible strings and preserves logical coherence while producing classical data. See the [two-use example](README.md#a-two-use-example) and the [decoder proof](../science/syndrome-first.md).

### M11 · How does a pretty-good measurement use an ensemble?

**Understanding target.** Build measurement effects from the candidate states and their average on its support. Explain why removing candidates can change the effects.

**Dependencies and connection.** Use M05 and M10. The check result determines which candidate flag products are present when the receiver constructs its POVM. See the bridge's Chapter 3 reading and the [decoder proof](../science/syndrome-first.md).

### M12 · Why does the order of receiver operations define a resource?

**Understanding target.** Compare a receiver with unlimited classical storage after flag measurement and one that can choose the flag measurement after observing the data syndrome. Identify which register is still quantum at the boundary in each protocol.

**Dependencies and connection.** Integrate M02, M06 and M09–M11. Both receivers have the same physical channel outputs and can face different capacities. See the [model](../science/model.md) and the [decoder proof](../science/syndrome-first.md).

## Narrative and innovation

### M13 · What is the trine-flag Pauli channel?

**Understanding target.** Write one channel use as an equal mixture of $X,Y,Z$ conjugations, with each branch producing its own pure qubit flag. Define $t$ as the latitude parameter and identify $t=1/2$ as the equator.

**Dependencies and connection.** Apply M01, M03 and M12. Holding the physical map fixed lets the two receiver orders be compared directly. See the [channel model](../science/model.md).

### M14 · What does phase-weighted cancellation do?

**Understanding target.** For $`\omega=e^{2\pi i/3}`$ and $`f_j=\sqrt{1-t}\lvert0\rangle+\sqrt{t}\,\omega^j\lvert1\rangle`$, use $`1+\omega+\omega^2=0`$ on each component to show $`\sum_j\omega^j f_j=0`$.

**Dependencies and connection.** Use M13. The proof chooses amplitudes for a joint extension; rephasing each flag vector preserves the actual flag state. See the [extension proof](../science/shared-extension.md).

### M15 · What do Pauli errors do to the Bell basis?

**Understanding target.** Show that applying $I,X,Y,Z$ to one half of the same maximally entangled pair yields four orthogonal states. Explain how tracing the auxiliary Pauli-labeled qubit removes cross terms.

**Dependencies and connection.** Use M01, M02, and M04. The Bell basis is the label coordinate for the map that exchanges the two candidate outputs. See the [extension proof](../science/shared-extension.md).

### M16 · How do the two data outputs share a state?

**Understanding target.** Interpret $`T\lvert j,q\rangle=\lvert\Phi_j\rangle\otimes\sigma_j\lvert q\rangle`$. Explain why the swap acts through a matrix with entries given by the signs of $`(\sigma_i\sigma_j)^2`$, and why it fixes an $XYZ$-supported vector whose components sum to zero.

**Dependencies and connection.** Combine M14–M15. The flag amplitudes obey this sum constraint as a vector relation, so one quantum flag can appear in the symmetric state for both candidate data outputs. See the [extension proof](../science/shared-extension.md).

### M17 · Why is the shared-flag state a channel extension?

**Understanding target.** Trace one data output and recover the actual flag-conditioned Pauli mixture. Check normalization and the input reference marginal.

**Dependencies and connection.** Use M04 and M16. The consistency of this marginal makes the constructed state a usable extension of the physical channel. See the [extension proof](../science/shared-extension.md).

### M18 · Why does measuring many flags together preserve the converse?

**Understanding target.** Tensor the single-use extension and apply one arbitrary POVM to its shared flag block. Duplicate the result and identify the two equal marginals with the measured channel.

**Dependencies and connection.** Use M06 and M17. This step includes entangled measurement effects across flags, so allowing a collective measurement does not remove the obstruction. See the [extension proof](../science/shared-extension.md).

### M19 · What can two symmetric receivers jointly guarantee?

**Understanding target.** Apply the encoder to the common input and the same decoder to each extended output. Explain why each receiver's fidelity with the common reference obeys $`F_{\mathrm e}\le(1+1/K)/2`$ for logical dimension $K$. Interpret the $3/4$ bound at $K=2$.

**Dependencies and connection.** Use M02, M08–M09 and M18. The finite-dimensional fidelity bound becomes an all-block zero-capacity statement. See the [extension proof](../science/shared-extension.md).

### M20 · Where does the small Gram matrix come from?

**Understanding target.** Identify the complementary channel's three-dimensional error-label output. Write its Choi blocks using the weighted overlaps of the flags and the corresponding ordered Pauli products.

**Dependencies and connection.** Use M03–M04, M13 and M15. The small matrix retains the overlaps after tracing out the data and flag outputs. See the [rate proof](../science/degradability.md).

### M21 · How does partial transpose certify degradability?

**Understanding target.** Follow the block conjugation that takes the complementary Choi partial transpose to $`(2I/3-G^{\mathsf T})\otimes I/2`$. From Gram eigenvalues $0,t,1-t$, obtain the interval $`1/3\le t\le 2/3`$ where this test certifies a measure-and-prepare complement.

**Dependencies and connection.** Combine M07–M08 and M20. The resulting degrading map uses the receiver output to simulate the environment. The endpoint maps and the symmetry-based converse in the same proof extend the exact degradability interval to $`1/5\le t\le4/5`$. See the [rate proof](../science/degradability.md).

### M22 · Where does the exact equatorial rate come from?

**Understanding target.** Use Pauli covariance and concavity to evaluate the maximizing input at $I/2$. Compare the receiver entropy $1+h_2(t)$ and the complementary entropy $`\log_2 3`$, and specialize to the equator.

**Dependencies and connection.** Use M09, M13 and M21. This gives the unrestricted receiver's capacity throughout the degradable interval. The equatorial value is $`\log_2(4/3)`$ qubits per use. See the [rate proof](../science/degradability.md).

### M23 · What does a stabilizer syndrome reveal?

**Understanding target.** Follow an encoded string through an arbitrary physical Pauli error and see why the check outcome selects a set of candidate errors. Explain why the unknown logical input remains available for correction.

**Dependencies and connection.** Use M10 and M13. The syndrome supplies classical side information that is generated by the received data. See the [decoder proof](../science/syndrome-first.md).

### M24 · How likely are two errors to have the same syndrome?

**Understanding target.** Express a collision as membership of the Pauli difference in a random stabilizer's symplectic orthogonal subspace. Use transitivity on nonzero differences and count the subspace size.

**Dependencies and connection.** Use M01, M10 and M23. The collision estimate converts the size of a syndrome into a bound on the ambiguity remaining for the flag measurement. See the [decoder proof](../science/syndrome-first.md).

### M25 · How is the flag measurement chosen after the check?

**Understanding target.** For an observed syndrome, assemble the flag product states for the candidate strings and construct the corresponding pretty-good measurement on the typical subspace of the average flag state.

**Dependencies and connection.** Combine M11, M23 and M24. Conditioning on a physical measurement of the data determines which flag ensemble the receiver discriminates. See the bridge's Chapters 3 and 5 reading and the [decoder proof](../science/syndrome-first.md).

### M26 · How do flag overlaps control the coding error?

**Understanding target.** Separate error caused by projection outside the typical subspace from confusion between two strings in the same bin. Explain how the Hayashi–Nagaoka inequality bounds the latter through pairwise overlaps.

**Dependencies and connection.** Use M24–M25. This turns the measurement construction into a performance bound averaged over codes and errors. See the bridge's Chapter 8 reading and the [decoder proof](../science/syndrome-first.md).

### M27 · Why can the equatorial code reach its capacity?

**Understanding target.** Use the maximally mixed average flag at the equator to simplify the coding error bound to $`4\,2^k(3/4)^n`$. Relate its decay to $`k/n\lt\log_2(4/3)`$.

**Dependencies and connection.** Use M22 and M26. The inequality supplies reliable codes at any fixed rate below the exact upper bound. See the [decoder proof](../science/syndrome-first.md).

### M28 · Which operations need to touch the same quantum register?

**Understanding target.** Track the sender's encoder, the data's syndrome measurement, the syndrome-conditioned collective flag measurement, and the final Pauli correction. Identify the messages from data to flags and from flags back to data.

**Dependencies and connection.** Use M12 and M23–M27. The attaining protocol measures the flag block jointly. Compare it with the five-use repetition construction, where the syndrome selects individual flag projectors and the concatenated code still has a positive rate. See the [decoder proof](../science/syndrome-first.md).

### M29 · What is charged for delaying the measurement?

**Understanding target.** Distinguish early syndrome bits, the number of retained quantum flag systems, the storage of classical outcomes, and the complexity of the flag measurement. Explain why at most $q$ qubits per use can be transmitted when only $q$ qubits of flag memory per use survive the boundary. Contrast the storage bound with a protocol that waits for an early syndrome.

**Dependencies and connection.** Use M12, M19 and M28. The capacity separation fixes what the two extreme orders can achieve while leaving implementation resources as their own questions. See the [resource analysis](../science/resources.md). Then derive the $q=1/2$ [matched-memory comparison](../science/matched-memory.md). Identify which entropy still counts the full error string and which merges stabilizer cosets. Explain why the [raw hashing bound](../science/memory-converse.md) covers collective flag instruments while leaving the rate of general encoded inputs open.

### M30 · How do the converse and decoder fit together?

**Understanding target.** Starting with the same channel and the same transmission test, explain the shared-flag extension and the syndrome-conditioned code. Recover the exact equatorial rate in one order and the finite-block one-qubit fidelity obstruction in the other.

For [depolarized flags](../science/mixed-flags.md), distinguish the zero one-use maximum from zero capacity. Explain why the squared-radius chord controls pure and mixed inputs, then count the two spectra of the five-use repetition code and convert its block information to a rate.

**Dependencies and connection.** Integrate M13–M29. The flag itself can preserve a capability that every early classical record loses, and a data syndrome identifies how to use that capability. See the [model](../science/model.md), [extension proof](../science/shared-extension.md), [rate proof](../science/degradability.md), and [decoder proof](../science/syndrome-first.md).

## Apply the final milestone

Factor the logical output into d levels of data and D levels of memory, then diagonalize the sum of the two identity-decoder Bell tests to see why omitting D gives a false upper bound.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)
