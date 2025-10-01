
from .heap import BinaryHeap
from .heap_to_tree_viz import visualize_heap

if __name__ == "__main__":
    h = BinaryHeap()
    for x in [7, 3, 10, 1, 9, 2, 8, 4, 6, 5]:
        h.push(x)
    print("heap array:", h.a)
    visualize_heap(h.a)
