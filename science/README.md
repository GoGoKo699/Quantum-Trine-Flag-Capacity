# Scientific account

The data and flag registers arrive on separate interfaces. The mathematical question is whether turning the flag register into a classical record is harmless when the data and their syndrome are still unavailable. A trine-tagged Pauli channel gives an exact negative answer, even for an arbitrarily long joint measurement on the flags. An ordinary stabilizer syndrome supplies the missing control for a capacity-achieving flag measurement.

1. [Model](model.md) specifies the channel, timing, and rate conventions.
2. [Shared-flag extension](shared-extension.md) proves the finite-block fidelity bound for every flag-first decoder.
3. [Degradability](degradability.md) derives the exact full capacity in the certified range.
4. [Syndrome-first decoding](syndrome-first.md) constructs an error decoder using classical control between registers.
5. [Memory and syndrome resources](resources.md) quantifies the cost of retaining part of the flag register.
6. [Matched trine memory](matched-memory.md) separates raw error-string hashing from coherent information of degenerate encoded inputs.
7. [Robustness](robustness.md) keeps the zero-versus-positive separation under flag noise and small general perturbations.
8. [Mixed flags](mixed-flags.md) proves that the best one-use coherent information vanishes at 83% visibility and computes a positive five-use lower bound.

The all-block converse comes from a shared quantum register that becomes copyable once measured. The capacity formula and the decoder then identify what the timing restriction costs. [Related work](../references/RELATED_WORK.md) credits the inherited channel model, cloning transform, and coding ingredients.

## [A limit for arbitrary encoders with a small flag memory](extension.md)

Every reliable rate is at most the retained flag qubits per use, since Bell fidelity for K logical levels is bounded by (1 + D/K)/2 under any early instrument retaining at most D levels.
