# Quantum Trine Flag Capacity

**When does measuring a quantum error flag destroy the ability to send a qubit?** A data qubit undergoes one of three equally likely Pauli errors. A second qubit carries the corresponding state of a nonorthogonal trine.

| Receiver at the equatorial trine | Unassisted quantum rate |
| --- | ---: |
| Measure all flags before accessing any data or syndrome | **0**, even with an arbitrary collective flag measurement |
| Read a stabilizer syndrome, then measure the flags in the indicated bin | **$`\log_2(4/3)\approx0.415`$ qubits/use**, the full capacity |

The first row is a finite-block obstruction. For any block size, a shared-flag extension lets two hypothetical data receivers obtain the same classical measurement record. The entanglement fidelity of either receiver is at most $`\tfrac34`$ for one logical qubit. In the second row, the data syndrome narrows the set of possible error strings before the flags are measured. Data and flag registers exchange classical messages, and the optimal construction uses a collective measurement within the flag register.

Individual flag measurements also give a positive rate. A five-use repetition code chooses a measurement basis for each flag using four syndrome bits. Its logical output supports rates approaching $0.0113032$ qubits per physical use with outer hashing.

## A limit for every encoding

If the flags leave only D quantum levels before the data arrive, the Bell fidelity for K logical levels is at most **(1 + D/K)/2**, even with unlimited classical records. Three logical qubits and one retained flag qubit give a ceiling of 5/8. The [proof for arbitrary encoders](science/extension.md) compares two possible uses of the same memory. Run the [finite check](verification/check_extension.py) with NumPy.

## A positive rate hidden from every one-use input

When depolarization reduces the equatorial flags to **83% visibility**, the maximum one-use coherent information is zero. Every mixed input gives a negative value. Yet encoding the two logical basis states as 00000 and 11111 and keeping the flags available to a joint decoder gives more than **0.000194208 qubits per use** with asymptotic outer coding.

The [mixed-flag proof](science/mixed-flags.md) bounds every Bloch direction and certifies the five-use spectrum. The zero-versus-positive result holds throughout the visibility interval from 0.8295 to 0.83. Measuring the flags first still gives zero capacity. The optimal joint rate in this interval remains unknown.

## Retained flag memory

For `q` retained flag qubits per use, the raw error-string hashing frontier is $`q\log_2(4/3)`$ for $`0\le q\le1`$. The proof covers collective early instruments. At a hard budget of half a flag qubit per use, a two-use ZZ repetition code and a joint early instrument achieve 0.1822358 qubits per use, below the benchmark of 0.2075187. The capacity of arbitrary encoded inputs at intermediate memory remains open.

See the [matched-memory investigation](science/matched-memory.md) and the commuting binary phase-error comparison in [Quantum-Flag-Memory-Capacity](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity).

## Read the science

| Question | Route |
| --- | --- |
| What does the sender, flag processor and decoder receive? | [Model and capacity statements](science/model.md) |
| Why does every measurement made before the syndrome give zero rate? | [Shared quantum flag and the broadcast extension](science/shared-extension.md) |
| Why is the coherent capacity exactly $`\log_2(4/3)`$? | [Complement and degradability](science/degradability.md) |
| How does a stabilizer syndrome select a useful flag measurement? | [Syndrome-first decoding](science/syndrome-first.md) |
| How much quantum flag memory crosses the timing boundary? | [Memory and syndrome resources](science/resources.md) |
| Can five uses succeed when every one-use coherent information is nonpositive? | [Noisy trine superadditivity](science/mixed-flags.md) |
| Does flag noise remove the separation? | [Robustness](science/robustness.md) |

Run `python verification/check_mixed_flags.py` for the rational bounds. Start with the [science map](science/README.md) or follow the [30-milestone learning route](learning/README.md) with John Watrous's *The Theory of Quantum Information*. See the [verification commands](verification/README.md) and [related work](references/RELATED_WORK.md) for checks and attribution.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
