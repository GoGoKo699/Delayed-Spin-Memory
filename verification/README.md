# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

Build all sixteen Kraus branches for the four-axis examples. Test trace preservation, propagate both input signs through depolarization and read the output eigenvalues. The low-visibility case rejects a strategy that always relies on the stored qubit.

## Example output

```text
hybrid 0.970296862, uniform 0.692820323, 16-branch instrument trace preserving
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/spin-encoder.md) establishes the quantified result.

## Damping

Run `python verification/check_damping.py` from the repository root. The script checks each marginal of the [three-output extension](../science/damping.md) on an operator basis. It also builds a four-axis Hadamard frame, checks trace preservation and propagates both signs through all sixteen branches. The unpolarized control falls below classical bias at survival 2/5. Tilting the pair gives a strict gain.

```text
Three damping marginals checked on I, X, Y, Z at survival 0, 1/4, 1/3
Four axes at 2/5 with all branches: plain 0.489897949, tilted 0.522232968
```

The final digits can depend on the numerical library. Further checks cover the trigonometric frame at six finite sizes. The universal bound and the survival threshold require the proof.

## How useful is any single-qubit memory channel?

From the project root run `python3 verification/check_affine_channel.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/affine-channel.md) explains the finite example and its limits.
