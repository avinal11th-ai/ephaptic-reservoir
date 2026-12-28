import numpy as np

s = np.zeros(3300)
s[:18] = 1.2
for t in range(17, 3299):
    s[t+1] = s[t] + 0.2*s[t-17]/(1 + s[t-17]**10) - 0.1*s[t]
y = s[10:3210]

n = 100
k = 1

for c in (0, 0.02):
    rng = np.random.default_rng(0)
    W = np.zeros((n, n))
    for i in range(n):
        js = rng.choice(n, k, replace=False)
        W[i, js] = rng.normal(0, 0.4, k)

    p = rng.random((n, 2))
    K = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                d = np.sqrt(np.sum((p[i] - p[j])**2))
                K[i, j] = c * np.exp(-d / 0.1)

    x = np.zeros(n)
    X = np.zeros((3200, n))
    for t in range(3200):
        u = np.zeros(n)
        u[0] = s[t]
        x = 0.5 * x + 0.5 * np.tanh(W @ x + K @ x + u)
        X[t] = x

    w = np.linalg.lstsq(X[200:2200], y[200:2200], rcond=None)[0]
    g = X[2200:3200] @ w
    print("field:", c, " testing miss:", np.sqrt(np.mean((g - y[2200:3200])**2)).round(4))
