
from .dijkstra import dijkstra

if __name__ == "__main__":
    G = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 5), ('D', 10)],
        'C': [('E', 3)],
        'D': [('F', 11)],
        'E': [('D', 4)],
        'F': []
    }
    print(dijkstra(G, 'A'))
