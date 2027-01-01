# When amplitude damping helps delayed spin readout

Keep the [one-specimen experiment](README.md) with m ≥ 4 irreducible anticommuting spin axes. The sign is fair. The axis is disclosed only after storage. The receiver may retain a classical record of any size and pass one qubit through a calibrated amplitude-damping channel. An excitation survives with probability η, between zero and one. There is no loss flag, environment access or quantum bypass. Every trial requires an answer.

**With uniform axes the memory improves on classical storage exactly when η exceeds 1/3.** At and below that boundary the classical optimum holds even for unequal axis probabilities. Above it the tilted strategy achieves strict gain. The [affine-channel proof](affine-channel.md) also establishes its optimality for uniform axes.

This differs from [joint chirality readout](https://github.com/GoGoKo699/Quantum-Chirality-Receiver/blob/8cd7e0843992a8e6f542b32085315645a5871f05/science/amplitude-damping-frontier.md). That receiver gets two more quantum specimens and can measure them together with its memory. It gains at **every** positive survival. The distinction is already visible at η = 1/4.

## Why three outputs suffice for any number of axes

Here is a useful sufficient condition for a qubit channel to give no advantage. Suppose a channel from one input to three outputs has the storage channel as each of its one-qubit marginals. The outputs may be correlated. Use this extension only in the proof.

Fix a classical outcome of the encoder. Take the normalized reference and stored state obtained by acting on half a maximally entangled pair, as in the [branch reduction](spin-encoder.md). Apply the storage channel. In this state let aⱼ be the expectation of the transposed spin Γⱼᵀ on the reference. Let vⱼ be its three correlations with X, Y and Z on the stored output. The axis-j bias, before multiplication by the branch weight, is

> max(|aⱼ|, ‖vⱼ‖).

Indeed the two output signs have a difference proportional to aⱼ I + vⱼ·σ. Its trace norm gives either a constant answer or a Pauli direction. The weight is the probability of this branch on the average specimen I/d and is independent of j. Here vⱼ already includes the displacement of the Bloch ball.

Put the axes decided by constants in C and all others in Q. We claim

> ∑ over C of aⱼ² + ∑ over Q of ‖vⱼ‖² ≤ 1.

Rotate **only the Q directions** by a real orthogonal change of basis. Choose the last basis vectors in the kernel of the three-row matrix with columns vⱼ. The new spins are the same real combinations of the old ones. They remain pairwise anticommuting involutions and anticommute with the untouched spins in C. The sum of squared column lengths is unchanged and at most three columns are now nonzero. This changes neither the physical questions nor their priors. We are computing a sum of squares.

Apply the three-output extension to the branch **before** noise. For each nonzero rotated column pair its spin with a Pauli measurement along the column on a different output. Pair each C spin with the identity. The memory factors commute because they act on separate systems. The resulting observables therefore anticommute and square to identity. Their expectations are exactly the rotated column lengths and the aⱼ on C, by the marginal property. For any anticommuting involutions the sum of squared expectations is at most one. Indeed the linear combination with those expectations as coefficients has that sum as its expectation and its square equals the sum times the identity. This proves the claim, including branches with fewer than three nonzero columns.

By Cauchy–Schwarz the bias on every normalized branch is at most the Euclidean length of the prior vector p. The same holds after averaging or integrating all records. A classical receiver reaches it by measuring the spin along p/‖p‖ and returning the measured sign for every request. Its correlation with axis j is pⱼ/‖p‖. Thus the uniform optimum under this condition is 1/√m.

## Extending the damped qubit

For 3η ≤ 1 map the ground state to |0000⟩. Map the excited state to

> √η (|1000⟩ + |0100⟩ + |0010⟩) + √(1−3η) |0001⟩.

These images are orthonormal. Discard the fourth qubit. On each of the first three outputs the excited population scales by η, the coherence scales by √η and the missing population returns to the ground state. This is precisely the required channel, including on an input entangled with the reference. The construction is the single-excitation version of [loss splitting](../references/README.md#compatible-outputs).

## A tilted encoder above the boundary

The [weighted Bell construction for chirality](https://github.com/GoGoKo699/Quantum-Chirality-Receiver/blob/8cd7e0843992a8e6f542b32085315645a5871f05/science/memory-channels.md#amplitude-damping-rewards-a-weak-first-measurement) suggests retaining a partial z polarization. For strength 0 ≤ t ≤ 1 set

> k = √(η(1−t²)), b = η + (1−η)t, F = 2k² + b².

We show how to get bias √(F/m) in this different experiment. For j from 1 through m take three real rows with entries

- e₁ⱼ = √(2/m) cos(2πj/m),
- e₂ⱼ = √(2/m) sin(2πj/m),
- e₃ⱼ = 1/√m.

Summing roots of unity shows the rows are orthonormal. Choose a fourth unit row e₀ perpendicular to them. In the [virtual two-qubit representation](spin-encoder.md#attaining-all-required-columns-at-once), the transposed spins in these four directions are X⊗I for e₀ and Z⊗X, Z⊗Y, Z⊗Z for the others, with spectator factors suppressed.

In the normalized branch state set the first virtual qubit to |0⟩. Prepare the second and the memory in

> √((1+t)/2) |00⟩ + √((1−t)/2) |11⟩.

Take an independent spectator. The e₀ component vanishes. All unused spins also vanish in these expectations and correlations because they anticommute with the four chosen spins and have a Y factor on the first qubit. The three active directions have reference means (0, 0, t). Before damping the correlations are diagonal with entries √(1−t²), −√(1−t²), 1. Damping sends a Bloch vector (x,y,z) to (√η x, √η y, ηz + 1−η). Consequently the output correlations are diagonal with entries k, −k, b. In the original coordinates this gives

> aⱼ = t/√m, vⱼ = (k e₁ⱼ, −k e₂ⱼ, b e₃ⱼ), ‖vⱼ‖² = F/m.

Since b ≥ t, measuring the Pauli direction of the column realizes the stated bias. A zero column permits a fair guess. The displacement contributes exactly the term (1−η)t, which a unital approximation drops.

To implement the branch, conjugate its reference by all ordered products of subsets of the transposed original generators, each with weight 2 to the power −m. Conjugation flips only known signs of the tested spins. The average reference marginal commutes with all generators, hence equals I/d by irreducibility. These weighted states form the normalized Choi description of a trace-preserving instrument. Keep the product label classically, send just the memory through damping and undo the known sign after disclosure. Every branch contributes the same bias.

At t = 1 the squared coefficient F is one and its derivative with respect to t is 2−6η. When η exceeds 1/3, decreasing t slightly therefore gives F above one. This proves strict gain. At η = 2/5 the choice t = 6/11 gives F = 12/11, whereas t = 0 gives only 24/25. The matching coefficient in the staged chirality construction is an achievable value in each model. It does not equate their optima.

[Worked comparison](../learning/README.md#one-filter-two-decisions) · [Matrix checks](../verification/README.md#damping) · [Overview](../README.md)
