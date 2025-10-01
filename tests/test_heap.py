
from tasks.task4_heap_viz.heap import BinaryHeap

def test_heap_push_pop_order():
    h = BinaryHeap()
    data = [7,3,10,1,9,2,8,4,6,5]
    for x in data: 
        h.push(x)
    out = [h.pop() for _ in range(len(data))]
    assert out == sorted(data)

def test_heap_stability_after_many_ops():
    h = BinaryHeap()
    for i in range(50, 0, -1):
        h.push(i)
    assert len(h) == 50
    smallest = h.pop()
    assert smallest == 1
    for i in range(51, 61):
        h.push(i)
    out = [smallest] + [h.pop() for _ in range(len(h))]
    assert out == list(range(1, 61))
