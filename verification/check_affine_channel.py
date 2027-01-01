"""How useful is any single-qubit memory channel?"""
import numpy as np

eta = 2/5
t = 6/11
psi = np.array([np.sqrt((1+t)/2), 0, 0, np.sqrt((1-t)/2)])
pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
kraus = [np.diag([1, np.sqrt(eta)]), np.array([[0, np.sqrt(1-eta)], [0, 0]])]
rho = np.zeros((4, 4))
for k in kraus:
    w = np.kron(np.eye(2), k) @ psi
    rho += np.outer(w, w)
M = sum(np.trace(rho@np.kron(p, q)).real**2 for p in pauli for q in pauli)
print("Squared coefficient", M)
assert abs(M-12/11) < 1e-12
print("OK")
