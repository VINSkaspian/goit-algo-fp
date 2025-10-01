
from tasks.task1_linked_list.linked_list import Node
from tasks.task1_linked_list.algorithms import reverse, insertion_sort, merge_sorted

def list_from_head(h):
    out = []
    while h:
        out.append(h.value); h = h.next
    return out

def build(vals):
    h = None
    for v in reversed(vals):
        h = Node(v, h)
    return h

def test_reverse():
    h = build([1,2,3])
    r = reverse(h)
    assert list_from_head(r) == [3,2,1]

def test_insertion_sort():
    h = build([3,1,2,0])
    s = insertion_sort(h)
    assert list_from_head(s) == [0,1,2,3]

def test_merge_sorted():
    a = build([1,3,5])
    b = build([0,2,6])
    m = merge_sorted(a, b)
    assert list_from_head(m) == [0,1,2,3,5,6]
