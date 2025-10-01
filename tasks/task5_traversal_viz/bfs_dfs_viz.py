
import time
import matplotlib.pyplot as plt
import networkx as nx
from collections import deque
from .tree import Node, add_edges

def bfs_order(root):
    order = []
    q = deque([root])
    while q:
        u = q.popleft()
        order.append(u)
        if u.left: q.append(u.left)
        if u.right: q.append(u.right)
    return order

def dfs_order(root):
    order = []
    st = [root]
    while st:
        u = st.pop()
        order.append(u)
        # push right first so left is processed first
        if u.right: st.append(u.right)
        if u.left: st.append(u.left)
    return order

def animate_order(root, order, colors_hex):
    G = nx.DiGraph(); pos = {root.id: (0,0)}
    add_edges(G, root, pos)
    plt.ion(); fig = plt.figure(figsize=(8,5))
    node_ids = list(G.nodes())
    labels = {n: G.nodes[n].get('label', '') for n in node_ids}
    for step, node in enumerate(order):
        new_color = colors_hex[min(step, len(colors_hex)-1)]
        G.nodes[node.id]['color'] = new_color
        colors = [G.nodes[i].get('color', '#87CEEB') for i in node_ids]
        plt.clf()
        nx.draw(G, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
        plt.pause(0.35)
    plt.ioff(); plt.show()
