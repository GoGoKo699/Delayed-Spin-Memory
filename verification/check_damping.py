"""Finite checks for delayed spin readout with amplitude damping.

All signs and all sixteen physical encoder outcomes are retained.
"""
from itertools import product
from math import sqrt

import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
CARTESIAN = [np.kron(X, I)] + [np.kron(Z, s) for s in (X, Y, Z)]
H = np.array([[1, 1, 1, 1], [1, 1, -1, -1],
              [1, -1, 1, -1], [1, -1, -1, 1]]) / 2
AXES = np.einsum("ji,jab->iab", H, CARTESIAN)
ZERO = np.zeros((4, 4))


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-12, atol=1e-12)


def channel(eta, rho):
    keep = np.diag([1, sqrt(eta)])
    decay = np.array([[0, sqrt(1 - eta)], [0, 0]])
    return keep @ rho @ keep.T + decay @ rho @ decay.T


def check_extension(eta):
    """Compare each reduced map on a basis including both coherences."""
    v = np.zeros((16, 2))
    v[0, 0] = 1
    v[[8, 4, 2], 1] = sqrt(eta)
    v[1, 1] = sqrt(1 - 3 * eta)
    close(v.T @ v, I)
    for op in (I, X, Y, Z):
        joint = (v @ op @ v.T).reshape((2,) * 8)
        for slot in range(3):
            matrix = np.moveaxis(joint, (slot, slot + 4), (0, 4))
            marginal = np.einsum("arbr->ab", matrix.reshape(2, 8, 2, 8))
            close(marginal, channel(eta, op))


def four_axis_bias(eta, t):
    """A Hadamard frame also equalizes the squared correlation lengths."""
    total = ZERO.astype(complex)
    scores = []
    for bits in product((0, 1), repeat=4):
        k = np.zeros((2, 4), complex)
        k[:, :2] = np.diag(np.sqrt([1 + t, 1 - t])) / sqrt(8)
        for bit, g in zip(bits, AXES):
            if bit:
                k = k @ g
        total += k.conj().T @ k
        for axis in AXES:
            pair = []
            for sign in (1, -1):
                rho = (np.eye(4) + sign * axis) / 4
                pair.append(channel(eta, k @ rho @ k.conj().T))
            close(np.trace(pair[0] + pair[1]), 2 / 16)
            scores.append(np.abs(np.linalg.eigvalsh(pair[0] - pair[1])).sum() / 2)
    close(total, np.eye(4))
    close(scores, np.full(64, scores[0]))
    return sum(scores) / 4


def main():
    for i, a in enumerate(AXES):
        for j, b in enumerate(AXES):
            close(a @ b + b @ a, 2 * np.eye(4) if i == j else ZERO)
    for eta in (0, 1 / 4, 1 / 3):
        check_extension(eta)
        close(four_axis_bias(eta, 1), 0.5)
        assert four_axis_bias(eta, 0.99) < 0.5
    # Substituting the linear Bloch part into the unital rule misses the gain.
    plain = four_axis_bias(2 / 5, 0)
    tilted = four_axis_bias(2 / 5, 6 / 11)
    close(plain, sqrt(24 / 25) / 2)
    close(tilted, sqrt(3 / 11))
    assert plain < 0.5 < tilted
    close(four_axis_bias(1, 0), sqrt(3) / 2)
    # Check the trigonometric equalization also for odd and large m.
    for m in (4, 5, 7, 8, 11, 101):
        angle = np.arange(1, m + 1) * (2 * np.pi / m)
        rows = np.stack([sqrt(2) * np.cos(angle), sqrt(2) * np.sin(angle),
                         np.ones(m)]) / sqrt(m)
        close(rows @ rows.T, np.eye(3))
        weights = np.array([sqrt(34) / 11, -sqrt(34) / 11, 8 / 11])
        close(np.linalg.norm(weights[:, None] * rows, axis=0),
              np.full(m, sqrt(12 / (11 * m))))
    print("Three damping marginals checked on I, X, Y, Z at survival 0, 1/4, 1/3")
    print(f"Four axes at 2/5 with all branches: plain {plain:.9f}, tilted {tilted:.9f}")


if __name__ == "__main__":
    main()
