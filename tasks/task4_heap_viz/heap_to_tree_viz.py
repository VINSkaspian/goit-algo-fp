
from .heap import BinaryHeap
from ..task5_traversal_viz.tree import Node, draw_tree

def heap_array_to_tree(arr):
    if not arr: return None
    nodes = [Node(v) for v in arr]
    for i in range(len(arr)):
        l, r = 2*i+1, 2*i+2
        if l < len(arr): nodes[i].left = nodes[l]
        if r < len(arr): nodes[i].right = nodes[r]
    return nodes[0]

def visualize_heap(arr):
    root = heap_array_to_tree(arr)
    if root:
        draw_tree(root)
