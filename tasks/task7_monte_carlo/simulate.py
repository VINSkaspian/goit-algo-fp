
import argparse
import random
from collections import Counter
import matplotlib.pyplot as plt

THEORY = {2:1/36,3:2/36,4:3/36,5:4/36,6:5/36,7:6/36,8:5/36,9:4/36,10:3/36,11:2/36,12:1/36}

def roll_two_dice(n: int = 100_000) -> dict[int, float]:
    cnt = Counter()
    for _ in range(n):
        s = random.randint(1,6) + random.randint(1,6)
        cnt[s] += 1
    return {s: cnt[s]/n for s in range(2,13)}

def compare(sim, theory=THEORY):
    return {k: (sim[k], theory[k], abs(sim[k]-theory[k])) for k in theory}

def plot(sim):
    xs = list(range(2,13))
    sim_vals = [sim[x] for x in xs]
    th_vals = [THEORY[x] for x in xs]
    plt.figure(figsize=(8,5))
    plt.bar([x-0.2 for x in xs], sim_vals, width=0.4, label="Simulation")
    plt.bar([x+0.2 for x in xs], th_vals, width=0.4, label="Theory")
    plt.legend()
    plt.xlabel("Sum"); plt.ylabel("Probability"); plt.title("Two dice: Monte Carlo vs Theory")
    plt.show()

def main(trials: int):
    sim = roll_two_dice(trials)
    diff = compare(sim)
    for k in sorted(diff):
        s, t, d = diff[k]
        print(f"Sum {k}: sim={s:.4f}, theory={t:.4f}, |diff|={d:.4f}")
    plot(sim)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=200000)
    args = ap.parse_args()
    main(args.trials)
