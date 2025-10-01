
import argparse
from .tree import Node
from .bfs_dfs_viz import bfs_order, dfs_order, animate_order
from ...utils.colors import gradient

def sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["bfs","dfs"], default="bfs")
    args = ap.parse_args()
    root = sample_tree()
    order = bfs_order(root) if args.mode == "bfs" else dfs_order(root)
    colors = gradient("#17324a", "#b3d9ff", len(order))
    animate_order(root, order, colors)
