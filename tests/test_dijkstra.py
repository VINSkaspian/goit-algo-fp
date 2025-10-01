
from tasks.task3_dijkstra_heap.dijkstra import dijkstra

def test_dijkstra_sample():
    G = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 5), ('D', 10)],
        'C': [('E', 3)],
        'D': [('F', 11)],
        'E': [('D', 4)],
        'F': []
    }
    dist = dijkstra(G, 'A')
    assert dist['A'] == 0
    assert dist['C'] == 2
    assert dist['E'] == 5
    assert dist['D'] == 9
    assert dist['F'] == 20
    assert dist['B'] == 4
