# Learning route

A receiver gets a data qubit and a separate qubit correlated with its error. The three possible flags have pairwise squared overlap $1/4$ at the equator, so a measurement of the flag cannot identify the error with certainty. What changes if the receiver can read a stabilizer syndrome before deciding how to measure the flags?

The [30 milestones](milestones.md) develop the answer in two phases. Twelve background milestones introduce the channel, the fidelity criterion, and the coding and measurement tools. Eighteen narrative milestones build the shared-flag extension, the exact equatorial rate, and the syndrome-first decoder. The [Watrous bridge](WATROUS_BRIDGE.md) gives short reading paths into those tools.

## A two-use example

Start with the code space spanned by $`\lvert00\rangle`$ and $`\lvert11\rangle`$. The receiver measures $Z_1Z_2$ after transmission. Either $X$ or $Y$ flips the computational-basis value, while $Z$ leaves it unchanged. An outcome of $-1$ therefore says that exactly one site had an $X$ or $Y$ error. It leaves four possible strings, $XZ,YZ,ZX,ZY$. The check reveals which parity subspace contains the data, preserving the unknown superposition inside that subspace.

The receiver can now pick a flag measurement for those four strings. An outcome of $+1$ instead leaves $ZZ,XX,XY,YX,YY$ as the candidates. The two outcomes give different ensembles of flag states and therefore different discrimination tasks. Choosing a pretty-good measurement for each syndrome and then applying the guessed Pauli correction gives entanglement fidelity about $0.75113$ for this two-use code. Longer stabilizer codes use more commuting checks to create smaller candidate lists. A five-use repetition code has a positive asymptotic rate after concatenation with a hashing code, using only a separate projective measurement on each flag. See the [decoder proof](../science/syndrome-first.md).

The reverse order allows an arbitrary joint measurement of all flags before the receiver uses the data. Its classical output can be given to both data outputs in a symmetric extension. This limits the entanglement fidelity of any encoded qubit to $3/4$, at every block length. Start with the [channel model](../science/model.md) or go directly to the [shared-flag proof](../science/shared-extension.md).

## What changes when one flag qubit survives?

Keep the same code and suppose the two flags must be reduced to one residual qubit before the syndrome arrives. Derive the classical syndrome and logical Pauli labels separately. Then merge the errors in each stabilizer coset before evaluating the conditional entropy of the logical label. Compare this with the raw error-string hashing entropy, where the physical labels stay distinct. The [matched-memory investigation](../science/matched-memory.md) gives both calculations and the [raw-error converse](../science/memory-converse.md) links the storage budget to the exact raw hashing frontier.

## What if no one-use state carries positive coherent information?

The two-use example groups errors by the data flip pattern. Keep the flag matrices themselves and compare each pattern to its bitwise complement. For a purification of the repeated input, off-diagonal blocks distinguish errors with the same data flip and opposite phase. Tracking these blocks gives the [mixed-flag calculation](../science/mixed-flags.md) in M30. At visibility 0.83, the two entropies for five uses are about 9.06763 and 9.06666 bits. Their small difference is positive even though no single-qubit input has positive coherent information.
