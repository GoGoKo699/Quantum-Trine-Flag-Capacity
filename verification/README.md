# Verification

Run from the repository root with Python 3.12 or newer.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_channel.py
python verification/check_degradability.py
python verification/check_decoder.py
python verification/check_flag_memory.py
```

| Check | Coverage and expected observation |
| --- | --- |
| `check_channel.py` | Verifies the Pauli swap matrix and trine dependence symbolically. Checks the partial-transpose spectrum at six latitudes and the broadcast marginals after selected entangled flag measurement effects at two and three uses. |
| `check_degradability.py` | Checks the exact endpoint degrading map, Fourier matching coefficients and scalar dual identities used to delimit the degradable interval. |
| `check_decoder.py` | Checks the two-use syndrome-conditioned square-root measurements and enumerates the classical records of the individual-flag repetition code. The two-use entanglement fidelity is approximately 0.75112834. The five-use logical coherent information is approximately 0.05651617 bits per block. |
| `check_flag_memory.py` | Verifies completeness, the two-use encoded baselines and explicit rank-two instrument, and selected longer degenerate codes at $q=1/2$. The two-use rank-two rate is approximately 0.1822358 qubits per use. |

The [shared-flag proof](../science/shared-extension.md) establishes the all-block converse. The [degrading-map derivation](../science/degradability.md) and the [stabilizer coding proof](../science/syndrome-first.md) establish the asymptotic rates. These executable checks validate the algebra and finite examples in those arguments.

Re-run the numerical searches with `python verification/trine_pilot.py`, `python verification/trine_pilot.py --dim 4 --compress --starts 150 --output /tmp/trine_compression_search.json`, `python verification/trine_pilot.py --cycles 0 --output /tmp/trine_joint_instrument.json`, `python verification/logical_input.py /tmp/trine_joint_instrument.json`, `python verification/trine_stabilizer.py`, `python verification/scan_four_use.py`, and `python verification/optimize_detecting.py`. Their finite search scopes are stated in the [matched-memory investigation](../science/matched-memory.md).
