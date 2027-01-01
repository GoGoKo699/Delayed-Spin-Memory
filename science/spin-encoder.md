# From a branch bound to a physical encoder

## Reduce to a single normalized branch

Apply an encoder branch to half a normalized maximally entangled state. Write w for the resulting trace and R for the normalized joint state of the reference and the retained qubit before noise. The weights sum to one, or integrate to one for a continuous record. The latter case uses the matrix entries of the branch Choi measure relative to its trace measure. Put

```math
t_j=\langle\Gamma_j^T\otimes I\rangle_R,\qquad
v_{aj}=\langle\Gamma_j^T\otimes\sigma_a\rangle_R ,
```

where the three Pauli matrices are the qubit axes. The transpose comes from the chosen entangled vector. For fixed j the difference of the two subnormalized outputs after the noise equals w times the matrix with scalar part tⱼ and Pauli vector T vⱼ. For equiprobable signs the bias contribution is half its trace norm,

```math
w\max\bigl(|t_j|,\|T v_j\|_2\bigr).
```

Indeed the two eigenvalues divided by w are the scalar plus and minus the vector length. One can choose a constant decision or measure the Pauli observable along the vector. Including the constant decision matters when the record already favors one sign. Partition the indices by the maximizing choice, breaking ties arbitrarily.

## A shared budget

Write c for the Euclidean length of the entries of t on C. For any unit three-vector u, the operators Γⱼ transposed tensored with the identity on C and with the same spin observable u·σ on Q form a pairwise anticommuting family of involutions. Their squared expectations sum to at most one. To see this, take the linear combination with those expectations as coefficients. Its square is the coefficient norm squared times identity, so its expectation cannot exceed the coefficient norm. This proves

```math
V_Q V_Q^T\preceq(1-c^2)I_3,\qquad V_Q=(v_j)_{j\in Q}.
```

Hence the squared column lengths of T V_Q after division by 1−c² are weakly majorized by s. Indeed their largest k sum is at most the sum of the top k eigenvalues of the normalized Gram operator, which are bounded termwise by s by the matrix inequality above.

For clarity, a nonnegative weakly majorized vector can be increased coordinatewise to one majorized by s. Impose each subset sum bound with right side the sum of the corresponding number of largest entries of s. Increase coordinates until the total is maximal. At a maximum every coordinate belongs to a tight subset. Unions of tight subsets stay tight because the right side has diminishing increments. Thus the full set is tight. This also covers zero singular values. The case c=1 forces all quantum columns to vanish.

The branch bias divided by w is therefore bounded by

```math
c\|p_C\|_2+\sqrt{1-c^2}\,F_Q
\le\sqrt{\|p_C\|_2^2+F_Q^2}.
```

Averaging branches preserves this bound with the maximum over partitions.

## Attaining all required columns at once

Choose a maximizing partition and diagonal x. In the real Schur–Horn theorem any diagonal majorized by s is achieved by an orthogonal conjugate of the diagonal matrix of s. Taking the needed rows of that orthogonal matrix in the right singular frame of T gives a real three-by-size-of-Q matrix W with squared column lengths of T W equal to x. When Q has at least three columns the rows of W are orthonormal. When Q is smaller the columns of W are orthonormal.

Let e₀ be the unit vector along the prior on C. Embed the three rows of W into three orthonormal vectors e₁,e₂,e₃ on all m coordinates, perpendicular to e₀. For a short Q, complete its orthonormal columns using the directions of C perpendicular to e₀, possible since m ≥ 4. When C is empty choose e₀ perpendicular to the three completed rows. Zero prior mass on a nonempty C allows any unit vector there.

For a real vector e let Γ(e) be the corresponding combination of transposed generators. The four chosen generators have a representation

```math
\Gamma(e_0)=X\otimes I,\qquad
\Gamma(e_a)=Z\otimes\sigma_a,\quad a=1,2,3,
```

up to a common basis change and a spectator multiplicity. Indeed these matrices satisfy the four Clifford relations and their sixteen ordered monomials form a basis of the four-dimensional system's matrix algebra. Mapping the monomials to the given four generators defines a unital representation of that full matrix algebra, hence a direct sum of copies.

Prepare the first virtual qubit with Bloch vector (c,0,√(1−c²)) and the second maximally entangled with the stored qubit. The usual Bell vector introduces a reflection of the Y coordinate. Choose W in advance with that output reflection applied before embedding, so the physical qubit sees the desired W. The spectator can be in any fixed pure state. A generator orthogonal to the four chosen directions anticommutes with all four and has the form Y tensored with identity on the second qubit and a spectator operator. Its expectation and its correlations with the memory vanish. Thus t on C equals c times the selected prior direction and V on Q equals √(1−c²) W. The two prescribed readouts attain the bound by choosing c proportional to the classical term in the last display. If both terms vanish choose any c.

Finally the candidate R need not have a maximally mixed reference marginal. Twirl its reference by uniformly chosen ordered products of the original transposed generators. Such conjugations change each tested sign only by a known factor. The average reference marginal commutes with every generator and therefore equals I/d by irreducibility. The weighted states are consequently valid Choi branches of a trace-preserving instrument. Keep the product index classically and undo its sign at readout. This uses no extra retained quantum register.

[Model and theorem](README.md) · [Verification](../verification/README.md)
