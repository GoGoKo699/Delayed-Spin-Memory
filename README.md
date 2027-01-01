# One noisy qubit and a late measurement choice

**Can one noisy qubit help when the requested spin axis is announced late?**

The receiver also has unlimited classical records. A physical memory may help for some choices of noise and fail to help for others. For unequal axis probabilities, a single encoder can protect the most common axis classically and retain useful quantum information about the rest.

**One qubit with unital noise improves uniform delayed readout of an irreducible family of at least four anticommuting spin axes exactly when the Bloch matrix has Frobenius norm above one.**

For m equally likely axes, twice the optimal success probability minus one is the larger of 1 and the noise matrix's Frobenius norm, divided by √m. This is a one-specimen benchmark with known unital noise. The receiver must answer on every trial.

## Read and reproduce

- [Model and result](science/README.md) · [From a branch bound to a physical encoder](science/spin-encoder.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
