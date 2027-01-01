# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Read §§2.2.2 and 3.1.1 for the Choi representation and binary discrimination. Here the trace of a branch Choi state is its probability on the average specimen. Section 4.3.2 connects eigenvalues to diagonals. The extra work is showing that one joint encoding can realize the entire desired array of spin correlations.

The first 11 steps connect the physical inputs with the mathematical question. The remaining 19 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What is the hidden sign? | Link an eigenspace to one possible preparation. | [Model](../science/README.md) |
| M02 | What state reaches the encoder? | Average opposite signs to find the uninformative input marginal. | [Model](../science/README.md) |
| M03 | Why do the axes conflict? | Square a real sum of anticommuting spins. | [Shared budget](../science/spin-encoder.md) |
| M04 | What survives the delay? | Separate a measurement record from a retained qubit. | [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M05 | How is noise described? | Locate the linear Bloch action of unitality. | [Model](../science/README.md) |
| M06 | What decision is scored? | Convert fair binary success to a trace norm. | [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M07 | How do branches enter? | Weight each subnormalized outcome separately. | [Single branch](../science/spin-encoder.md) |
| M08 | What does transposition do? | Relate the input basis to a Choi reference. | [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M09 | What fixes an instrument? | Check the reference marginal of the branch sum. | [Single branch](../science/spin-encoder.md) |
| M10 | How is a diagonal constrained? | Compare its sorted partial sums to the spectrum. | [§4.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M11 | What must be optimized? | Combine sign inference with a common pre-delay encoder. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M12 | When is a constant answer best? | Compare the scalar part with the Bloch length. | [Single branch](../science/spin-encoder.md) |
| M13 | Which signs use the memory? | Partition the indices using branch decisions. | [Single branch](../science/spin-encoder.md) |
| M14 | How strong is classical information? | Use a Euclidean norm for the classical indices. | [Shared budget](../science/spin-encoder.md) |
| M15 | Why test one direction at a time? | Recover a complete anticommuting family per direction. | [Shared budget](../science/spin-encoder.md) |
| M16 | What remains for the qubit? | Bound the correlation operator after classical allocation. | [Shared budget](../science/spin-encoder.md) |
| M17 | How does anisotropy matter? | Apply the actual singular values of the channel. | [Shared budget](../science/spin-encoder.md) |
| M18 | Why can a tight diagonal suffice? | Use tight subsets to saturate weak majorization. | [Shared budget](../science/spin-encoder.md) |
| M19 | How are unequal weights handled? | Optimize the square-root objective over diagonals. | [Model](../science/README.md) |
| M20 | How do the terms combine? | Optimize over the classical norm using Cauchy–Schwarz. | [Shared budget](../science/spin-encoder.md) |
| M21 | How is the diagonal realized? | Choose orthogonal rows in the singular frame. | [Attainment](../science/spin-encoder.md) |
| M22 | What if few axes use the qubit? | Complete the missing directions outside Q. | [Attainment](../science/spin-encoder.md) |
| M23 | Why four spins? | Represent the chosen directions on two virtual qubits. | [Attainment](../science/spin-encoder.md) |
| M24 | Where does the bias live? | Identify the first virtual spin carrying classical information. | [Attainment](../science/spin-encoder.md) |
| M25 | How do correlations transfer? | Correct the Bell vector's Y reflection. | [Attainment](../science/spin-encoder.md) |
| M26 | Why ignore the other spins? | Use their vanishing first-qubit Y component. | [Attainment](../science/spin-encoder.md) |
| M27 | How can one branch become physical? | Average sign changes to satisfy trace preservation. | [Attainment](../science/spin-encoder.md) |
| M28 | How does the decoder use the product index? | Reverse the known sign of each twirled axis before scoring. | [Attainment](../science/spin-encoder.md) |
| M29 | Why does noise have one uniform threshold? | Identify the constant diagonal and both endpoints. | [Model](../science/README.md) |
| M30 | When does a hybrid matter? | Compare weighted and uniform predictions, then test why damping makes partial polarization useful. | [Model](../science/README.md) · [Damping](../science/damping.md) |

## One filter, two decisions

Read John Watrous, *The Theory of Quantum Information*, 2018 author manuscript, [§2.2.2 on representing channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) and [§3.1.1 on binary decisions](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2). Use the Choi marginal to test whether **all** branches make an instrument. Apply the trace norm separately for each revealed spin axis. In a [joint chirality test](https://github.com/GoGoKo699/Quantum-Chirality-Receiver/blob/8cd7e0843992a8e6f542b32085315645a5871f05/science/amplitude-damping-frontier.md) the final difference operator instead acts on three qubits together.

**Try four axes.** At survival 2/5 compare storing an unpolarized half-pair, tilting it to t = 6/11 and keeping only a classical record. Which strategy demonstrates an advantage?

**Calculation.** With no tilt the three squared correlations sum to 24/25. At t = 6/11 they sum to 12/11 because the shift along z now contributes to the decision. Dividing the square roots by two gives biases 0.48990 and 0.52223. Classical storage gives 0.5. For success probabilities add one to each bias and divide by two. At survival 1/4 the [three-output argument](../science/damping.md#why-three-outputs-suffice-for-any-number-of-axes) rules out any gain, including from other encoders.

[Run the check](../verification/README.md#damping)

## How useful is any single-qubit memory channel?

Track the center of the output Bloch ellipsoid as well as its three radii. The center enters the dual constraint, so copying the unital calculation would miss a degree of freedom.

[Follow the argument](../science/affine-channel.md) · [Check the example](../verification/check_affine_channel.py)
