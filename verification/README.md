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
