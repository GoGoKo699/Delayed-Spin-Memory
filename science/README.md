# One noisy qubit and a late measurement choice

## Experiment

Fix m ≥ 4 anticommuting Hermitian involutions Γⱼ acting irreducibly on a d-dimensional complex space. Products of the generators span its full matrix algebra. These are generalized spin axes, for example four Pauli strings on two qubits. Choose j with known probability pⱼ and an independent fair sign b. Supply one specimen

```math
\rho_{j,b}=(I+b\Gamma_j)/d .
```

Every generator is traceless because another generator reverses its sign. Each state is maximally mixed on the corresponding sign eigenspace. The receiver uses an arbitrary known instrument, stores any classical record and sends at most one qubit through a known unital channel with real Bloch matrix T. No quantum side system or shared entanglement crosses the delay. After learning j the receiver must report b. An uninformative answer has bias zero, where bias means twice average success minus one.

## Exact weighted rule

For each partition into C and Q form the vector s of the largest min(3, size of Q) squared singular values of T in descending order, padded with zeros to the size of Q. Write x ≺ s when the sorted upper partial sums of x are bounded by those of s and the totals agree. Set the empty maximum below to zero.

```math
F_Q=\max_{x\ge0,\ x\prec s}\sum_{j\in Q} p_j\sqrt{x_j},
\qquad
B=\max_{C,Q}\sqrt{\sum_{j\in C}p_j^2+F_Q^2}.
```

The optimal bias is B. Each inner problem maximizes a concave function on a permutahedron. The outer search over subsets is finite. This prescription prices memory and does not claim efficient synthesis of the encoder.

## Uniform axes

For any partition the squared bias is at most the number of classical axes plus the number of quantum axes times the squared Frobenius norm, all divided by m². The classical endpoint attains 1/√m. At the quantum endpoint the constant diagonal with sum equal to the squared Frobenius norm is feasible by majorization. Thus

```math
B_{\rm uniform}=\frac{\max(1,\|T\|_F)}{\sqrt m}.
```

An isotropic visibility above 1/√3 therefore helps for every allowed m. The weighted law explains why this endpoint comparison alone does not solve skewed demand.

## Proof route

[From a branch bound to a physical encoder](spin-encoder.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.

## When the center moves

For [amplitude damping](damping.md) with no loss flag, a uniform delayed spin decision gains exactly above excitation survival 1/3. The proof uses three equal marginals below the threshold and a partially polarized encoder above it. The weighted formula on this page assumes a unital channel.

## [How useful is any single-qubit memory channel?](affine-channel.md)

A quadratic optimization on the Bloch ball gives the exact uniform delayed spin bias for every qubit channel, including the full amplitude-damping curve above survival one third.
