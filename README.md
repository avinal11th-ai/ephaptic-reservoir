# Ephaptic Reservoir

**Question:** in a network with very few wires, can an electric field between nearby nodes keep signals going, so that you need fewer wires?

In the brain, neurons mostly talk through direct connections. They also create small electric fields that can affect the neurons next to them. This is called ephaptic coupling. I want to test whether adding a simple version of it helps a reservoir computer.

## Status

This is a work in progress. **Only step 1 works so far. There is no field and there are no results yet.**

- [x] Step 1: a network of 100 nodes with random wires (`room.py`)
- [ ] Step 2: use the network to predict a series, wires only (Version A)
- [ ] Step 3: add the field between nearby nodes (Version B)
- [ ] Step 4: compare A and B on many random networks

## How to run it

```
python3 -m pip install numpy
python3 room.py
```

## What step 1 does

Each node listens to `k` random other nodes. I send the number 1 to one node, once, and watch how far it spreads and how fast it fades. The nodes are smooth (no spikes), and the wires are never trained.

"Nodes reached" counts nodes holding a value larger than 0.000001. The script prints them as "people reached".

| Step | Nodes reached, `k = 5` | Largest value, `k = 5` | Nodes reached, `k = 1` | Largest value, `k = 1` |
|---|---|---|---|---|
| 0 | 1 | 0.381 | 1 | 0.381 |
| 1 | 7 | 0.19 | 2 | 0.19 |
| 2 | 32 | 0.112 | 4 | 0.095 |
| 3 | 81 | 0.084 | 5 | 0.048 |
| 5 | 100 | 0.049 | 10 | 0.016 |
| 10 | 100 | 0.035 | 14 | 0.001 |
| 30 | 100 | 0.006 | 0 | 0.0 |

With 5 wires per node, the signal reaches every node. With 1 wire per node, it gets stuck and dies out. That is the problem I want to see if the field can help with.

The random seed is fixed at 0, so you should get the same numbers. To get the `k = 1` columns, change `k = 5` to `k = 1` in `room.py`. This is one random network, so it is an example and not a general result.

## AI use

I used Claude to learn the ideas, check my code and draft this README. I typed the code in `room.py` myself.
