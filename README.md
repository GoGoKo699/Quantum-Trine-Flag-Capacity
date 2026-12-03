# Quantum Trine Flag Capacity

**When does measuring a quantum error flag destroy the ability to send a qubit?** A data qubit undergoes one of three equally likely Pauli errors. A second qubit carries the corresponding state of a nonorthogonal trine.

| Receiver at the equatorial trine | Unassisted quantum rate |
| --- | ---: |
| Measure all flags before accessing any data or syndrome | **0**, even with an arbitrary collective flag measurement |
| Read a stabilizer syndrome, then measure the flags in the indicated bin | **$`\log_2(4/3)\approx0.415`$ qubits/use**, the full capacity |

The first row is a finite-block obstruction. For any block size, a shared-flag extension lets two hypothetical data receivers obtain the same classical measurement record. The entanglement fidelity of either receiver is at most $`\tfrac34`$ for one logical qubit. In the second row, the data syndrome narrows the set of possible error strings before the flags are measured. Data and flag registers exchange classical messages, and the optimal construction uses a collective measurement within the flag register.

Individual flag measurements also give a positive rate. A five-use repetition code chooses a measurement basis for each flag using four syndrome bits. Its logical output supports rates approaching $0.0113032$ qubits per physical use with outer hashing.

## Retained flag memory

At the equator, recovering the full physical error string after an early flag instrument has exact hashing frontier # Quantum Trine Flag Capacity

**When does measuring a quantum error flag destroy the ability to send a qubit?** A data qubit undergoes one of three equally likely Pauli errors. A second qubit carries the corresponding state of a nonorthogonal trine.

| Receiver at the equatorial trine | Unassisted quantum rate |
| --- | ---: |
| Measure all flags before accessing any data or syndrome | **0**, even with an arbitrary collective flag measurement |
| Read a stabilizer syndrome, then measure the flags in the indicated bin | **$`\log_2(4/3)\approx0.415`$ qubits/use**, the full capacity |

The first row is a finite-block obstruction. For any block size, a shared-flag extension lets two hypothetical data receivers obtain the same classical measurement record. The entanglement fidelity of either receiver is at most $`\tfrac34`$ for one logical qubit. In the second row, the data syndrome narrows the set of possible error strings before the flags are measured. Data and flag registers exchange classical messages, and the optimal construction uses a collective measurement within the flag register.

Individual flag measurements also give a positive rate. A five-use repetition code chooses a measurement basis for each flag using four syndrome bits. Its logical output supports rates approaching $0.0113032$ qubits per physical use with outer hashing.

q\log_2(4/3)`$ for # Quantum Trine Flag Capacity

**When does measuring a quantum error flag destroy the ability to send a qubit?** A data qubit undergoes one of three equally likely Pauli errors. A second qubit carries the corresponding state of a nonorthogonal trine.

| Receiver at the equatorial trine | Unassisted quantum rate |
| --- | ---: |
| Measure all flags before accessing any data or syndrome | **0**, even with an arbitrary collective flag measurement |
| Read a stabilizer syndrome, then measure the flags in the indicated bin | **$`\log_2(4/3)\approx0.415`$ qubits/use**, the full capacity |

The first row is a finite-block obstruction. For any block size, a shared-flag extension lets two hypothetical data receivers obtain the same classical measurement record. The entanglement fidelity of either receiver is at most $`\tfrac34`$ for one logical qubit. In the second row, the data syndrome narrows the set of possible error strings before the flags are measured. Data and flag registers exchange classical messages, and the optimal construction uses a collective measurement within the flag register.

Individual flag measurements also give a positive rate. A five-use repetition code chooses a measurement basis for each flag using four syndrome bits. Its logical output supports rates approaching $0.0113032$ qubits per physical use with outer hashing.

0\le q\le1`$. The proof covers collective early instruments. A two-use $ZZ$ code with a jointly processed residual flag qubit reaches $0.1822358$ qubits per use at a hard budget of $q=1/2$, below the benchmark $0.2075187$. The tested longer stabilizer codes also stay below the benchmark. The capacity of arbitrary encoded inputs at intermediate memory remains open.

See the [matched-memory investigation](science/matched-memory.md) and the commuting binary phase-error comparison in [Quantum-Flag-Memory-Capacity](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity).

## Read the science

| Question | Route |
| --- | --- |
| What does the sender, flag processor and decoder receive? | [Model and capacity statements](science/model.md) |
| Why does every measurement made before the syndrome give zero rate? | [Shared quantum flag and the broadcast extension](science/shared-extension.md) |
| Why is the coherent capacity exactly $`\log_2(4/3)`$? | [Complement and degradability](science/degradability.md) |
| How does a stabilizer syndrome select a useful flag measurement? | [Syndrome-first decoding](science/syndrome-first.md) |
| How much quantum flag memory crosses the timing boundary? | [Memory and syndrome resources](science/resources.md) |
| Does flag noise remove the separation? | [Robustness](science/robustness.md) |

Start with the [science map](science/README.md) or follow the [30-milestone learning route](learning/README.md) with John Watrous's *The Theory of Quantum Information*. See the [verification commands](verification/README.md) and [related work](references/RELATED_WORK.md) for checks and attribution.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
