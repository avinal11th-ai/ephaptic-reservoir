import numpy as np

rng = np.random.default_rng(0)
n = 100
k = 5

W = np.zeros((n, n))
for i in range(n):
    js = rng.choice(n, k, replace=False)
    W[i, js] = rng.normal(0, 0.4, k)

x = np.zeros(n)
for t in range(31):
    u = np.zeros(n)
    if t == 0:
        u[0] = 1
    x = 0.5 * x + 0.5 * np.tanh(W @ x + u)
    if t in (0, 1, 2, 3, 5, 10, 30):
        print(t, "people reached:", np.sum(np.abs(x) > 1e-6), "biggest number:", round(np.abs(x).max(), 3))
