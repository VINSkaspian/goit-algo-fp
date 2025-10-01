
import argparse
from .data import items
from .greedy import greedy_algorithm
from .dynamic import dynamic_programming

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=100)
    args = ap.parse_args()
    g = greedy_algorithm(items, args.budget)
    d = dynamic_programming(items, args.budget)
    print("Greedy:", g)
    print("Dynamic:", d)
