"""Compare wires only (A) with wires + field (B) on 20 random rooms.

Settings were fixed before running these rooms. Room 0 was used while
building the code, so it is left out here.
"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N = 100            # nodes
ROOMS = range(1, 21)
WIRES = (1, 2, 3, 5)
C = 0.02           # field strength (a typical wire is about 0.3)
RANGE = 0.1        # how far the field reaches in a 1 by 1 room
NOISES = (0, 0.001)  # noise added to what the readout sees

s = np.zeros(3300)
s[:18] = 1.2
for t in range(17, 3299):
    s[t+1] = s[t] + 0.2*s[t-17]/(1 + s[t-17]**10) - 0.1*s[t]
y = s[10:3210]


def make_room(seed, k):
    rng = np.random.default_rng(seed)
    W = np.zeros((N, N))
    for i in range(N):
        js = rng.choice(N, k, replace=False)
        W[i, js] = rng.normal(0, 0.4, k)
    p = rng.random((N, 2))
    d = np.sqrt(((p[:, None] - p[None])**2).sum(-1))
    K = C * np.exp(-d / RANGE)
    np.fill_diagonal(K, 0)
    # Control: same field values, but handed to random pairs
    a, b = np.triu_indices(N, 1)
    S = np.zeros((N, N))
    S[a, b] = rng.permutation(K[a, b])
    return W, K, S + S.T


def run_room(M):
    x = np.zeros(N)
    X = np.zeros((3200, N))
    for t in range(3200):
        u = np.zeros(N)
        u[0] = s[t]
        x = 0.5*x + 0.5*np.tanh(M @ x + u)
        X[t] = x
    return X


def test_miss(X, noise, seed):
    X = X + noise * np.random.default_rng(1000 + seed).normal(size=X.shape)
    w = np.linalg.lstsq(X[200:2200], y[200:2200], rcond=None)[0]
    return np.sqrt(np.mean((X[2200:3200] @ w - y[2200:3200])**2))


if __name__ == "__main__":
    guess = np.sqrt(np.mean((y[2200:3200] - y[200:2200].mean())**2))
    print("always guessing the average:", guess.round(4))
    rows = []
    for k in WIRES:
        for seed in ROOMS:
            W, K, S = make_room(seed, k)
            for name, M in (("A wires", W), ("B field", W + K), ("control", W + S)):
                X = run_room(M)
                for noise in NOISES:
                    rows.append((k, seed, name, noise, test_miss(X, noise, seed)))
    with open("results.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["wires", "room", "version", "noise", "testing_miss"])
        out.writerows((k, r, v, z, f"{m:.6f}") for k, r, v, z, m in rows)

    print("noise wires   A median  B median  control   B beats A   B beats control")
    for noise in NOISES:
        for k in WIRES:
            m = {v: np.array([r[4] for r in rows if r[0] == k and r[2] == v and r[3] == noise])
                 for v in ("A wires", "B field", "control")}
            a, b, c = m["A wires"], m["B field"], m["control"]
            print(f"{noise:<6}{k:<7}{np.median(a):<10.4f}{np.median(b):<10.4f}{np.median(c):<10.4f}"
                  f"{(b < a).sum()} of 20    {(b < c).sum()} of 20")

    # Draw every room as a small dot and the median as a bar
    plt.rcParams.update({"font.size": 9, "xtick.labelsize": 7, "ytick.labelsize": 7})
    fig, axes = plt.subplots(1, 2, figsize=(7.08, 3.5), sharey=True, layout="constrained")
    styles = (("A wires", "Wires only (A)", "#5F6B76", "o", -0.26),
              ("B field", "Wires + field (B)", "#C2500A", "^", 0.0),
              ("control", "Wires + scrambled field", "#2F6FB0", "s", 0.26))
    for ax, noise, title in zip(axes, NOISES, ("No noise", "Tiny noise (0.001) at the readout")):
        for name, label, color, marker, dx in styles:
            for i, k in enumerate(WIRES):
                m = np.sort([r[4] for r in rows if r[0] == k and r[2] == name and r[3] == noise])
                spread = np.linspace(-0.08, 0.08, len(m))[np.argsort(np.arange(len(m)) * 7 % len(m))]
                ax.plot(i + dx + spread, m, marker, color=color, ms=2.8, mew=0, alpha=0.6,
                        label=label if i == 0 else None)
                ax.plot([i + dx - 0.12, i + dx + 0.12], [np.median(m)]*2, color="black", lw=1.6,
                        label="Median of 20 rooms" if i == 0 and name == "control" else None)
        ax.axhline(guess, color="#6B6B6B", lw=0.8, ls="--", zorder=0,
                   label="Always guessing the average")
        ax.set_yscale("log")
        ax.set_ylim(0.0017, 0.45)
        ax.set_yticks([0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.4],
                      ["0.002", "0.005", "0.01", "0.02", "0.05", "0.1", "0.2", "0.4"])
        ax.minorticks_off()
        ax.set_xticks(range(len(WIRES)), WIRES)
        ax.set_title(title, loc="left", fontsize=9)
        ax.set_xlabel("Wires per node")
        ax.grid(axis="y", color="#E6E6E6", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Testing miss (lower is better)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=3,
               frameon=False, fontsize=8)
    fig.savefig("compare.png", dpi=300)
