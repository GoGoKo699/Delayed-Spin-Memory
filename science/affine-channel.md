# How useful is any single-qubit memory channel?

**A quadratic optimization on the Bloch ball gives the exact uniform delayed spin bias for every qubit channel, including the full amplitude-damping curve above survival one third.**

Let m ≥ 4 irreducible anticommuting spin axes be uniform and the sign fair. As in the [spin encoder](spin-encoder.md), a receiver keeps one noisy qubit and unlimited classical information until the axis is announced. Every trial counts. Write the calibrated qubit channel as x ↦ Tx + b in Bloch coordinates. For a real vector r of length at most one put

> F(r) = (1−|r|²) ‖T‖²_F + |Tr|² + 2 b·(Tr) + |b|² |r|².

Here Tr denotes the matrix T applied to the vector r. The subscript F denotes the Frobenius norm. Let M be the maximum of F on the closed unit ball. The optimal bias, twice the success probability minus one, is

> √(max(1,M)/m).

Only a three-variable quadratic maximization is needed. The optimum exists by compactness. The formula concerns the uniform prior and permits input-dependent classical flags from the encoder.

## Why the optimization reduces to two qubits

Fix a normalized Choi branch of the encoder as in the [damping proof](damping.md). For each requested direction its achievable bias contribution, divided by branch weight, is the larger of the absolute reference mean and the Euclidean length of its correlations with the three output Pauli operators. Let C denote indices where the mean wins, Q the rest. Write Γ for the transposed spin matrices. Cauchy–Schwarz bounds the uniform branch bias by the square root of the sum of those winning squares divided by m.

The square root of the sum of squares is the largest expectation of

> H = Γ(u) ⊗ I + Σⱼ Γⱼ ⊗ (wⱼ·σ),

where u is supported on C, the sum runs over Q, and |u|² + Σⱼ |wⱼ|² = 1. Here Γ(u) is the spin combination with coefficients u. Pull H back through the adjoint channel on the memory. The first term stays fixed and anticommutes with every other term, even when the pulled-back Pauli contains an identity component. Its square is |u|² times identity.

A real orthogonal rotation on Q leaves at most three nonzero rows wⱼ, preserving the sum of their squares. This is just a change of coordinates in the operator. On the reference, three orthogonal spin directions act as copies of Pauli triples, possibly with one sign reversed. To see this diagonalize the first spin. The second exchanges its two equal-dimensional eigenspaces unitarily, so they can be identified to make these two matrices Z and X with spectator identity. An anticommuting third then has form Y tensored with a Hermitian involution, which can be diagonalized. For fewer directions complete the triple first.

Consequently the norm of the pulled-back second term can be tested on a pure state of two qubits in a single such block. Cauchy–Schwarz bounds that norm by √(1−|u|²) times the largest Frobenius norm of the output correlation matrix of a pure two-qubit input. Block signs do not change that norm. Anticommutation then bounds the squared total norm by |u|² + (1−|u|²)M, once the correlation maximum is identified.

## The quadratic and its attaining encoder

Let a and r be the reference and memory Bloch vectors of a pure two-qubit state and L its real Pauli correlation matrix, indexed by reference rows. Its Schmidt form gives

> |a| = |r|, Lᵀa = r, LᵀL = (1−|r|²)I + rrᵀ.

Indeed in Schmidt coordinates L has diagonal entries √(1−|r|²), −√(1−|r|²), 1 and both marginals point along Z. Rotate the two frames independently. The output correlations are LTᵀ + abᵀ, whose squared Frobenius norm is F(r). Every r occurs by purification. The branch upper bound therefore applies after averaging as well.

A classical spin along the uniform direction achieves 1/√m. For M > 1 use a maximizing purification. Embed its reference qubit in the virtual representation of [four spins](spin-encoder.md), with a first virtual qubit in the positive Z eigenstate. The three spins Z ⊗ σ carry the chosen correlation matrix. All unused directions have zero correlations by the first-qubit X or Y factor. Starting with these three rows and padding by zeros, choose the spin directions so the rows in the original coordinates have equal squared length M/m. The real Schur–Horn theorem allows this since the constant diagonal is majorized by the eigenvalues of the row Gram matrix. Measure along each resulting output vector. Finally twirl the reference by products of the original generators, retaining the sign corrections as in the spin encoder. The branch average is a valid trace-preserving instrument and every branch has the claimed bias.

## Example with energy loss

For amplitude damping of survival η, T has diagonal √η, √η, η and b = (0,0,1−η). For fixed r_z = t the coefficient of squared transverse length is 1−3η. Thus above 1/3 the maximizing vector is longitudinal and the optimum of

> 2η(1−t²) + [η+(1−η)t]²

occurs at t = η(1−η)/(4η−1−η²). Below or at 1/3 a maximizer can be taken on the sphere where F(r) = |Tr+b|² ≤ 1. The [tilted encoder](damping.md) is therefore optimal throughout its gain region. At η = 2/5 the squared coefficient M is exactly 12/11.

## A reproducible check

Apply the two damping Kraus operators to the weighted Bell pair and sum nine squared correlations. The result is 12/11 even though the squared Frobenius norm of T alone is 24/25. Run `python3 verification/check_affine_channel.py` from the repository root with Python 3.10 or later and NumPy. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_affine_channel.py)
