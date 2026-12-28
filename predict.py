import numpy as np

s = np.zeros(3300)
s[:18] = 1.2
for t in range(17, 3299):
    s[t+1] = s[t] + 0.2*s[t-17]/(1 + s[t-17]**10) - 0.1*s[t]
print(s[500:506].round(3))
rng = np.random.default_rng(0)
n = 100
k = 5

W = np.zeros((n, n))
for i in range(n):
    js = rng.choice(n, k, replace=False)
    W[i, js] = rng.normal(0, 0.4, k)

x = np.zeros(n)
X = np.zeros((3200, n))
for t in range(3200):
    u = np.zeros(n)
    u[0] = s[t]
    x = 0.5 * x + 0.5 * np.tanh(W @ x + u)
    X[t] = x

print(X.shape)
print(X[500, :4].round(3))

y = s[10:3210]
w = np.linalg.lstsq(X[200:2200], y[200:2200], rcond=None)[0]
g = X[200:2200] @ w
print("training miss:", np.sqrt(np.mean((g - y[200:2200])**2)).round(4))
g2 = X[2200:3200] @ w
print("testing miss:", np.sqrt(np.mean((g2 - y[2200:3200])**2)).round(4))