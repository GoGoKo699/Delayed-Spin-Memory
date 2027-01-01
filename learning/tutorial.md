# Can one noisy qubit help when the requested spin axis is announced late?

For a two-qubit specimen take four axes X⊗I, Z⊗X, Z⊗Y and Z⊗Z. The last three ask about three perpendicular coordinates. The first asks whether the first qubit points along X. Choosing which question to answer after the specimen has gone is the physical bottleneck.

## A common question and three rare ones

Suppose the first axis is chosen 97% of the time. Each other axis has probability 1%. During storage the qubit's Bloch vector shrinks by 20%. Always routing every decision through a traceless qubit measurement gives bias at most 0.8. Unlimited classical storage alone gives the length of the prior vector, about 0.970155.

Use the first virtual spin at X component c and Z component √(1−c²). The classical record contributes 0.97c. The three rare requests together contribute 0.024√(1−c²). Choosing c to align with the two coefficients gives bias about 0.970297. The gain is small, yet it rules out choosing only between the two pure strategies.

## Changing the prior

For four uniformly likely axes spread the three memory directions evenly over four columns. Each column then has length √3/2. At visibility 0.8 the output bias is about 0.69282. At visibility 0.5 the same design drops below the classical 0.5. The uniform formula tells us when to stop storing a qubit. The weighted formula explains when the record should still decide some outcomes above that threshold.

[Return to the map](README.md) · [Read the proof](../science/spin-encoder.md)
