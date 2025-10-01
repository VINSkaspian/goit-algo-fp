
import argparse
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np

def draw_square(ax, p, size, angle):
    R = np.array([[np.cos(angle), -np.sin(angle)],
                  [np.sin(angle),  np.cos(angle)]])
    base = np.array([[0,0],[size,0],[size,size],[0,size]])
    rot = base @ R.T + p
    ax.add_patch(Polygon(rot, closed=True))
    return rot

def tree(ax, p, size, angle, depth):
    if depth == 0:
        draw_square(ax, p, size, angle); return
    sq = draw_square(ax, p, size, angle)
    a, b = sq[3], sq[2]  # top-left, top-right
    vec = b - a
    len_ab = np.linalg.norm(vec)
    left_size = len_ab * np.cos(np.pi/4)
    right_size = len_ab * np.sin(np.pi/4)
    left_angle = angle + np.pi/4
    right_angle = angle - np.pi/4
    tree(ax, a, left_size, left_angle, depth-1)
    tree(ax, b - np.array([right_size*np.cos(right_angle), right_size*np.sin(right_angle)]), right_size, right_angle, depth-1)

def main(depth):
    fig, ax = plt.subplots()
    tree(ax, np.array([0.0, 0.0]), 1.0, 0.0, depth)
    ax.set_aspect('equal'); ax.axis('off')
    plt.show()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('--depth', type=int, default=6)
    args = ap.parse_args()
    main(args.depth)
