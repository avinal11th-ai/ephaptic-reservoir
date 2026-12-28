# Ephaptic Reservoir

**Question:** in a network with very few wires, can an electric field between nearby nodes keep signals going, so that you need fewer wires?

**Short answer:** in this simple model, the field helps only when there is no noise. Its shape does not matter, because a scrambled field helps about as much.

In the brain, neurons mostly talk through direct connections. They also create small electric fields that can affect the neurons next to them. This is called ephaptic coupling. This project adds a simple version of it to a reservoir computer and tests whether it helps.

![Testing miss for wires only, wires plus field, and wires plus a scrambled field](compare.png)

Each dot is one random network. Black bars are medians of 20 networks.

## The model

- **Version A, wires only:** `x = 0.5*x + 0.5*tanh(W @ x + u)`
- **Version B, wires and field:** `x = 0.5*x + 0.5*tanh(W @ x + K @ x + u)`

There are 100 smooth nodes (no spikes). `W` holds random one-way wires. `K` is the field: it depends only on the distance between two nodes, works both ways, and is weak (at most 0.02, when a typical wire is about 0.3). Neither is trained.

One node hears the Mackey-Glass series. A linear readout is trained on 2,000 steps to predict 10 steps ahead, then tested on the next 1,000. The miss is the root mean square error. Always guessing the average gives 0.2347.

## Results

Median testing miss over 20 random networks:

| Noise | Wires per node | A: wires | B: wires + field | Scrambled field | B beats A | B beats scrambled |
|---|---|---|---|---|---|---|
| none | 1 | 0.2292 | 0.0209 | 0.0228 | 20 of 20 | 12 of 20 |
| none | 2 | 0.0157 | 0.0085 | 0.0079 | 20 of 20 | 9 of 20 |
| none | 3 | 0.0080 | 0.0059 | 0.0058 | 17 of 20 | 8 of 20 |
| none | 5 | 0.0044 | 0.0044 | 0.0044 | 12 of 20 | 11 of 20 |
| 0.001 | 1 | 0.2509 | 0.2466 | 0.2443 | 18 of 20 | 10 of 20 |
| 0.001 | 2 | 0.2169 | 0.2150 | 0.2168 | 16 of 20 | 12 of 20 |
| 0.001 | 3 | 0.2149 | 0.2130 | 0.2114 | 13 of 20 | 7 of 20 |
| 0.001 | 5 | 0.1198 | 0.1192 | 0.1202 | 11 of 20 | 12 of 20 |

1. **With no noise, the field helps when wires are few.** With 1 wire per node, the median miss drops from 0.2292 to 0.0209. With 5 wires, it makes no difference.
2. **The distances do not matter.** In the scrambled version, the same field values go to random pairs of nodes. It does about as well, so the gain comes from having many extra weak links, not from nearby nodes affecting each other.
3. **A tiny amount of noise removes almost all of the gain.** With noise of 0.001 added to what the readout sees, all three versions are nearly the same.

## Limits

- One task, one field strength and one field range. A different setup could give a different answer.
- Smooth nodes cannot show effects on spike timing, which is where ephaptic coupling may matter most in the brain.
- Noise was added only at the readout, not inside the network.
- The field adds a link between every pair of nodes, so B has many more connections than A.
- The field strength and range were picked, and the noise level was tried, on network 0. That network is left out of the 20.

## How to run it

```
python3 -m pip install numpy matplotlib
python3 compare.py
```

This takes under a minute and writes `compare.png` and `results.csv`. Seeds are fixed, so your numbers should match, though the last digit may differ between computers.

| File | What it does |
|---|---|
| `room.py` | Sends one signal into the network and watches it spread and fade |
| `predict.py` | Predicts the series with wires only |
| `field.py` | One network, with the field off and on |
| `compare.py` | The full comparison: 20 networks, the scrambled control and noise |

## AI use

I used Claude throughout. Claude taught me the ideas, gave me the code for `room.py`, `predict.py` and `field.py` to enter and run, and wrote `compare.py` and this README.
