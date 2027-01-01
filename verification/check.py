"""Build actual trace-preserving encoders and read their conditional spectra."""
import itertools
import numpy as np

I = np.eye(2)
X, Y, Z = (np.array(a) for a in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]))
G = [np.kron(X, I)] + [np.kron(Z, s) for s in (X, Y, Z)]


def bias(axes, c, prior, visibility):
    ket = np.array([np.cos(np.arcsin(c)/2), np.sin(np.arcsin(c)/2)])
    K = np.kron(ket, I) / np.sqrt(2)
    check = np.zeros((4, 4), complex)
    value = 0.
    for subset in itertools.product([0, 1], repeat=4):
        A = K / 2
        for bit, g in zip(subset, axes):
            if bit:
                A = A @ g
        check += A.conj().T @ A
        for weight, g in zip(prior, axes):
            pair = []
            for sign in [1, -1]:
                out = A @ ((np.eye(4) + sign*g)/4) @ A.conj().T
                pair.append(visibility*out + (1-visibility)*out.trace()*I/2)
            value += weight * sum(abs(np.linalg.eigvalsh(pair[0]-pair[1]))) / 2
    assert np.allclose(check, np.eye(4))
    return value


prior = [.97, .01, .01, .01]
score = np.hypot(.97, .8*.03)
actual = bias(G, .97/score, prior, .8)
assert abs(actual - score) < 1e-12
assert score > np.linalg.norm(prior) and score > .8
O = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]])/2
rot = np.einsum('ab,bij->aij', O, G)
s = bias(rot, 0, [.25]*4, .8)
assert abs(s-.8*np.sqrt(3)/2) < 1e-12
assert bias(rot, 0, [.25]*4, .5) < .5
assert abs(bias(rot, 1, [.25]*4, .5)-.5) < 1e-12
print(f"hybrid {actual:.9f}, uniform {s:.9f}, 16-branch instrument trace preserving")
